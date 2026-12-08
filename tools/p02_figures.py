#!/usr/bin/env python3
"""Figures and the vintage comparison table for P02."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "model"
FIG = ROOT / "figures"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.alpha": 0.25,
    "figure.dpi": 200,
})

V = pd.read_csv(OUT / "p02_vintages.csv")
S = json.loads((OUT / "p02_summary.json").read_text())

# Figure 1: published ranges by vintage
fig, ax = plt.subplots(figsize=(6.4, 3.4))
for i, (_, r) in enumerate(V.iterrows()):
    ax.plot([r["low"], r["high"]], [i] * 2, lw=7, solid_capstyle="butt",
            color="#1f4e79" if r["vintage"] < 2025 else "#8faadc")
    ax.plot([r["mean"]], [i], "o", color="white", mec="#1f4e79", ms=5)
ax.set_yticks(range(len(V)))
ax.set_yticklabels([str(int(y)) for y in V["vintage"]])
ax.set_xlabel("kg CO2 equivalent per kWh of cell capacity, cradle to gate")
ax.set_ylabel("Year of the estimate")
ax.set_title("Published impact ranges move more between editions than inside one")
ax.set_xlim(0, 215)
fig.tight_layout()
fig.savefig(FIG / "p02_vintages.png", bbox_inches="tight")
plt.close(fig)

# Figure 2: variance decomposition
mc = S["monte_carlo_measured"]
fig, ax = plt.subplots(figsize=(6.4, 2.6))
ax.barh(["Total variance"], [mc["var_within"]], color="#8faadc", label="Within edition")
ax.barh(["Total variance"], [mc["var_between"]], left=[mc["var_within"]], color="#1f4e79", label="Between editions")
ax.set_xlabel("Variance of impact per kWh, squared kg per kWh")
ax.set_title("Between-edition variance is " + f"{mc['share_between']*100:.1f}" + " percent in the three measured editions")
ax.legend(loc="lower right", frameon=False)
fig.tight_layout()
fig.savefig(FIG / "p02_variance.png", bbox_inches="tight")
plt.close(fig)

# Figure 3: payback distance by vintage and grid intensity
grid = np.linspace(0, 700, 141)
fig, ax = plt.subplots(figsize=(6.4, 3.4))
colors = {2017: "#9e2a2b", 2019: "#1f4e79", 2020: "#2e7d32"}
for _, r in V.iterrows():
    if r["vintage"] == 2050:
        continue
    battery_t = r["mean"] * 75 / 1000
    bev = 0.18 * grid / 0.90
    gap = 120 * 1.20 - bev
    km = np.where(gap > 0, battery_t * 1e6 / np.maximum(gap, 1e-9), np.nan)
    ax.plot(grid, km, color=colors[int(r["vintage"])], lw=2,
            label=str(int(r["vintage"])) + " estimate")
ax.axhline(200000, color="black", lw=1, ls=":")
ax.text(5, 215000, "200,000 km lifetime", fontsize=8)
ax.set_yscale("log")
ax.set_xlabel("Grid carbon intensity during use, g CO2 per kWh")
ax.set_ylabel("Carbon payback distance, km")
ax.set_yticks([20000, 50000, 100000, 200000, 500000, 1000000])
ax.set_yticklabels(["20,000", "50,000", "100,000", "200,000", "500,000", "1,000,000"])
ax.set_title("A 2017 estimate doubles the apparent payback distance")
ax.legend(frameon=False)
fig.tight_layout()
fig.savefig(FIG / "p02_payback.png", bbox_inches="tight")
plt.close(fig)

rows = []
for _, r in V.iterrows():
    battery_t = r["mean"] * 75 / 1000
    bev = 0.18 * 210 / 0.90
    gap = 120 * 1.20 - bev
    rows.append({
        "vintage": int(r["vintage"]),
        "kg_per_kwh": r["mean"],
        "pack_t": battery_t,
        "payback_km": battery_t * 1e6 / gap,
        "payback_years": battery_t * 1e6 / gap / 15000,
    })
pd.DataFrame(rows).to_csv(OUT / "p02_payback_by_vintage.csv", index=False)
print(pd.DataFrame(rows).to_string(index=False))
print("figures written")
