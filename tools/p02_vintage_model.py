#!/usr/bin/env python3
"""P02: data vintage in traction battery life cycle assessment.

The model treats the impact per kWh as a dated random variable. Four vintages
are supported by published ranges, the total variance is decomposed into a
within vintage and a between vintage component by the law of total variance,
and a pack case study converts the result into a carbon payback distance.

All parameters are documented in data/reference/p02_parameters.csv.
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "model"
FIG = ROOT / "figures"
OUT.mkdir(parents=True, exist_ok=True)
FIG.mkdir(parents=True, exist_ok=True)

RNG = np.random.default_rng(20261207)

# Impact per kWh of cell capacity, cradle to gate, kg CO2 equivalent.
# Each entry is (low, high, source key). Ranges are those published.
VINTAGES = {
    2017: (150.0, 200.0, "IVL 2017"),
    2019: (61.0, 106.0, "IVL 2019"),
    2020: (41.0, 89.0, "Xu et al. 2022"),
    2050: (10.0, 45.0, "Xu et al. 2022 projection"),
}

# The 2050 entry is a scenario, not a measurement. The primary decomposition
# uses the three measured editions; the reference case adds the scenario.
MEASURED_YEARS = (2017, 2019, 2020)
SCENARIO_YEARS = (2050,)

PACK_KWH = 75.0
FLEET = 1_000_000
LIFETIME_KM = 200_000.0
KWH_PER_KM = 0.18
CHARGE_EFF = 0.90
ICE_G_PER_KM = 120.0
ICE_UPSTREAM = 1.20
GRID_SCENARIOS = {
    "clean grid, 50 g per kWh": 50.0,
    "EU average, 210 g per kWh": 210.0,
    "coal heavy, 400 g per kWh": 400.0,
    "coal, 700 g per kWh": 700.0,
}
RECYCLING_CREDIT = {"none": 0.0, "low": 0.05, "central": 0.10, "high": 0.15}


def vintage_stats() -> pd.DataFrame:
    rows = []
    for year, (lo, hi, src) in VINTAGES.items():
        rows.append({
            "vintage": year,
            "low": lo,
            "high": hi,
            "mean": (lo + hi) / 2,
            "sd": (hi - lo) / np.sqrt(12),
            "source": src,
        })
    return pd.DataFrame(rows)


def monte_carlo(years=None, n: int = 200_000, seed: int = 20261207) -> dict:
    years = np.array(list(VINTAGES.keys()) if years is None else years)
    rng = np.random.default_rng(seed)
    lo = np.array([VINTAGES[y][0] for y in years])
    hi = np.array([VINTAGES[y][1] for y in years])
    idx = rng.integers(0, len(years), n)
    draws = rng.uniform(lo[idx], hi[idx])
    means = (lo + hi) / 2
    within = ((hi - lo) ** 2) / 12.0
    overall_mean = float(means.mean())
    within_mean = float(within.mean())
    between = float(((means - overall_mean) ** 2).mean())
    total = within_mean + between
    return {
        "draws": n,
        "years": [int(y) for y in years],
        "mean": overall_mean,
        "sd_total": float(np.sqrt(total)),
        "sd_within": float(np.sqrt(within_mean)),
        "sd_between": float(np.sqrt(between)),
        "var_within": within_mean,
        "var_between": between,
        "share_within": within_mean / total,
        "share_between": between / total,
        "p05": float(np.percentile(draws, 5)),
        "p50": float(np.percentile(draws, 50)),
        "p95": float(np.percentile(draws, 95)),
        "pack_mean_t": overall_mean * PACK_KWH / 1000.0,
        "pack_p05_t": float(np.percentile(draws, 5)) * PACK_KWH / 1000.0,
        "pack_p95_t": float(np.percentile(draws, 95)) * PACK_KWH / 1000.0,
        "fleet_mt_mean": overall_mean * PACK_KWH * FLEET / 1e9,
        "fleet_mt_p05": float(np.percentile(draws, 5)) * PACK_KWH * FLEET / 1e9,
        "fleet_mt_p95": float(np.percentile(draws, 95)) * PACK_KWH * FLEET / 1e9,
    }


def revision() -> dict:
    m17 = np.mean(VINTAGES[2017][:2])
    m19 = np.mean(VINTAGES[2019][:2])
    m20 = np.mean(VINTAGES[2020][:2])
    m50 = np.mean(VINTAGES[2050][:2])
    return {
        "ratio_2017_2019_centre": m17 / m19,
        "ratio_2017_2019_conservative": VINTAGES[2017][0] / VINTAGES[2019][1],
        "ratio_2019_2020_centre": m19 / m20,
        "ratio_2020_2050_centre": m20 / m50,
        "absolute_fall_2017_2019": m17 - m19,
    }


def payback(grid_g_per_kwh: float, battery_kg_per_kwh: float) -> dict:
    battery_t = battery_kg_per_kwh * PACK_KWH / 1000.0
    bev_g_per_km = KWH_PER_KM * grid_g_per_kwh / CHARGE_EFF
    ice_g_per_km = ICE_G_PER_KM * ICE_UPSTREAM
    gap = ice_g_per_km - bev_g_per_km
    if gap <= 0:
        return {
            "grid": grid_g_per_kwh,
            "battery_t": battery_t,
            "bev_g_per_km": bev_g_per_km,
            "ice_g_per_km": ice_g_per_km,
            "gap": gap,
            "payback_km": None,
            "payback_years": None,
            "lifetime_saving_t": None,
        }
    km = battery_t * 1e6 / gap
    lifetime_saving = (gap * LIFETIME_KM - battery_t * 1e6) / 1e6
    return {
        "grid": grid_g_per_kwh,
        "battery_t": battery_t,
        "bev_g_per_km": bev_g_per_km,
        "ice_g_per_km": ice_g_per_km,
        "gap": gap,
        "payback_km": km,
        "payback_years": km / 15_000.0,
        "lifetime_saving_t": lifetime_saving,
    }


def main() -> None:
    stats = vintage_stats()
    stats.to_csv(OUT / "p02_vintages.csv", index=False)
    mc = monte_carlo(SCENARIO_YEARS + MEASURED_YEARS)
    mc_measured = monte_carlo(MEASURED_YEARS)
    rev = revision()
    pay = pd.DataFrame([
        payback(g, (lo + hi) / 2)
        for name, g in GRID_SCENARIOS.items()
        for lo, hi in [VINTAGES[2019][:2]]
    ])
    pay.insert(0, "scenario", list(GRID_SCENARIOS.keys()))
    pay.to_csv(OUT / "p02_payback.csv", index=False)

    recycling = []
    base = (VINTAGES[2019][0] + VINTAGES[2019][1]) / 2
    for name, credit in RECYCLING_CREDIT.items():
        recycling.append({"case": name, "credit": credit, "impact": base * (1 - credit)})
    pd.DataFrame(recycling).to_csv(OUT / "p02_recycling.csv", index=False)

    summary = {
        "vintages": stats.to_dict(orient="records"),
        "monte_carlo": mc,
        "monte_carlo_measured": mc_measured,
        "monte_carlo_reference": mc,
        "revision": rev,
        "payback": pay.to_dict(orient="records"),
        "recycling": recycling,
        "parameters": {
            "pack_kwh": PACK_KWH,
            "fleet": FLEET,
            "lifetime_km": LIFETIME_KM,
            "kwh_per_km": KWH_PER_KM,
            "charge_efficiency": CHARGE_EFF,
            "ice_g_per_km": ICE_G_PER_KM,
            "ice_upstream_factor": ICE_UPSTREAM,
            "projection_year": 2050,
            "measured_years": list(MEASURED_YEARS),
            "scenario_years": list(SCENARIO_YEARS),
        },
    }
    (OUT / "p02_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")

    print(stats.to_string(index=False))
    print("\nMonte Carlo, measured only")
    for k, v in mc_measured.items():
        print(f"  {k}: {v:.6g}" if isinstance(v, float) else f"  {k}: {v}")
    print("\nMonte Carlo, reference with 2050")
    for k, v in mc.items():
        print(f"  {k}: {v:.6g}" if isinstance(v, float) else f"  {k}: {v}")
    print("\nRevision")
    for k, v in rev.items():
        print(f"  {k}: {v:.6g}")
    print("\nPayback")
    print(pay.to_string(index=False))
    print("\nRecycling")
    print(pd.DataFrame(recycling).to_string(index=False))


if __name__ == "__main__":
    main()
