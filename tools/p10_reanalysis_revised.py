#!/usr/bin/env python3
"""Revised P10 re-analysis for the Forecast 2040 repository.

Place this file in the repository root or run it from anywhere. It expects:
  data/historical/tidy/jst_germany.csv
  data/historical/tidy/de_equity_drawdowns.csv (optional)

Key changes relative to the currently published P10 script:
- removes the unsupported n_pairs / 5 effective-sample-size shortcut;
- retains the outcome definition as the single-year return in calendar year t+5;
- uses calendar-year joins and calendar-aware Newey-West covariance;
- reports moving-block-bootstrap sensitivity for several block lengths;
- separates actual war years from the broader historical/data-disruption windows;
- computes Volkswagen HHI as a bound because free float is an aggregate, not one owner;
- calculates 40-calendar-year rolling windows, not 40 consecutive complete-case rows.

Dependencies: numpy, pandas, scipy
This script writes a new review output folder and does not overwrite the
original analysis outputs or manuscript tables.
"""
from __future__ import annotations

import json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[2]  # .../P10/ -> package -> /mnt/data? adjusted below
# Prefer the current working directory if it is the actual repository root.
CWD = Path.cwd()
if (CWD / "data" / "historical" / "tidy" / "jst_germany.csv").exists():
    ROOT = CWD
else:
    # When run from the revision package, users may set FORECAST2040_ROOT.
    import os
    env_root = os.environ.get("FORECAST2040_ROOT")
    if env_root:
        ROOT = Path(env_root).expanduser().resolve()

DATA = ROOT / "data" / "historical" / "tidy" / "jst_germany.csv"
DRAWDOWNS = ROOT / "data" / "historical" / "tidy" / "de_equity_drawdowns.csv"
OUT = ROOT / "data" / "model" / "p10_revision_review"
OUT.mkdir(parents=True, exist_ok=True)

SEED = 20261208
HORIZON = 5
HAC_LAGS = 5
HAC_LAG_SENSITIVITY = (1, 3, 5, 10)
BOOTSTRAP_REPS = 5000
BOOTSTRAP_BLOCKS = (5, 10, 15, 20)
ROLLING_CALENDAR_YEARS = 40
ROLLING_MIN_PAIRS = 20  # 50% of a 40-calendar-year window; descriptive only.

# Actual historical war years.
WORLD_WAR_YEARS = set(range(1914, 1919)) | set(range(1939, 1946))
# Broader windows used for a distinct sensitivity because JST bank-credit data
# are unavailable through the WWI/hyperinflation period and parts of 1944-49.
# These are NOT labelled simply as "war years" in the paper.
MACRO_DATA_DISRUPTION_YEARS = set(range(1914, 1927)) | set(range(1944, 1950))


def load_series() -> pd.DataFrame:
    if not DATA.exists():
        raise FileNotFoundError(
            f"Could not find {DATA}. Run this script from the forecast2040-protocol "
            "repository root or set FORECAST2040_ROOT to that directory."
        )
    raw = pd.read_csv(DATA)
    required = {"year", "eq_tr", "debtgdp"}
    missing = required.difference(raw.columns)
    if missing:
        raise ValueError(f"JST input is missing required columns: {sorted(missing)}")
    d = raw[["year", "eq_tr", "debtgdp"]].copy()
    d["year"] = d["year"].astype(int)
    d = d.sort_values("year").drop_duplicates("year").reset_index(drop=True)
    d["dcredit"] = calendar_difference(d, "debtgdp")
    d["eq_lead5"] = calendar_lead(d, "eq_tr", HORIZON)
    d["target_year"] = d["year"] + HORIZON
    return d


def by_year(d: pd.DataFrame, column: str) -> pd.Series:
    return d.set_index("year")[column].sort_index()


def calendar_lead(d: pd.DataFrame, column: str, k: int) -> pd.Series:
    """Return value at calendar year t+k; missing if that exact year is absent."""
    s = by_year(d, column)
    return pd.Series(s.reindex(d["year"] + k).to_numpy(), index=d.index)


