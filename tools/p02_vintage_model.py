#!/usr/bin/env python3
"""P02: pairwise decompositions of published battery footprint ranges.

The IVL and Xu estimates are not pooled, because their functional units and
modelling status differ. Each source family is decomposed on its own, and the
uniform-on-range shape is an explicit illustration, not a probability model.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "model"
OUT.mkdir(parents=True, exist_ok=True)
SEED = 20261208
N_DRAWS = 200_000

SOURCES = [
    {"key": "IVL_2017_published", "year": 2017, "low": 150.0, "high": 200.0,
     "family": "IVL battery-capacity estimates", "status": "published literature review",
     "unit": "kg CO2e per kWh battery capacity",
     "boundary_note": "The 2019 IVL report states that the earlier range included about 15 kg CO2e/kWh associated with recycling."},
    {"key": "IVL_2019_published", "year": 2019, "low": 61.0, "high": 106.0,
     "family": "IVL battery-capacity estimates", "status": "published estimate on selected transparent data",
     "unit": "kg CO2e per kWh battery capacity",
     "boundary_note": "The 61 to 106 range excludes the recycling contribution included in the earlier range."},
    {"key": "Xu_2020_baseline", "year": 2020, "low": 41.0, "high": 89.0,
     "family": "Xu et al. prospective cell-production model", "status": "modelled 2020 baseline",
     "unit": "kg CO2e per kWh cell production",
     "boundary_note": "Prospective model across eight chemistries and three regions; not interchangeable with the IVL capacity ranges."},
    {"key": "Xu_2050_projection", "year": 2050, "low": 10.0, "high": 45.0,
     "family": "Xu et al. prospective cell-production model", "status": "2050 scenario projection",
     "unit": "kg CO2e per kWh cell production",
     "boundary_note": "The source reports 10 to 45 kg CO2e/kWh for 2050, not 2030."},
]
RECYCLING_SENSITIVITY = 15.0
PACK_KWH = 75.0
WHEEL_KWH_PER_KM = 0.18
CHARGING_EFFICIENCY = 0.90
ICE_TAILPIPE_G_PER_KM = 120.0
ICE_UPSTREAM_MULTIPLIER = 1.20
ANNUAL_KM = 15_000.0
LIFETIME_KM = 200_000.0
GRID_SCENARIOS = {"low_carbon_grid": 50.0, "EU_average_proxy": 210.0,
                  "higher_carbon_grid": 400.0, "coal_heavy_grid": 700.0}


def decompose(items, weights=None, shape="uniform"):
    k = len(items)
    lows = np.array([x["low"] for x in items], float)
    highs = np.array([x["high"] for x in items], float)
    means = (lows + highs) / 2.0
    divisor = 12.0 if shape == "uniform" else 24.0
    conditional = (highs - lows) ** 2 / divisor
    w = np.array(weights, float) if weights else np.full(k, 1.0 / k)
    mu = float(np.sum(w * means))
    within = float(np.sum(w * conditional))
    between = float(np.sum(w * (means - mu) ** 2))
    total = within + between
    return {"mean": mu, "within": within, "between": between, "total": total,
            "within_sd": within ** 0.5, "between_sd": between ** 0.5,
            "total_sd": total ** 0.5, "share": between / total}


def monte_carlo(items, seed, n=N_DRAWS):
    lows = np.array([x["low"] for x in items], float)
    highs = np.array([x["high"] for x in items], float)
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(items), n)
    draws = rng.uniform(lows[idx], highs[idx])
    return {"p05": float(np.percentile(draws, 5)), "p50": float(np.percentile(draws, 50)),
            "p95": float(np.percentile(draws, 95)), "sample_mean": float(draws.mean()),
            "sample_sd": float(draws.std(ddof=1))}


def payback(grid, impact):
    battery = impact * PACK_KWH
    wall = WHEEL_KWH_PER_KM / CHARGING_EFFICIENCY
    bev = wall * grid
    ice = ICE_TAILPIPE_G_PER_KM * ICE_UPSTREAM_MULTIPLIER
    avoided = ice - bev
    km = battery * 1000.0 / avoided if avoided > 0 else None
    return {"battery_t": battery / 1000.0, "payback_km": km,
            "payback_years": km / ANNUAL_KM if km else None,
            "saving_t": (avoided * LIFETIME_KM / 1000.0 - battery) / 1000.0}


def main():
    pd.DataFrame(SOURCES).to_csv(OUT / "p02_source_ranges_corrected.csv", index=False)
    ivl = [SOURCES[0], SOURCES[1]]
    adjusted = [{**SOURCES[0], "low": 135.0, "high": 185.0, "key": "IVL_2017_recycling_adjusted"}, SOURCES[1]]
    xu = [SOURCES[2], SOURCES[3]]
    pairs = {"IVL_published_ranges_unadjusted": ivl,
             "IVL_2017_minus_15_recycling_sensitivity": adjusted,
             "Xu_2020_baseline_vs_2050_projection": xu}
    summary = {"seed": SEED, "draws_per_pair": N_DRAWS,
               "pooled_four_source_case": "withdrawn: the source families are not sufficiently harmonised",
               "pairwise_results": {}}
    for i, (name, items) in enumerate(pairs.items()):
        d = decompose(items)
        mc = monte_carlo(items, SEED + i)
        summary["pairwise_results"][name] = {
            "sources": [x["key"] for x in items], "n_draws": N_DRAWS,
            "mean_kg_co2e_per_kwh": d["mean"], "within_variance": d["within"],
            "between_variance": d["between"], "total_variance": d["total"],
            "within_sd": d["within_sd"], "between_sd": d["between_sd"],
            "total_sd": d["total_sd"], "between_share": d["share"],
            **mc}
    pd.DataFrame([{"comparison": k, **{kk: vv for kk, vv in v.items() if kk != "sources"}}
                  for k, v in summary["pairwise_results"].items()]).to_csv(
        OUT / "p02_pairwise_decomposition.csv", index=False)

    # Robustness variants
    variants = {
        "ivl_uniform_50_50": decompose(ivl),
        "ivl_triangular_50_50": decompose(ivl, shape="triangular"),
        "ivl_uniform_25_75": decompose(ivl, weights=[0.25, 0.75]),
        "ivl_uniform_10_90": decompose(ivl, weights=[0.10, 0.90]),
        "ivl_adjusted_uniform_50_50": decompose(adjusted),
        "ivl_adjusted_triangular_50_50": decompose(adjusted, shape="triangular"),
        "xu_uniform_50_50": decompose(xu),
        "xu_triangular_50_50": decompose(xu, shape="triangular"),
    }
    summary["robustness"] = {k: {"between_share": v["share"], "mean": v["mean"],
                                 "between_sd": v["between_sd"], "within_sd": v["within_sd"]}
                             for k, v in variants.items()}
    pd.DataFrame([{"variant": k, **v} for k, v in summary["robustness"].items()]).to_csv(
        OUT / "p02_robustness_variants.csv", index=False)

    # Vintage table used by the figures
    rows = []
    for s in SOURCES:
        rows.append({"vintage": s["year"], "source": s["key"], "low": s["low"], "high": s["high"],
                     "mean": (s["low"] + s["high"]) / 2.0, "status": s["status"]})
    pd.DataFrame(rows).to_csv(OUT / "p02_vintages.csv", index=False)

    pay_rows = []
    values = [("IVL_2017", 175.0), ("IVL_2017_minus_15", 160.0), ("IVL_2019", 83.5),
              ("Xu_2020", 65.0), ("Xu_2050", 27.5)]
    for key, impact in values:
        for grid_key, grid in GRID_SCENARIOS.items():
            p = payback(grid, impact)
            pay_rows.append({"source": key, "impact": impact, "grid": grid,
                             "grid_scenario": grid_key, **p})
    pay = pd.DataFrame(pay_rows)
    pay.to_csv(OUT / "p02_payback_scenarios.csv", index=False)
    pay[pay.grid_scenario == "EU_average_proxy"].to_csv(OUT / "p02_payback_by_vintage.csv", index=False)
    summary["payback_eu_average"] = pay[pay.grid_scenario == "EU_average_proxy"].to_dict(orient="records")
    summary["assumptions"] = {"pack_kwh": PACK_KWH, "wheel_kwh_per_km": WHEEL_KWH_PER_KM,
                              "charging_efficiency": CHARGING_EFFICIENCY, "annual_km": ANNUAL_KM,
                              "lifetime_km": LIFETIME_KM, "grid_scenarios": GRID_SCENARIOS,
                              "warning": "Battery-production payback illustration only, not a full vehicle LCA and not the Article 7 metric."}
    (OUT / "p02_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps({k: {kk: round(vv, 4) if isinstance(vv, float) else vv
                          for kk, vv in v.items() if isinstance(vv, (int, float))}
                      for k, v in summary["pairwise_results"].items()}, indent=2))


if __name__ == "__main__":
    main()
