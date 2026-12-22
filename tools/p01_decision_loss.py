"""Asymmetric decision loss for the P01 country panel.

A planner who forecasts demand too low pays for shortfall: expedited supply,
lost sales, penalties. A planner who forecasts too high pays for idle capacity.
The two are not equal. This script re-scores the archived out-of-sample errors
of the seventeen country panel under a range of cost ratios and reports whether
the ranking of models changes relative to the naive benchmark.

Input  data/model/p01_panel_results.csv
Output data/model/p01_decision_loss.csv
"""
import pandas as pd

SRC = "data/model/p01_panel_results.csv"
OUT = "data/model/p01_decision_loss.csv"

df = pd.read_csv(SRC)
df = df[(df["divergent"] == 0) & df["actual"].notna() & df["forecast"].notna()].copy()
df["e"] = (df["forecast"] - df["actual"]) / df["actual"]  # positive means over-forecast

rows = []
for k in (1.0, 2.0, 3.0):
    # k is the cost of a one per cent shortfall relative to a one per cent surplus
    df["loss"] = k * (-df["e"]).clip(lower=0) + df["e"].clip(lower=0)
    agg = df.groupby("model")["loss"].mean()
    base = agg.get("naive")
    for model, value in agg.items():
        rows.append({"cost_ratio": k, "model": model, "mean_loss": value,
                     "relative_to_naive": value / base if base else None})

out = pd.DataFrame(rows)
out.to_csv(OUT, index=False)

for k in (1.0, 2.0, 3.0):
    sub = out[out["cost_ratio"] == k].sort_values("mean_loss")
    print(f"\ncost ratio {k:.0f}:1, mean asymmetric loss, relative to naive")
    for _, r in sub.iterrows():
        print(f"  {r['model']:<22} {r['mean_loss']:.5f}  {r['relative_to_naive']:.3f}")

df["loss"] = 2.0 * (-df["e"]).clip(lower=0) + df["e"].clip(lower=0)
piv = df.pivot_table(index="model", columns="horizon", values="loss", aggfunc="mean")
piv = piv.div(piv.loc["naive"], axis=1)
print("\nrelative loss by horizon at 2:1")
print(piv.round(3).to_string())

share = df.assign(short=(-df["e"]).clip(lower=0) > 0).groupby("model")["short"].mean()
print("\nshare of cells that under-forecast")
print(share.round(3).sort_values(ascending=False).to_string())
