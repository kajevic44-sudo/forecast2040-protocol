"""P02 version 3.0: inference checks for the year coefficient.

Three checks are added to the main model because the sixteen records are not
independent: several share a publication year, and several share authors or a
model. The checks are a cluster robust covariance by publication year, a
permutation test that shuffles the year across records, and a leave one out
influence analysis.

Input   data/model/p02_vintages_v3.csv
Output  data/model/p02_v3/inference.csv
        data/model/p02_v3/leave_one_out.csv
        data/model/p02_v3/permutation.json

Usage
    .venv/bin/python tools/p02_checks_v3.py
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "model" / "p02_vintages_v3.csv"
OUT = ROOT / "data" / "model" / "p02_v3"
SEED = 20261214


def design(frame: pd.DataFrame) -> pd.DataFrame:
    return pd.DataFrame({
        "const": np.ones(len(frame)),
        "year": frame["year"].astype(float),
        "pack": frame["pack"].astype(float),
    })


def main() -> int:
    frame = pd.read_csv(DATA)
    frame["log_mid"] = np.log(frame["value_mid"])
    frame["pack"] = (frame["level"] == "pack").astype(int)
    x = design(frame)

    ols = sm.OLS(frame["log_mid"], x).fit(cov_type="HC1")
    cluster = sm.OLS(frame["log_mid"], x).fit(
        cov_type="cluster", cov_kwds={"groups": frame["year"]})
    beta = float(cluster.params["year"])
    se = float(cluster.bse["year"])
    df = int(frame["year"].nunique()) - 1
    p_t = float(2 * (1 - stats.t.cdf(abs(beta / se), df)))
    ci_t = [float(beta - stats.t.ppf(0.975, df) * se), float(beta + stats.t.ppf(0.975, df) * se)]

    rng = np.random.default_rng(SEED)
    observed = float(ols.params["year"])
    draws = []
    years = frame["year"].to_numpy()
    for _ in range(20000):
        shuffled = rng.permutation(years)
        xp = pd.DataFrame({"const": 1.0, "year": shuffled.astype(float), "pack": frame["pack"].to_numpy()})
        draws.append(float(sm.OLS(frame["log_mid"], xp).fit().params["year"]))
    draws = np.array(draws)
    p_perm = float((np.abs(draws) >= abs(observed)).mean())

    loo = []
    for i in range(len(frame)):
        subset = frame.drop(index=i)
        fit = sm.OLS(subset["log_mid"], design(subset)).fit(cov_type="HC1")
        loo.append({
            "dropped": frame.loc[i, "study"],
            "year": int(frame.loc[i, "year"]),
            "coef": float(fit.params["year"]),
            "pct_per_year": float(100 * (np.exp(fit.params["year"]) - 1)),
            "p_value": float(fit.pvalues["year"]),
        })
    loo_frame = pd.DataFrame(loo)
    loo_frame.to_csv(OUT / "leave_one_out.csv", index=False)

    summary = {
        "beta": beta,
        "cluster_se": se,
        "cluster_df": df,
        "cluster_p_t": p_t,
        "cluster_ci_t": ci_t,
        "pct_per_year": float(100 * (np.exp(beta) - 1)),
        "permutation_p": p_perm,
        "permutation_draws": int(len(draws)),
        "loo_min": float(loo_frame["coef"].min()),
        "loo_max": float(loo_frame["coef"].max()),
        "loo_min_pct": float(loo_frame["pct_per_year"].min()),
        "loo_max_pct": float(loo_frame["pct_per_year"].max()),
        "loo_all_negative": bool((loo_frame["coef"] < 0).all()),
    }
    json.dump(summary, open(OUT / "permutation.json", "w"), indent=1)
    pd.DataFrame([summary]).to_csv(OUT / "inference.csv", index=False)
    print(json.dumps({k: (round(v, 4) if isinstance(v, float) else v) for k, v in summary.items()}, indent=1))
    print(loo_frame.sort_values("coef").head(3).to_string(index=False))
    print(loo_frame.sort_values("coef").tail(3).to_string(index=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