def calendar_difference(d: pd.DataFrame, column: str) -> pd.Series:
    """Difference against previous calendar year; never bridge missing years."""
    s = by_year(d, column)
    now = s.reindex(d["year"]).to_numpy()
    previous = s.reindex(d["year"] - 1).to_numpy()
    return pd.Series(now - previous, index=d.index)


def complete_pairs(d: pd.DataFrame) -> pd.DataFrame:
    pair = d[["year", "target_year", "dcredit", "eq_lead5"]].dropna().copy()
    pair["year"] = pair["year"].astype(int)
    pair["target_year"] = pair["target_year"].astype(int)
    return pair.sort_values("year").reset_index(drop=True)


def hac_ols_calendar(y: np.ndarray, x: np.ndarray, years: np.ndarray, lags: int = HAC_LAGS) -> dict:
    """OLS with Bartlett Newey-West HAC covariance keyed to calendar-year gaps."""
    y = np.asarray(y, dtype=float)
    x = np.asarray(x, dtype=float)
    years = np.asarray(years, dtype=int)
    if not (len(y) == len(x) == len(years)):
        raise ValueError("y, x and years must have identical lengths")
    n = len(y)
    if n <= 3:
        raise ValueError("At least four complete observations are required")
    X = np.column_stack([np.ones(n), x])
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    residuals = y - X @ beta
    xtx_inv = np.linalg.inv(X.T @ X)
    score = X * residuals[:, None]
    S = score.T @ score
    loc = {int(year): i for i, year in enumerate(years)}
    for lag in range(1, lags + 1):
        weight = 1.0 - lag / (lags + 1.0)
        gamma = np.zeros((2, 2), dtype=float)
        for i, year in enumerate(years):
            j = loc.get(int(year) + lag)
            if j is not None:
                gamma += np.outer(score[i], score[j])
        S += weight * (gamma + gamma.T)
    covariance = xtx_inv @ S @ xtx_inv
    # Numerical noise can make a tiny diagonal value negative; fail if material.
    diag = np.diag(covariance)
    if np.any(diag < -1e-10):
        raise FloatingPointError(f"Negative HAC variance encountered: {diag}")
    se = np.sqrt(np.maximum(diag, 0.0))
    t_stat = float(beta[1] / se[1]) if se[1] > 0 else float("nan")
    p_value = float(2.0 * stats.norm.sf(abs(t_stat))) if np.isfinite(t_stat) else float("nan")
    ss_total = float(np.sum((y - y.mean()) ** 2))
    ss_resid = float(np.sum(residuals ** 2))
    return {
        "n": int(n),
        "slope": float(beta[1]),
        "intercept": float(beta[0]),
        "hac_se_slope": float(se[1]),
        "hac_z_slope": t_stat,
        "hac_p_normal_approx": p_value,
        "r_squared": 1.0 - ss_resid / ss_total if ss_total > 0 else float("nan"),
        "hac_lags": int(lags),
        "covariance_calendar_aware": True,
    }


def regression_stats(pair: pd.DataFrame, lags: int = HAC_LAGS) -> dict:
    x = pair["dcredit"].to_numpy(dtype=float)
    y = pair["eq_lead5"].to_numpy(dtype=float)
    reg = hac_ols_calendar(y, x, pair["year"].to_numpy(dtype=int), lags=lags)
    reg["pearson_correlation"] = float(np.corrcoef(x, y)[0, 1])
    rho, p_s = stats.spearmanr(x, y)
    reg["spearman_correlation"] = float(rho)
    reg["spearman_p_unadjusted"] = float(p_s)
    reg["first_start_year"] = int(pair["year"].min())
    reg["last_start_year"] = int(pair["year"].max())
    return reg


