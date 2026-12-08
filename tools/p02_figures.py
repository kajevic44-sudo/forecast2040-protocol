#!/usr/bin/env python3
"""Figures for P02, pairwise version."""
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
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9,
                     "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.alpha": 0.25, "figure.dpi": 200})

V = pd.read_csv(OUT / "p02_vintages.csv")
S = json.loads((OUT / "p02_summary.json").read_text())

# Figure 1: published ranges by year
fig, ax = plt.subplots(figsize=(6.4, 3.2))
colors = {2017: "#1f4e79", 2019: "#2e7d32", 2020: "#b26a00", 2050: "#8faadc"}
for i, (_, r) in enumerate(V.iterrows()):
    ax.plot([r["low"], r["high"]], [i] * 2, lw=7, solid_capstyle="butt", color=colors[int(r["vintage"])])
    ax.plot([r["mean"]], [i], "o", color="white", mec="#333333", ms=5)
ax.set_yticks(range(len(V)))
ax.set_yticklabels([str(int(y)) + (" scenario" if y == 2050 else "") for y in V["vintage"]])
ax.set_xlabel("kg CO2 equivalent per kWh, stated functional unit")
ax.set_ylabel("Year of the estimate")
ax.set_title("Published ranges move between editions and between source families")
ax.set_xlim(0, 215)
fig.tight_layout()
fig.savefig(FIG / "p02_vintages.png", bbox_inches="tight")
plt.close(fig)

# Figure 2: pairwise decomposition
labels = ["IVL 2017 and 2019", "IVL 2017 minus 15,\nand 2019", "Xu 2020 and 2050\nscenario"]
keys = ["IVL_published_ranges_unadjusted", "IVL_2017_minus_15_recycling_sensitivity", "Xu_2020_baseline_vs_2050_projection"]
within = [S["pairwise_results"][k]["within_variance"] for k in keys]
between = [S["pairwise_results"][k]["between_variance"] for k in keys]
shares = [S["pairwise_results"][k]["between_share"] for k in keys]
fig, ax = plt.subplots(figsize=(6.4, 3.0))
y = np.arange(len(keys))
ax.barh(y, within, color="#8faadc", label="Within the published range")
ax.barh(y, between, left=within, color="#1f4e79", label="Between editions or states")
for i, sh in enumerate(shares):
    ax.text(within[i] + between[i] + 30, i, f"{sh*100:.1f} percent between", va="center", fontsize=8)
ax.set_yticks(y)
ax.set_yticklabels(labels)
ax.set_xlabel("Variance of impact per kWh, squared kg per kWh")
ax.set_xlim(0, max(np.array(within) + np.array(between)) * 1.45)
ax.set_title("The between component dominates in both source families")
ax.legend(loc="lower right", frameon=False, fontsize=8)
fig.tight_layout()
fig.savefig(FIG / "p02_variance.png", bbox_inches="tight")
plt.close(fig)

# Figure 3: payback distance by source and grid intensity
grid = np.linspace(0, 700, 141)
series = [("IVL 2017", 175.0, "#9e2a2b"), ("IVL 2019", 83.5, "#1f4e79"), ("Xu 2020", 65.0, "#2e7d32")]
fig, ax = plt.subplots(figsize=(6.4, 3.2))
for label, impact, color in series:
    battery_t = impact * 75 / 1000
    bev = 0.18 * grid / 0.90
    gap = 120 * 1.20 - bev
    km = np.where(gap > 0, battery_t * 1e6 / np.maximum(gap, 1e-9), np.nan)
    ax.plot(grid, km, color=color, lw=2, label=label)
ax.axhline(200000, color="black", lw=1, ls=":")
ax.text(5, 215000, "200,000 km lifetime", fontsize=8)
ax.set_yscale("log")
ax.set_xlabel("Grid carbon intensity during use, g CO2 per kWh")
ax.set_ylabel("Battery-production payback, km")
ax.set_yticks([20000, 50000, 100000, 200000, 500000, 1000000])
ax.set_yticklabels(["20,000", "50,000", "100,000", "200,000", "500,000", "1,000,000"])
ax.set_title("The 2017 estimate doubles the apparent payback distance")
ax.legend(frameon=False)
fig.tight_layout()
fig.savefig(FIG / "p02_payback.png", bbox_inches="tight")
plt.close(fig)
print("figures written")
