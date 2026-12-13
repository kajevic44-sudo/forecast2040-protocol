"""P02 version 3.0: published battery footprints as dated estimates.

The unit of observation is a published cradle-to-gate greenhouse gas estimate
for an automotive lithium-ion battery, expressed in kilograms of carbon
dioxide equivalent per kilowatt hour of capacity. Each record carries the year
of publication, the level of the assessment (cell or pack), the chemistry
where the source states it, the region and the compilation in which the value
is reported.

The script reports three things. First, how published values are distributed
and how wide the spread is inside a single year. Second, how much of the
variation in the logarithm of the footprint is associated with the year of
publication, with and without controls. Third, what the spread implies for a
carbon payback calculation.

Input   data/model/p02_vintages_v3.csv
Output  data/model/p02_v3/summary.json
        data/model/p02_v3/regressions.csv
        data/model/p02_v3/variance.csv
        data/model/p02_v3/robustness.csv
        data/model/p02_v3/spread.csv
        data/model/p02_v3/payback.csv
        figures/fig27_p02_vintages.png
        figures/fig28_p02_spread.png

Usage
    .venv/bin/python tools/p02_model_v3.py
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "model" / "p02_vintages_v3.csv"
OUT = ROOT / "data" / "model" / "p02_v3"
FIG = ROOT / "figures"

NAVY = "#1f3b57"
GOLD = "#b08d3f"
GREY = "#7a8a94"

# Illustrative use phase assumptions, stated in the paper.
BATTERY_KWH = 75.0
EV_CONSUMPTION_KWH_PER_KM = 0.18
GRID_G_PER_KWH = 250.0
PETROL_G_PER_KM = 120.0


def load() -> pd.DataFrame:
    frame = pd.read_csv(DATA)
    frame["log_mid"] = np.log(frame["value_mid"])
    frame["range"] = frame["value_high"] - frame["value_low"]
    frame["pack"] = (frame["level"] == "pack").astype(int)
    frame["cell"] = (frame["level"] == "cell").astype(int)
    return frame


def design(frame: pd.DataFrame, controls: str) -> pd.DataFrame:
    """Controls: none, level, or level_region."""
    columns = {"const": np.ones(len(frame)), "year": frame["year"].astype(float)}
    if controls in {"level", "level_region"} and frame["pack"].nunique() > 1:
        columns["pack"] = frame["pack"].astype(float)
    if controls == "level_region":
        for region, name in [("China", "china"), ("United States", "usa"), ("Europe", "europe")]:
            if (frame["region"] == region).any():
                columns[f"region_{name}"] = (frame["region"] == region).astype(float)
    matrix = pd.DataFrame(columns)
    keep = [c for c in matrix.columns if matrix[c].nunique() > 1 or c == "const"]
    return matrix[keep]


def fit(frame: pd.DataFrame, controls: str, weights: pd.Series | None = None) -> dict:
    x = design(frame, controls)
    model = sm.WLS(frame["log_mid"], x, weights=weights) if weights is not None else sm.OLS(frame["log_mid"], x)
    result = model.fit(cov_type="HC1")
    beta = float(result.params["year"])
    ci = result.conf_int().loc["year"].tolist()
    span = float(frame["year"].max() - frame["year"].min())
    return {
        "n": int(result.nobs),
        "k": int(x.shape[1]),
        "year_coef": beta,
        "year_se": float(result.bse["year"]),
        "ci_low": float(ci[0]),
        "ci_high": float(ci[1]),
        "p_value": float(result.pvalues["year"]),
        "pct_per_year": float(100 * (np.exp(beta) - 1)),
        "pct_total": float(100 * (np.exp(beta * span) - 1)),
        "r2": float(result.rsquared),
        "params": {k: float(v) for k, v in result.params.items()},
    }


def variance_decomposition(frame: pd.DataFrame) -> dict:
    grand = frame["log_mid"].mean()
    total_ss = float(((frame["log_mid"] - grand) ** 2).sum())
    between_ss = float(sum(len(g) * (g.mean() - grand) ** 2 for _, g in frame.groupby("year")["log_mid"]))
    within_ss = total_ss - between_ss
    year_only = sm.OLS(frame["log_mid"], sm.add_constant(frame[["year"]])).fit()
    levels = sm.OLS(frame["log_mid"], design(frame, "level")).fit()
    full = sm.OLS(frame["log_mid"], design(frame, "level_region")).fit()
    return {
        "total_ss": total_ss,
        "between_year_ss": between_ss,
        "within_year_ss": within_ss,
        "between_share": between_ss / total_ss,
        "within_share": within_ss / total_ss,
        "r2_year_only": float(year_only.rsquared),
        "r2_level": float(levels.rsquared),
        "r2_level_region": float(full.rsquared),
        "n_years": int(frame["year"].nunique()),
        "n_records": int(len(frame)),
    }


def spread_table(frame: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for year, group in frame.groupby("year"):
        rows.append({
            "year": int(year),
            "n": int(len(group)),
            "min": float(group["value_mid"].min()),
            "max": float(group["value_mid"].max()),
            "median": float(group["value_mid"].median()),
            "ratio_max_min": float(group["value_mid"].max() / group["value_mid"].min()),
        })
    return pd.DataFrame(rows)


def payback(frame: pd.DataFrame) -> pd.DataFrame:
    avoided = PETROL_G_PER_KM - EV_CONSUMPTION_KWH_PER_KM * GRID_G_PER_KWH
    rows = []
    for _, row in frame.sort_values("year").iterrows():
        production = row["value_mid"] * BATTERY_KWH
        rows.append({
            "study": row["study"],
            "year": int(row["year"]),
            "g_per_kwh": row["value_mid"],
            "production_kg": production,
            "avoided_g_per_km": avoided,
            "payback_km": production * 1000 / avoided,
        })
    return pd.DataFrame(rows)


def robustness(frame: pd.DataFrame) -> pd.DataFrame:
    rows = []

    def add(name: str, subset: pd.DataFrame, controls: str, weights=None) -> None:
        if len(subset) < 6:
            return
        result = fit(subset, controls, weights)
        rows.append({"specification": name, **{k: result[k] for k in
                     ["n", "k", "year_coef", "year_se", "ci_low", "ci_high", "p_value",
                      "pct_per_year", "pct_total", "r2"]}})

    add("OLS, year only", frame, "none")
    add("OLS, year and level", frame, "level")
    add("OLS, year, level and region", frame, "level_region")
    weights = 1.0 / (1.0 + frame["range"]) ** 2
    add("WLS, inverse range squared", frame, "level", weights)
    add("Drop top-down outlier", frame[frame["study"] != "Ambrose and Kendall"], "level")
    add("Pack level only", frame[frame["level"] == "pack"], "none")
    add("From 2015 onward", frame[frame["year"] >= 2015], "level")
    add("Exclude the 2024 record", frame[frame["year"] <= 2023], "level")
    add("Europe only", frame[frame["region"] == "Europe"], "level")

    slope, intercept, low, high = stats.theilslopes(frame["log_mid"], frame["year"])
    rows.append({
        "specification": "Theil-Sen slope on year",
        "n": len(frame), "k": 2,
        "year_coef": float(slope), "year_se": float("nan"),
        "ci_low": float(low), "ci_high": float(high), "p_value": float("nan"),
        "pct_per_year": float(100 * (np.exp(slope) - 1)),
        "pct_total": float(100 * (np.exp(slope * 13) - 1)), "r2": float("nan"),
    })
    quant = sm.QuantReg(frame["log_mid"], design(frame, "none")).fit(q=0.5)
    rows.append({
        "specification": "Median regression, year only",
        "n": len(frame), "k": 2,
        "year_coef": float(quant.params["year"]),
        "year_se": float(quant.bse["year"]),
        "ci_low": float(quant.conf_int().loc["year", 0]),
        "ci_high": float(quant.conf_int().loc["year", 1]),
        "p_value": float(quant.pvalues["year"]),
        "pct_per_year": float(100 * (np.exp(quant.params["year"]) - 1)),
        "pct_total": float(100 * (np.exp(quant.params["year"] * 13) - 1)),
        "r2": float("nan"),
    })
    return pd.DataFrame(rows)


def figures(frame: pd.DataFrame, main: dict, spread: pd.DataFrame) -> None:
    fig, ax = plt.subplots(figsize=(7.4, 4.2))
    colors = {"pack": NAVY, "cell": GOLD}
    for level, group in frame.groupby("level"):
        ax.scatter(group["year"], group["value_mid"], s=38, color=colors.get(level, GREY),
                   label=f"{level} level", zorder=3, alpha=0.9)
    for _, row in frame.iterrows():
        ax.vlines(row["year"], row["value_low"], row["value_high"],
                  color=colors.get(row["level"], GREY), alpha=0.28, lw=2.0, zorder=1)
    years = np.linspace(frame["year"].min(), frame["year"].max(), 100)
    baseline = main["params"]["const"] + main["params"].get("pack", 0)
    fitted = np.exp(baseline + main["params"]["year"] * years)
    ax.plot(years, fitted, color=GOLD, lw=1.8, zorder=4, label="fitted line, pack level")
    ax.set_xlabel("year of publication")
    ax.set_ylabel("cradle-to-gate greenhouse gas intensity, kg CO2e per kWh")
    ax.set_title("Published battery footprints decline with the date of the study", loc="left", fontsize=10.5)
    ax.legend(frameon=False, fontsize=8)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIG / "fig27_p02_vintages.png", dpi=220)
    plt.close(fig)

    multi = spread[spread["n"] >= 2]
    fig, ax = plt.subplots(figsize=(7.4, 3.6))
    ax.plot(multi["year"], multi["ratio_max_min"], marker="o", color=NAVY, lw=1.6)
    ax.axhline(1.0, color=GREY, lw=0.8, ls=":")
    ax.set_xlabel("year of publication")
    ax.set_ylabel("highest divided by lowest value in the same year")
    ax.set_title("Inside a single year, published values still differ by a factor of two to eight",
                 loc="left", fontsize=10.5)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIG / "fig28_p02_spread.png", dpi=220)
    plt.close(fig)


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    FIG.mkdir(exist_ok=True)
    frame = load()
    models = {name: fit(frame, controls) for name, controls in
              [("year only", "none"), ("year and level", "level"), ("year, level and region", "level_region")]}
    pd.DataFrame([{"model": name, **{k: models[name][k] for k in
                  ["n", "k", "year_coef", "year_se", "ci_low", "ci_high", "p_value", "pct_per_year", "pct_total", "r2"]}}
                  for name in models]).to_csv(OUT / "regressions.csv", index=False)

    variance = variance_decomposition(frame)
    pd.DataFrame([variance]).to_csv(OUT / "variance.csv", index=False)

    robust = robustness(frame)
    robust.to_csv(OUT / "robustness.csv", index=False)

    spread = spread_table(frame)
    spread.to_csv(OUT / "spread.csv", index=False)

    pay = payback(frame)
    pay.to_csv(OUT / "payback.csv", index=False)

    multi_ratios = spread.loc[spread["n"] >= 2, "ratio_max_min"]
    summary = {
        "n_records": int(len(frame)),
        "years": [int(frame["year"].min()), int(frame["year"].max())],
        "median_value": float(frame["value_mid"].median()),
        "min_value": float(frame["value_mid"].min()),
        "max_value": float(frame["value_mid"].max()),
        "overall_ratio": float(frame["value_mid"].max() / frame["value_mid"].min()),
        "median_within_year_ratio": float(multi_ratios.median()),
        "models": models,
        "variance": variance,
        "robustness": robust.to_dict(orient="records"),
        "payback": {
            "battery_kwh": BATTERY_KWH,
            "grid_g_per_kwh": GRID_G_PER_KWH,
            "petrol_g_per_km": PETROL_G_PER_KM,
            "avoided_g_per_km": PETROL_G_PER_KM - EV_CONSUMPTION_KWH_PER_KM * GRID_G_PER_KWH,
            "min_km": float(pay["payback_km"].min()),
            "max_km": float(pay["payback_km"].max()),
            "ratio": float(pay["payback_km"].max() / pay["payback_km"].min()),
        },
    }
    json.dump(summary, open(OUT / "summary.json", "w"), indent=1)
    figures(frame, models["year and level"], spread)
    print(pd.DataFrame([{"model": n, **{k: models[n][k] for k in ["n", "k", "year_coef", "p_value", "pct_per_year", "pct_total", "r2"]}} for n in models]).to_string(index=False))
    print(pd.DataFrame([variance]).to_string(index=False))
    print(robust[["specification", "n", "year_coef", "p_value", "pct_per_year", "pct_total"]].to_string(index=False))
    print(spread.to_string(index=False))
    print(f"median within-year ratio {summary['median_within_year_ratio']:.2f}, overall ratio {summary['overall_ratio']:.1f}")
    print(f"payback km {summary['payback']['min_km']:.0f} to {summary['payback']['max_km']:.0f}, ratio {summary['payback']['ratio']:.1f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