def block_bootstrap(pair: pd.DataFrame, block_length: int, reps: int = BOOTSTRAP_REPS) -> dict:
    """Moving-block bootstrap over contiguous calendar-year runs of complete pairs."""
    frame = pair.sort_values("year").reset_index(drop=True)
    years = frame["year"].to_numpy(dtype=int)
    x = frame["dcredit"].to_numpy(dtype=float)
    y = frame["eq_lead5"].to_numpy(dtype=float)
    n = len(frame)
    position = {int(year): idx for idx, year in enumerate(years)}
    present = set(position)
    starts = [
        int(year) for year in years
        if all(int(year) + j in present for j in range(block_length))
    ]
    if not starts:
        return {
            "block_length_calendar_years": int(block_length),
            "valid_block_starts": 0,
            "status": "not estimable: no complete consecutive blocks",
        }
    rng = np.random.default_rng(SEED + block_length)
    n_blocks = int(np.ceil(n / block_length))
    corr_draws = np.empty(reps)
    slope_draws = np.empty(reps)
    for b in range(reps):
        chosen = rng.choice(starts, size=n_blocks, replace=True)
        idx = np.concatenate([
            [position[start + j] for j in range(block_length)] for start in chosen
        ])[:n]
        xb = x[idx]
        yb = y[idx]
        corr_draws[b] = np.corrcoef(xb, yb)[0, 1]
        slope_draws[b] = np.polyfit(xb, yb, 1)[0]
    return {
        "block_length_calendar_years": int(block_length),
        "valid_block_starts": int(len(starts)),
        "reps": int(reps),
        "correlation_ci_low_2_5": float(np.percentile(corr_draws, 2.5)),
        "correlation_ci_high_97_5": float(np.percentile(corr_draws, 97.5)),
        "correlation_share_bootstrap_below_zero": float(np.mean(corr_draws < 0)),
        "slope_ci_low_2_5": float(np.percentile(slope_draws, 2.5)),
        "slope_ci_high_97_5": float(np.percentile(slope_draws, 97.5)),
        "slope_share_bootstrap_below_zero": float(np.mean(slope_draws < 0)),
        "status": "ok",
    }


def block_bootstrap_sensitivity(pair: pd.DataFrame) -> pd.DataFrame:
    rows = [block_bootstrap(pair, block) for block in BOOTSTRAP_BLOCKS]
    return pd.DataFrame(rows)


