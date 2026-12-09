"""Analysis for P10, ownership layers and the capital cycle.

Every number that appears in the manuscript is produced here and written to
data/model/. The script is deliberately explicit: it prints what it computes,
it writes the tables, and it fails loudly if a series is missing.

Leads are joined on the calendar year, not on the row position. The source
series has gaps, and dropping the war years creates more. A row shift would
turn a five year lead into a two year lead across such a gap without any
warning, which is the defect this version removes. Every lead is now the value
of the target series in year t plus k, and it is missing when that year is
missing from the source.

Run with the project virtual environment:
    thesis/.venv/bin/python tools/p10_analysis.py
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "historical" / "tidy" / "jst_germany.csv"
OUT = ROOT / "data" / "model"
OUT.mkdir(parents=True, exist_ok=True)

SEED = 20261208
RNG = np.random.default_rng(SEED)
WAR_YEARS = set(range(1914, 1925)) | set(range(1939, 1949))
HORIZON = 5


def load() -> pd.DataFrame:
    d = pd.read_csv(DATA)
    # Keep every row. Dropping missing credit ratios before differencing would
    # bridge the gaps and turn a five year change into a one year change, which
    # is the mistake this comment exists to prevent.
    d = d[["year", "eq_tr", "debtgdp"]].sort_values("year").reset_index(drop=True)
    d["dcredit"] = calendar_diff(d, "debtgdp")
    d["eq_lead5"] = lead(d, "eq_tr", HORIZON)
    d["dcredit_lead5"] = lead(d, "dcredit", HORIZON)
    d["eq_lag5"] = lead(d, "eq_tr", -HORIZON)
    return d


def _by_year(d: pd.DataFrame, col: str) -> pd.Series:
    return d.set_index("year")[col].sort_index()


def lead(d: pd.DataFrame, col: str, k: int) -> pd.Series:
    """Value of col in calendar year t plus k, missing when that year is absent."""
    s = _by_year(d, col)
    target = d["year"] + k
    return pd.Series(s.reindex(target).to_numpy(), index=d.index)


def calendar_diff(d: pd.DataFrame, col: str) -> pd.Series:
    """Change against the previous calendar year, missing when it is absent."""
    s = _by_year(d, col)
    now = s.reindex(d["year"]).to_numpy()
    before = s.reindex(d["year"] - 1).to_numpy()
    return pd.Series(now - before, index=d.index)


def forward_cumulative(d: pd.DataFrame, col: str, horizon: int = HORIZON) -> pd.Series:
    """Cumulative return from year t plus 1 to year t plus horizon."""
    s = _by_year(d, col)
    out = []
    for year in d["year"]:
        window = [s.get(year + j, np.nan) for j in range(1, horizon + 1)]
        if any(pd.isna(w) for w in window):
            out.append(np.nan)
        else:
            out.append(float(np.prod([1.0 + w for w in window]) - 1.0))
    return pd.Series(out, index=d.index)


def gap_report(d: pd.DataFrame) -> dict:
    """How many five year leads are lost because the target year is missing."""
    rows = int(d["eq_tr"].notna().sum())
    present = int(d["eq_lead5"].notna().sum())
    shift_present = int(d["eq_tr"].shift(-HORIZON).notna().sum())
    return {
        "years_with_return": rows,
        "leads_present_by_year": present,
        "leads_present_by_row_shift": shift_present,
        "difference": shift_present - present,
    }


def lag_table(d: pd.DataFrame) -> pd.DataFrame:
    """Correlation of the credit change with the real return k years ahead."""
    rows = []
    for k in range(-5, 6):
        x = d["dcredit"]
        y = lead(d, "eq_tr", k)
        m = x.notna() & y.notna()
        n = int(m.sum())
        r = float(np.corrcoef(x[m], y[m])[0, 1])
        rows.append(
            {
                "horizon": k,
                "correlation": round(r, 6),
                "observations": n,
                "band_2se": round(2 / np.sqrt(n), 6),
            }
        )
    return pd.DataFrame(rows)


def hac_regression(
    y: np.ndarray, x: np.ndarray, lags: int, years: np.ndarray | None = None
) -> dict:
    """OLS with Newey and West standard errors, computed directly.

    When years are supplied, a lag l pairs observations whose calendar years
    differ by exactly l. Without them the estimator pairs rows, which is only
    correct when every calendar year is present. The distinction matters here
    because the credit ratio is missing for 1914 to 1926 and 1944 to 1949, so
    the estimation sample has gaps even when no rows were dropped.
    """
    n = len(y)
    X = np.column_stack([np.ones(n), x])
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    resid = y - X @ beta
    xtx_inv = np.linalg.inv(X.T @ X)
    Xe = X * resid[:, None]
    # Newey and West with Bartlett weights
    S = Xe.T @ Xe
    if years is None:
        for lag in range(1, lags + 1):
            w = 1 - lag / (lags + 1)
            gamma = Xe[lag:].T @ Xe[:-lag]
            S += w * (gamma + gamma.T)
    else:
        years = np.asarray(years)
        position = {int(year): i for i, year in enumerate(years)}
        for lag in range(1, lags + 1):
            w = 1 - lag / (lags + 1)
            gamma = np.zeros((X.shape[1], X.shape[1]))
            for i, year in enumerate(years):
                j = position.get(int(year) + lag)
                if j is not None:
                    gamma += np.outer(Xe[i], Xe[j])
            S += w * (gamma + gamma.T)
    cov = xtx_inv @ S @ xtx_inv
    se = np.sqrt(np.diag(cov))
    t = beta / se
    ss_tot = float(((y - y.mean()) ** 2).sum())
    ss_res = float((resid ** 2).sum())
    return {
        "slope": float(beta[1]),
        "intercept": float(beta[0]),
        "se_slope": float(se[1]),
        "t_slope": float(t[1]),
        "p_slope": float(2 * (1 - stats.norm.cdf(abs(t[1])))),
        "r2": 1 - ss_res / ss_tot,
        "n": n,
        "lags": lags,
    }


def block_bootstrap(
    d: pd.DataFrame, k: int = HORIZON, block: int = 10, reps: int = 5000
) -> dict:
    """Moving block bootstrap for the correlation at horizon k.

    Blocks are windows of consecutive calendar years, not windows of consecutive
    rows. A block therefore never jumps a gap: every year inside it is present
    in the pair sample. Drawing row blocks instead would treat 1913 and 1927 as
    neighbours, which is the defect this version removes.
    """
    frame = pd.DataFrame(
        {"year": d["year"], "x": d["dcredit"], "y": lead(d, "eq_tr", k)}
    ).dropna()
    frame = frame.sort_values("year").reset_index(drop=True)
    x = frame["x"].to_numpy()
    y = frame["y"].to_numpy()
    years = frame["year"].to_numpy()
    n = len(x)
    point = float(np.corrcoef(x, y)[0, 1])
    present = set(int(v) for v in years)
    position = {int(year): i for i, year in enumerate(years)}
    starts = [int(year) for year in years if all(int(year) + j in present for j in range(block))]
    if not starts:
        raise SystemExit("no consecutive calendar block of the requested length")
    draws = np.empty(reps)
    n_blocks = int(np.ceil(n / block))
    rng = np.random.default_rng(SEED + block)
    for i in range(reps):
        chosen = rng.choice(np.array(starts), n_blocks, replace=True)
        idx = np.concatenate(
            [[position[s + j] for j in range(block)] for s in chosen]
        )[:n]
        draws[i] = np.corrcoef(x[idx], y[idx])[0, 1]
    return {
        "point": point,
        "ci_low": float(np.percentile(draws, 2.5)),
        "ci_high": float(np.percentile(draws, 97.5)),
        "share_below_zero": float((draws < 0).mean()),
        "reps": reps,
        "block": block,
        "valid_starts": int(len(starts)),
    }


def block_sensitivity(d: pd.DataFrame, blocks: tuple[int, ...] = (5, 10, 15, 20)) -> pd.DataFrame:
    """Block-length profile of the correlation, with one seed per block length."""
    rows = []
    for block in blocks:
        res = block_bootstrap(d, block=block)
        rows.append(
            {
                "block_length_calendar_years": block,
                "valid_block_starts": res["valid_starts"],
                "reps": res["reps"],
                "correlation_ci_low": round(res["ci_low"], 6),
                "correlation_ci_high": round(res["ci_high"], 6),
                "share_below_zero": round(res["share_below_zero"], 4),
            }
        )
    return pd.DataFrame(rows)


def subsamples(d: pd.DataFrame) -> pd.DataFrame:
    windows = {
        "1870 to 1913": (1870, 1913),
        "1914 to 1948": (1914, 1948),
        "1949 to 1990": (1949, 1990),
        "1991 to 2020": (1991, 2020),
        "1870 to 2020": (1870, 2020),
    }
    rows = []
    for label, (a, b) in windows.items():
        # A pair belongs to the window only if both endpoints do. Otherwise a
        # return from outside the window would be attributed to a credit change
        # inside it, which is the same class of error as a row shift.
        s = d[(d["year"] >= a) & (d["year"] + HORIZON <= b)]
        x = s["dcredit"]
        y = s["eq_lead5"]
        m = x.notna() & y.notna()
        n = int(m.sum())
        r = float(np.corrcoef(x[m], y[m])[0, 1]) if n > 3 else np.nan
        beta = np.nan
        if n > 3:
            beta = float(np.polyfit(x[m], y[m], 1)[0])
        rows.append({"window": label, "n": n, "correlation": round(r, 6), "slope": round(beta, 6)})
    return pd.DataFrame(rows)


def exclusions(d: pd.DataFrame) -> pd.DataFrame:
    rows = []
    base = d.copy()
    # Two definitions of the war exclusion. The strict one drops a pair when
    # either endpoint falls in a war year, so no war return enters the estimate.
    # The loose one drops only rows dated in a war year and is kept as a
    # robustness row, because it still admits war returns as targets.
    strict = base[
        (~base["year"].isin(WAR_YEARS)) & (~(base["year"] + HORIZON).isin(WAR_YEARS))
    ]
    variants = {
        "all years": base,
        "without 1923": base[base["year"] != 1923],
        "without war years, both ends": strict,
        "without war years, dated rows only": base[~base["year"].isin(WAR_YEARS)],
        "after 1950": base[base["year"] >= 1950],
    }
    for label, s in variants.items():
        x = s["dcredit"]
        y = s["eq_lead5"]
        m = x.notna() & y.notna()
        n = int(m.sum())
        r = float(np.corrcoef(x[m], y[m])[0, 1])
        rho, p = stats.spearmanr(x[m], y[m])
        reg = hac_regression(
            y[m].to_numpy(), x[m].to_numpy(), lags=5, years=s.loc[m, "year"].to_numpy()
        )
        rows.append(
            {
                "variant": label,
                "n": n,
                "pearson": round(r, 6),
                "spearman": round(float(rho), 6),
                "spearman_p": round(float(p), 6),
                "hac_slope": round(reg["slope"], 6),
                "hac_t": round(reg["t_slope"], 6),
                "hac_p": round(reg["p_slope"], 6),
                "r2": round(reg["r2"], 6),
            }
        )
    return pd.DataFrame(rows)


def reverse_test(d: pd.DataFrame) -> dict:
    """Does the five year return predict later credit growth?"""
    x = d["eq_tr"]
    y = d["dcredit_lead5"]
    m = x.notna() & y.notna()
    reg = hac_regression(
        y[m].to_numpy(), x[m].to_numpy(), lags=5, years=d.loc[m, "year"].to_numpy()
    )
    reg["correlation"] = float(np.corrcoef(x[m], y[m])[0, 1])
    return reg


def cumulative_test(d: pd.DataFrame, horizon: int = HORIZON) -> dict:
    """The five year cumulative real return instead of the single year return."""
    growth = forward_cumulative(d, "eq_tr", horizon)
    pair = pd.concat([d[["year", "dcredit"]], growth.rename("growth")], axis=1).dropna()
    x, y = pair["dcredit"].to_numpy(), pair["growth"].to_numpy()
    reg = hac_regression(y, x, lags=horizon, years=pair["year"].to_numpy())
    reg["correlation"] = float(np.corrcoef(x, y)[0, 1])
    return reg


def log_credit_test(d: pd.DataFrame, horizon: int = HORIZON) -> dict:
    """Log growth of the credit ratio as the regressor, on calendar years."""
    lc = calendar_diff(d.assign(log_debt=np.log(d["debtgdp"])), "log_debt")
    pair = pd.concat([d[["year"]], lc.rename("lc"), d["eq_lead5"]], axis=1).dropna()
    x, y = pair["lc"].to_numpy(), pair["eq_lead5"].to_numpy()
    reg = hac_regression(y, x, lags=horizon, years=pair["year"].to_numpy())
    reg["correlation"] = float(np.corrcoef(x, y)[0, 1])
    return reg


def rolling_correlation(d: pd.DataFrame, window: int = 40, min_pairs: int = 20) -> dict:
    """Correlation over windows of 40 calendar years, not 40 complete-case rows.

    A window is a fixed span of calendar time, so a gap inside the span reduces
    the number of usable pairs instead of shifting the window forward. The last
    window ends in the last year with a five year outcome, not in the last year
    of the price series.
    """
    pair = pd.DataFrame(
        {"year": d["year"], "x": d["dcredit"], "y": d["eq_lead5"]}
    ).dropna()
    first = int(d["year"].min())
    last = int(d["year"].max()) - HORIZON
    rows = []
    for start in range(first, last - window + 2):
        end = start + window - 1
        w = pair[(pair["year"] >= start) & (pair["year"] <= end)]
        if len(w) < min_pairs:
            continue
        rows.append(
            {
                "window_start": start,
                "window_end": end,
                "pairs": int(len(w)),
                "correlation": float(w["x"].corr(w["y"])),
            }
        )
    frame = pd.DataFrame(rows)
    r = frame["correlation"]
    return {
        "window": window,
        "minimum_pairs": min_pairs,
        "first_year": int(frame["window_start"].iloc[0]),
        "last_year": int(frame["window_start"].iloc[-1]),
        "last_window_end": int(frame["window_end"].iloc[-1]),
        "min": float(r.min()),
        "max": float(r.max()),
        "median": float(r.median()),
        "share_negative": float((r < 0).mean()),
        "n_windows": int(len(r)),
    }


def drawdown_stats() -> dict:
    dd = pd.read_csv(ROOT / "data" / "historical" / "tidy" / "de_equity_drawdowns.csv")
    depth = dd.iloc[:, 2].to_numpy(dtype=float)
    years = dd.iloc[:, 3].to_numpy(dtype=float)
    rho, p = stats.spearmanr(depth, years)
    pear, ppear = stats.pearsonr(depth, years)
    return {
        "episodes": int(len(dd)),
        "depth_duration_spearman": float(rho),
        "p_value": float(p),
        "depth_duration_pearson": float(pear),
        "pearson_p": float(ppear),
        "deepest": float(depth.min()),
        "median_recovery": float(np.median(years)),
        "max_recovery": float(years.max()),
    }


def ownership_concentration() -> dict:
    """Herfindahl index of voting rights at Volkswagen, 31 December 2025."""
    votes = {"Porsche SE": 53.3, "Lower Saxony": 20.0, "Qatar Holding": 17.0, "free float": 9.7}
    shares = np.array(list(votes.values())) / 100
    hhi = float((shares ** 2).sum())
    top3 = float(sum(sorted(shares)[-3:]))
    return {"hhi": hhi, "top3": top3, "effective_number": 1 / hhi, "votes": votes}


CONTROL_INSTRUMENTS = {
    "blocking_minority",
    "statutory_blocking_minority",
    "dual_class_share",
    "pyramid",
    "jv_contract",
    "trusteeship",
}


def register_summary() -> dict:
    """Counts and shares in the ownership register, from the register CSV.

    Every count in section 6.7 and in Appendix B of the manuscript is produced
    here. The function reads the ownership subset written by
    tools/build_p10_register.py, so a change to a coding rule changes the
    manuscript numbers rather than leaving them behind in the text.
    """
    path = ROOT / "data" / "reference" / "oem_history_ownership.csv"
    own = pd.read_csv(path, dtype=str, keep_default_na=False)
    full = pd.read_csv(
        ROOT / "data" / "reference" / "oem_history.csv",
        dtype=str,
        keep_default_na=False,
    )
    own["year"] = own["year"].astype(int)
    n = len(own)

    def counts(column: str) -> dict:
        return {k: int(v) for k, v in own[column].value_counts().sort_index().items()}

    def shares(column: str) -> dict:
        return {k: round(v / n, 6) for k, v in counts(column).items()}

    control = {}
    for layer, sub in own.groupby("layer"):
        used = int(sub["instrument"].isin(CONTROL_INSTRUMENTS).sum())
        control[layer] = {
            "events": int(len(sub)),
            "control_instruments": used,
            "share": round(used / len(sub), 6),
        }

    pre = own[own["year"] < 1980]
    post = own[own["year"] >= 1980]
    late = ("strategic", "institutional", "foreign_private")
    period = {}
    for label, sub in (("before_1980", pre), ("from_1980", post)):
        k = int(sub["layer"].isin(late).sum())
        period[label] = {
            "events": int(len(sub)),
            "strategic_institutional_foreign_private": k,
            "share": round(k / len(sub), 6) if len(sub) else None,
        }

    summary = {
        "rows_total": int(len(full)),
        "ownership_events": n,
        "context_rows": int(len(full)) - n,
        "layer_counts": counts("layer"),
        "layer_shares": shares("layer"),
        "event_type_counts": counts("event_type"),
        "instrument_counts": counts("instrument"),
        "stake_type_counts": counts("stake_type"),
        "status_counts": counts("transaction_status"),
        "control_instruments_by_layer": control,
        "period_composition": period,
    }

    rows = []
    for dimension in (
        "layer_counts",
        "event_type_counts",
        "instrument_counts",
        "stake_type_counts",
        "status_counts",
    ):
        for value, count in summary[dimension].items():
            rows.append(
                {
                    "dimension": dimension.replace("_counts", ""),
                    "value": value,
                    "count": count,
                    "share_of_events": round(count / n, 6),
                }
            )
    pd.DataFrame(rows).to_csv(OUT / "p10_register_summary.csv", index=False)
    return summary


def main() -> None:
    d = load()
    print(f"years {int(d['year'].min())} to {int(d['year'].max())}, rows {len(d)}")

    gaps = gap_report(d)
    print("\nfive year leads, by calendar year against by row position")
    print(json.dumps(gaps, indent=2))

    lags = lag_table(d)
    lags.to_csv(OUT / "p10_lag_correlations.csv", index=False)
    print("\nlag correlations")
    print(lags.to_string(index=False))

    pair5 = pd.concat([d[["year", "dcredit"]], d["eq_lead5"]], axis=1).dropna()
    reg5 = hac_regression(
        pair5["eq_lead5"].to_numpy(),
        pair5["dcredit"].to_numpy(),
        lags=5,
        years=pair5["year"].to_numpy(),
    )
    reg5["correlation"] = float(pair5["dcredit"].corr(pair5["eq_lead5"]))
    print("\nHAC regression, horizon 5")
    print(json.dumps({k: round(v, 6) if isinstance(v, float) else v for k, v in reg5.items()}, indent=2))

    boot = block_bootstrap(d)
    print("\nblock bootstrap")
    print(json.dumps({k: round(v, 6) if isinstance(v, float) else v for k, v in boot.items()}, indent=2))

    boots = block_sensitivity(d)
    boots.to_csv(OUT / "p10_bootstrap_sensitivity.csv", index=False)
    print("\nblock length sensitivity")
    print(boots.to_string(index=False))

    subs = subsamples(d)
    subs.to_csv(OUT / "p10_subsamples.csv", index=False)
    print("\nsubsamples")
    print(subs.to_string(index=False))

    exc = exclusions(d)
    exc.to_csv(OUT / "p10_exclusions.csv", index=False)
    print("\nexclusions")
    print(exc.to_string(index=False))

    rev = reverse_test(d)
    print("\nreverse test")
    print(json.dumps({k: round(v, 6) if isinstance(v, float) else v for k, v in rev.items()}, indent=2))

    cum = cumulative_test(d)
    print("\ncumulative five year return")
    print(json.dumps({k: round(v, 6) if isinstance(v, float) else v for k, v in cum.items()}, indent=2))

    logc = log_credit_test(d)
    print("\nlog credit growth")
    print(json.dumps({k: round(v, 6) if isinstance(v, float) else v for k, v in logc.items()}, indent=2))

    roll = rolling_correlation(d)
    print("\nrolling correlation")
    print(json.dumps({k: round(v, 6) if isinstance(v, float) else v for k, v in roll.items()}, indent=2))

    dd = drawdown_stats()
    print("\ndrawdowns")
    print(json.dumps({k: round(v, 6) if isinstance(v, float) else v for k, v in dd.items()}, indent=2))

    own = ownership_concentration()
    print("\nownership")
    print(json.dumps({k: round(v, 6) if isinstance(v, float) else v for k, v in own.items()}, indent=2))

    reg = register_summary()
    print("\nregister summary")
    print(json.dumps(reg, indent=2))

    summary = {
        "calendar_year_leads": True,
        "gap_report": gaps,
        "lag_table": lags.to_dict(orient="records"),
        "regression_h5": reg5,
        "bootstrap_h5": boot,
        "bootstrap_sensitivity": boots.to_dict(orient="records"),
        "subsamples": subs.to_dict(orient="records"),
        "exclusions": exc.to_dict(orient="records"),
        "reverse": rev,
        "cumulative": cum,
        "log_credit": logc,
        "rolling": roll,
        "drawdowns": dd,
        "ownership": own,
        "register": reg,
    }
    (OUT / "p10_summary.json").write_text(json.dumps(summary, indent=2))
    print(f"\nwritten to {OUT}")


if __name__ == "__main__":
    main()
