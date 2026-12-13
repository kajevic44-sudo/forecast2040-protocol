"""P05 version 2.7: alternative expected return models and the euro effect.

Four additions to the published event study, all specified after version 2.6
and therefore labelled post hoc in the paper.

1. Two factor and three factor expected return models. The published
   specification uses a single sector factor. The two factor model adds the
   broad market, the three factor model adds an equal weighted portfolio of
   the peer firms.
2. A synthetic control built from the twenty peer firms with non negative
   weights that sum to one, estimated once on the pre programme window and
   then held fixed for every event.
3. The effect in euros. The percentage abnormal return is applied to the
   market value of the two share classes at the close before each event,
   using 295,089,818 ordinary shares and 206,205,445 preferred shares from
   the Volkswagen Group annual report 2025.
4. Two automated checks. Patell and BMP are re implemented from the formulas
   and compared with the published values, and the sector exchange traded
   fund is checked against the equal weighted peer portfolio.

Input   data/model/p05_returns.csv
        data/raw/p05_peers_broad.csv
        data/raw/p05_benchmarks.csv
        data/raw/yahoo_vow3.csv
        data/raw/yahoo_vow_de.csv
Output  data/model/p05_v27/model_comparison.csv
        data/model/p05_v27/euro_effect.csv
        data/model/p05_v27/peer_weights.csv
        data/model/p05_v27/checks.json
        data/model/p05_v27/summary.json
        figures/fig26_p05_model_forest.png

Usage
    python3 tools/p05_models_v27.py
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import optimize, stats

ROOT = Path(__file__).resolve().parent.parent
RETURNS = ROOT / "data" / "model" / "p05_returns.csv"
PEERS = ROOT / "data" / "raw" / "p05_peers_broad.csv"
BENCH = ROOT / "data" / "raw" / "p05_benchmarks.csv"
PREF = ROOT / "data" / "raw" / "yahoo_vow3.csv"
ORD = ROOT / "data" / "raw" / "yahoo_vow_de.csv"
OUT = ROOT / "data" / "model" / "p05_v27"
FIG = ROOT / "figures"

EVENTS = {
    "Italdesign": "2025-12-10",
    "Everllence": "2026-06-24",
    "IAV": "2026-08-11",
}
EST_ANCHOR = "2025-12-10"
EST_LEN = 250
GAP = 20
WINDOW = (-1, 1)

# Volkswagen Group annual report 2025, note on equity, subscribed capital as
# at 31 December 2025. Retrieved 13 December 2026.
SHARES_ORDINARY = 295_089_818
SHARES_PREFERRED = 206_205_445

PUBLISHED = {
    "mean_car": -0.015956273487539877,
    "patell_z": -1.4521400419477368,
    "bmp_t": -0.8433181845442651,
}


def load_returns() -> pd.DataFrame:
    frame = pd.read_csv(RETURNS, parse_dates=["date"]).set_index("date").sort_index()
    return frame


def peer_portfolio() -> pd.Series:
    wide = pd.read_csv(PEERS, parse_dates=["Date"]).set_index("Date").sort_index()
    returns = wide.pct_change()
    weights = returns.notna().astype(float)
    weights = weights.div(weights.sum(axis=1), axis=0)
    return (returns.fillna(0.0) * weights).sum(axis=1).rename("peer_ew")


def autos_returns() -> pd.Series:
    bench = pd.read_csv(BENCH, parse_dates=["date"]).set_index("date").sort_index()
    return bench["autos"].pct_change().rename("autos")


def fit(design: np.ndarray, y: np.ndarray) -> tuple[np.ndarray, float, np.ndarray]:
    beta, *_ = np.linalg.lstsq(design, y, rcond=None)
    residual = y - design @ beta
    dof = max(len(y) - design.shape[1], 1)
    sigma = float(np.sqrt(residual @ residual / dof))
    xtx_inv = np.linalg.pinv(design.T @ design)
    return beta, sigma, xtx_inv


def car_scar(design_all: np.ndarray, y: np.ndarray, beta: np.ndarray, sigma: float,
             xtx_inv: np.ndarray, t0: int, t1: int) -> tuple[float, float]:
    index = np.arange(t0, t1 + 1)
    design = design_all[index]
    abnormal = y[index] - design @ beta
    forecast = sigma * np.sqrt(
        1.0 + np.einsum("ij,jk,ik->i", design, xtx_inv, design)
    )
    return float(abnormal.sum()), float((abnormal / forecast).sum() / np.sqrt(len(index)))


def locate(dates: pd.DatetimeIndex, value: str) -> int:
    return int(np.searchsorted(dates.values, np.datetime64(value)))


def event_window(dates: pd.DatetimeIndex, anchor: str) -> tuple[int, int]:
    first = locate(dates, anchor)
    end = first - GAP
    return end - EST_LEN + 1, end


def synthetic_weights(y: np.ndarray, controls: np.ndarray) -> np.ndarray:
    n = controls.shape[1]

    def loss(w: np.ndarray) -> float:
        residual = y - controls @ w
        return float(residual @ residual)

    constraints = ({"type": "eq", "fun": lambda w: float(w.sum() - 1.0)},)
    bounds = [(0.0, 1.0)] * n
    start = np.full(n, 1.0 / n)
    result = optimize.minimize(loss, start, method="SLSQP", bounds=bounds,
                               constraints=constraints,
                               options={"maxiter": 1000, "ftol": 1e-12})
    weights = np.clip(result.x, 0.0, None)
    return weights / weights.sum()


def build_panel() -> pd.DataFrame:
    frame = load_returns()
    frame["peer_ew"] = peer_portfolio().reindex(frame.index).ffill()
    frame["autos"] = autos_returns().reindex(frame.index).ffill()
    frame = frame.dropna(subset=["vw", "sector"])
    return frame


def model_set(panel: pd.DataFrame) -> dict[str, np.ndarray]:
    return {
        "one_factor_sector": panel[["sector"]].to_numpy(),
        "two_factor_sector_market": panel[["sector", "market"]].to_numpy(),
        "three_factor_sector_market_peers": panel[["sector", "market", "peer_ew"]].to_numpy(),
    }


def run_models(panel: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    dates = panel.index
    start, end = event_window(dates, EST_ANCHOR)
    y = panel["vw"].to_numpy()
    rows = []
    details = {}
    for name, factors in model_set(panel).items():
        design = np.column_stack([np.ones(len(panel)), factors])
        beta, sigma, xtx_inv = fit(design[start : end + 1], y[start : end + 1])
        cars, scars = [], []
        for event, value in EVENTS.items():
            t = locate(dates, value)
            car, scar = car_scar(design, y, beta, sigma, xtx_inv, t + WINDOW[0], t + WINDOW[1])
            cars.append(car)
            scars.append(scar)
        cars_arr = np.array(cars)
        scars_arr = np.array(scars)
        patell = float(scars_arr.sum() / np.sqrt(len(scars_arr)))
        bmp = float(cars_arr.mean() / (cars_arr.std(ddof=1) / np.sqrt(len(cars_arr))))
        r2 = 1.0 - (np.var(y[start : end + 1] - design[start : end + 1] @ beta)
                    / np.var(y[start : end + 1]))
        rows.append({
            "model": name,
            "n_factors": factors.shape[1],
            "r2_estimation": float(r2),
            "sigma_daily": sigma,
            "mean_car": float(cars_arr.mean()),
            "median_car": float(np.median(cars_arr)),
            "patell_z": patell,
            "bmp_t": bmp,
            "car_italdesign": cars[0],
            "car_everllence": cars[1],
            "car_iav": cars[2],
        })
        details[name] = {"beta": beta.tolist(), "sigma": sigma,
                         "cars": cars, "scars": scars}

    weights = synthetic(panel, start, end)
    cars, scars, rmse, r2_pre = weights["cars"], weights["scars"], weights["rmse"], weights["r2"]
    rows.append({
        "model": "synthetic_control_peers",
        "n_factors": int((weights["weights"] > 1e-6).sum()),
        "r2_estimation": float(r2_pre),
        "sigma_daily": float(weights["sigma"]),
        "mean_car": float(np.mean(cars)),
        "median_car": float(np.median(cars)),
        "patell_z": float(np.sum(scars) / np.sqrt(len(scars))),
        "bmp_t": float(np.mean(cars) / (np.std(cars, ddof=1) / np.sqrt(len(cars)))),
        "car_italdesign": cars[0],
        "car_everllence": cars[1],
        "car_iav": cars[2],
    })
    details["synthetic_control_peers"] = {
        "cars": cars, "scars": scars, "sigma": float(weights["sigma"]),
        "rmse": rmse, "weights": weights["weights"], "names": weights["names"],
        "r2": float(r2_pre),
    }
    return pd.DataFrame(rows), details


def synthetic(panel: pd.DataFrame, start: int, end: int) -> dict:
    wide = pd.read_csv(PEERS, parse_dates=["Date"]).set_index("Date").sort_index()
    returns = wide.pct_change()
    returns = returns.reindex(panel.index)
    usable = [c for c in returns.columns
              if returns.loc[panel.index[start]:panel.index[end], c].notna().mean() > 0.95]
    controls = returns[usable].fillna(0.0).to_numpy()
    y = panel["vw"].to_numpy()
    w = synthetic_weights(y[start : end + 1], controls[start : end + 1])
    fit_values = controls @ w
    residual = y - fit_values
    sigma = float(np.sqrt(residual[start : end + 1] @ residual[start : end + 1]
                          / (end - start)))
    cars, scars = [], []
    for value in EVENTS.values():
        t = locate(panel.index, value)
        index = np.arange(t + WINDOW[0], t + WINDOW[1] + 1)
        abnormal = residual[index]
        cars.append(float(abnormal.sum()))
        scars.append(float((abnormal / sigma).sum() / np.sqrt(len(index))))
    r2 = 1.0 - np.var(residual[start : end + 1]) / np.var(y[start : end + 1])
    return {"cars": cars, "scars": scars, "sigma": sigma,
            "rmse": float(np.sqrt(np.mean(residual[start : end + 1] ** 2))),
            "r2": float(r2), "weights": w, "names": usable}


def price_series() -> tuple[pd.Series, pd.Series]:
    pref = pd.read_csv(PREF)
    pref["date"] = pd.to_datetime(pref["timestamp"]).dt.tz_localize(None).dt.normalize()
    pref = pref.groupby("date")["close"].last().rename("pref")
    ordinary = pd.read_csv(ORD, parse_dates=["date"]).set_index("date")["close"].rename("ord")
    return pref, ordinary


def euro_effect(panel: pd.DataFrame, cars: np.ndarray, model: str) -> pd.DataFrame:
    pref, ordinary = price_series()
    rows = []
    for (event, value), car in zip(EVENTS.items(), cars):
        t = locate(panel.index, value)
        day = panel.index[t - 1]
        before = pref.loc[:day].iloc[-1]
        before_ord = ordinary.loc[:day].iloc[-1]
        value_pref = before * SHARES_PREFERRED
        value_ord = before_ord * SHARES_ORDINARY
        total = value_pref + value_ord
        rows.append({
            "model": model,
            "event": event,
            "event_date": value,
            "pricing_date": day.date().isoformat(),
            "pref_price_eur": float(before),
            "ord_price_eur": float(before_ord),
            "market_value_pref_eur": float(value_pref),
            "market_value_ord_eur": float(value_ord),
            "market_value_total_eur": float(total),
            "car": float(car),
            "car_pct": float(np.expm1(car)),
            "euro_effect_eur": float(np.expm1(car) * total),
        })
    return pd.DataFrame(rows)


def checks(panel: pd.DataFrame, details: dict) -> dict:
    dates = panel.index
    start, end = event_window(dates, EST_ANCHOR)
    y = panel["vw"].to_numpy()
    x = panel[["sector"]].to_numpy()
    design = np.column_stack([np.ones(len(panel)), x])
    beta, sigma, xtx_inv = fit(design[start : end + 1], y[start : end + 1])
    cars, scars = [], []
    for value in EVENTS.values():
        t = locate(dates, value)
        car, scar = car_scar(design, y, beta, sigma, xtx_inv, t - 1, t + 1)
        cars.append(car)
        scars.append(scar)
    cars_arr, scars_arr = np.array(cars), np.array(scars)
    patell = float(scars_arr.sum() / np.sqrt(3))
    bmp = float(cars_arr.mean() / (cars_arr.std(ddof=1) / np.sqrt(3)))
    peers = panel["peer_ew"].to_numpy()
    autos = panel["autos"].to_numpy()
    return {
        "patell_recomputed": patell,
        "patell_published": PUBLISHED["patell_z"],
        "patell_abs_diff": abs(patell - PUBLISHED["patell_z"]),
        "bmp_recomputed": bmp,
        "bmp_published": PUBLISHED["bmp_t"],
        "bmp_abs_diff": abs(bmp - PUBLISHED["bmp_t"]),
        "mean_car_recomputed": float(cars_arr.mean()),
        "mean_car_published": PUBLISHED["mean_car"],
        "mean_car_abs_diff": abs(float(cars_arr.mean()) - PUBLISHED["mean_car"]),
        "corr_autos_peer_ew": float(np.corrcoef(autos[start : end + 1], peers[start : end + 1])[0, 1]),
        "corr_autos_vw": float(np.corrcoef(autos[start : end + 1], y[start : end + 1])[0, 1]),
        "corr_peer_ew_vw": float(np.corrcoef(peers[start : end + 1], y[start : end + 1])[0, 1]),
        "synthetic_pre_r2": details["synthetic_control_peers"]["r2"],
        "synthetic_pre_rmse": details["synthetic_control_peers"]["rmse"],
    }


def figure(models: pd.DataFrame) -> None:
    order = models.iloc[::-1]
    fig, ax = plt.subplots(figsize=(7.2, 3.6))
    ypos = np.arange(len(order))
    mean = 100 * order["mean_car"].to_numpy()
    low = 100 * order["car_italdesign"].to_numpy()
    high = 100 * order["car_iav"].to_numpy()
    ax.hlines(ypos, low, high, color="#c9d3da", lw=2.2, zorder=1)
    ax.scatter(mean, ypos, color="#1f3b57", s=44, zorder=3, label="mean CAR, three events")
    ax.scatter(low, ypos, color="#b08d3f", s=24, zorder=2, label="Italdesign")
    ax.scatter(high, ypos, color="#c8553d", s=24, zorder=2, label="IAV")
    ax.axvline(0, color="#666666", lw=0.8)
    ax.set_yticks(ypos)
    ax.set_yticklabels([s.replace("_", " ") for s in order["model"]])
    ax.set_xlabel("cumulative abnormal return over (-1, +1), percent")
    ax.set_title("The sign does not depend on the expected return model", loc="left",
                 fontsize=10.5)
    ax.legend(frameon=False, fontsize=7.5, loc="lower right")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIG / "fig26_p05_model_forest.png", dpi=220)
    plt.close(fig)


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    panel = build_panel()
    models, details = run_models(panel)
    models.to_csv(OUT / "model_comparison.csv", index=False)

    base = details["one_factor_sector"]["cars"]
    euro = pd.concat([
        euro_effect(panel, base, "one_factor_sector"),
        euro_effect(panel, details["three_factor_sector_market_peers"]["cars"],
                    "three_factor_sector_market_peers"),
        euro_effect(panel, details["synthetic_control_peers"]["cars"],
                    "synthetic_control_peers"),
    ], ignore_index=True)
    euro.to_csv(OUT / "euro_effect.csv", index=False)

    names = details["synthetic_control_peers"]["names"]
    weights = details["synthetic_control_peers"]["weights"]
    pd.DataFrame({"ticker": names, "weight": weights}).sort_values(
        "weight", ascending=False).to_csv(OUT / "peer_weights.csv", index=False)

    check = checks(panel, details)
    json.dump(check, open(OUT / "checks.json", "w"), indent=1)

    base_euro = euro[euro["model"] == "one_factor_sector"]
    mean_euro = float(base_euro["euro_effect_eur"].mean())
    summary = {
        "events": EVENTS,
        "window": list(WINDOW),
        "shares": {"ordinary": SHARES_ORDINARY, "preferred": SHARES_PREFERRED},
        "published": PUBLISHED,
        "checks": check,
        "models": models.to_dict(orient="records"),
        "euro": {
            "mean_effect_eur": mean_euro,
            "by_event": base_euro.to_dict(orient="records"),
            "sd_eur": float(base_euro["euro_effect_eur"].std(ddof=1)),
            "t_stat": float(mean_euro / (base_euro["euro_effect_eur"].std(ddof=1) / np.sqrt(3))),
        },
    }
    json.dump(summary, open(OUT / "summary.json", "w"), indent=1)
    figure(models)
    print(models[["model", "mean_car", "patell_z", "bmp_t", "r2_estimation"]].to_string(index=False))
    print("euro mean", round(mean_euro / 1e9, 3), "bn")
    print(json.dumps({k: v for k, v in check.items() if k.endswith("diff")}, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