def hac_lag_sensitivity(pair: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for lag in HAC_LAG_SENSITIVITY:
        result = regression_stats(pair, lags=lag)
        rows.append({
            "hac_lags_calendar_years": lag,
            "n": result["n"],
            "slope": result["slope"],
            "hac_se_slope": result["hac_se_slope"],
            "hac_z_slope": result["hac_z_slope"],
            "hac_p_normal_approx": result["hac_p_normal_approx"],
            "r_squared": result["r_squared"],
        })
    return pd.DataFrame(rows)


def exclusion_sensitivity(d: pd.DataFrame) -> pd.DataFrame:
    pair = complete_pairs(d)
    specs = {
        "all_available_pairs": lambda p: np.ones(len(p), dtype=bool),
        "exclude_actual_war_endpoint_years": lambda p: (
            ~p["year"].isin(WORLD_WAR_YEARS) & ~p["target_year"].isin(WORLD_WAR_YEARS)
        ),
        "exclude_broad_macro_disruption_endpoint_years": lambda p: (
            ~p["year"].isin(MACRO_DATA_DISRUPTION_YEARS)
            & ~p["target_year"].isin(MACRO_DATA_DISRUPTION_YEARS)
        ),
        "post_1950_start_and_target": lambda p: (p["year"] >= 1950) & (p["target_year"] <= 2020),
        "post_1980_start_and_target": lambda p: (p["year"] >= 1980) & (p["target_year"] <= 2020),
        "pre_1914_start_and_target": lambda p: (p["year"] < 1914) & (p["target_year"] < 1914),
    }
    rows = []
    for label, fn in specs.items():
        selected = pair.loc[np.asarray(fn(pair), dtype=bool)].copy()
        if len(selected) >= 4:
            stats_row = regression_stats(selected)
        else:
            stats_row = {"n": len(selected), "pearson_correlation": np.nan,
                         "slope": np.nan, "hac_p_normal_approx": np.nan}
        rows.append({"sample_definition": label, **stats_row})
    return pd.DataFrame(rows)


def calendar_rolling_correlations(d: pd.DataFrame) -> pd.DataFrame:
    pair = complete_pairs(d)
    years = pair["year"].to_numpy(dtype=int)
    rows = []
    first = int(d["year"].min())
    last = int(d["year"].max()) - HORIZON
    for start in range(first, last - ROLLING_CALENDAR_YEARS + 2):
        end = start + ROLLING_CALENDAR_YEARS - 1
        w = pair[(pair["year"] >= start) & (pair["year"] <= end)]
        n = len(w)
        if n < ROLLING_MIN_PAIRS:
            continue
        rows.append({
            "window_start": start,
            "window_end": end,
            "valid_pairs": n,
            "correlation": float(w["dcredit"].corr(w["eq_lead5"])),
            "interpretation": "descriptive; not an independent sample of windows",
        })
    return pd.DataFrame(rows)


def vw_hhi_bounds() -> dict:
    """HHI bounds from three named voting blocks plus an aggregated free float."""
    known = np.array([0.533, 0.200, 0.170], dtype=float)
    free_float = 0.097
    hhi_lower = float(np.sum(known ** 2))  # residual dispersed across many holders
    hhi_upper = float(hhi_lower + free_float ** 2)  # all residual treated as one block
    return {
        "voting_blocks": {
            "Porsche_SE": 0.533,
            "Lower_Saxony": 0.200,
            "Qatar_Holding": 0.170,
            "free_float_aggregate": free_float,
        },
        "top_three_share": float(known.sum()),
        "hhi_lower_limit": hhi_lower,
        "hhi_upper_limit": hhi_upper,
        "effective_number_lower_limit": float(1.0 / hhi_upper),
        "effective_number_upper_limit": float(1.0 / hhi_lower),
        "note": (
            "The free-float aggregate is not one beneficial owner. The lower HHI "
            "is the limiting case as the residual is dispersed across many small "
            "holders; the upper HHI treats the whole free float as one block. "
            "The true HHI requires beneficial-owner-level voting data."
        ),
    }


def main() -> None:
    d = load_series()
    pair = complete_pairs(d)
    primary = regression_stats(pair)
    boot = block_bootstrap_sensitivity(pair)
    hac_sensitivity = hac_lag_sensitivity(pair)
    exclusions = exclusion_sensitivity(d)
    rolling = calendar_rolling_correlations(d)
    hhi = vw_hhi_bounds()

    boot.to_csv(OUT / "p10_block_bootstrap_sensitivity.csv", index=False)
    hac_sensitivity.to_csv(OUT / "p10_hac_lag_sensitivity.csv", index=False)
    exclusions.to_csv(OUT / "p10_sample_sensitivity.csv", index=False)
    rolling.to_csv(OUT / "p10_rolling_40_calendar_years.csv", index=False)
    (OUT / "p10_vw_hhi_bounds.json").write_text(json.dumps(hhi, indent=2), encoding="utf-8")

    summary = {
        "analysis_version": "review_reanalysis_2026-12-08",
        "primary_definition": (
            "annual change in bank-credit/GDP in calendar year t versus the "
            "single-year real equity return in calendar year t+5"
        ),
        "complete_pair_count": int(len(pair)),
        "primary_regression": primary,
        "block_bootstrap_sensitivity": boot.to_dict(orient="records"),
        "hac_lag_sensitivity": hac_sensitivity.to_dict(orient="records"),
        "sample_sensitivity": exclusions.to_dict(orient="records"),
        "rolling_calendar_windows": {
            "window_years": ROLLING_CALENDAR_YEARS,
            "minimum_complete_pairs": ROLLING_MIN_PAIRS,
            "n_windows": int(len(rolling)),
            "median_correlation": float(rolling["correlation"].median()) if len(rolling) else None,
            "share_negative": float((rolling["correlation"] < 0).mean()) if len(rolling) else None,
        },
        "volkswagen_hhi": hhi,
        "hac_lag_sensitivity_values": list(HAC_LAG_SENSITIVITY),
        "removed_method": (
            "No n_eff = 123/5, Fisher interval or minimum-detectable-effect estimate "
            "is reported, because the primary outcome is one annual return at t+5, "
            "not a cumulative five-year return window. Dependence is handled through "
            "calendar-aware HAC and a block-length sensitivity analysis."
        ),
        "war_year_definitions": {
            "actual_war_years": ["1914-1918", "1939-1945"],
            "broader_macro_data_disruption_windows": ["1914-1926", "1944-1949"],
            "warning": "Do not label the broader data-disruption windows as war years.",
        },
    }
    (OUT / "p10_revision_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
