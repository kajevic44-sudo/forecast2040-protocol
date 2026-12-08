# P02 version 2.2, 8 December 2026

This version responds to an external review of version 2.1. Four corrections
change the argument, and the rest are wording and presentation.

## 1. The Xu et al. projection is for 2050, not 2030

Version 2.1 treated the Xu et al. (2022) value as a 2030 projection. The paper
reports 41 to 89 kilograms of carbon dioxide equivalent per kilowatt hour for
2020 and 10 to 45 for 2050. The 2030 label was wrong. The projection is now
labelled 2050 and treated as a scenario, not as a measurement.

Source: Xu, C. et al. 2022. "Future material demand for automotive lithium-based
batteries." Resources, Conservation and Recycling 187: 106606.
https://www.sciencedirect.com/science/article/pii/S0921344922004402
Accessed 8 December 2026.

## 2. The primary case now uses three measured editions

The primary estimate rests on the 2017 and 2019 IVL editions and the 2020
measurement of Xu et al. The 2050 scenario enters only the reference case, with
weight one quarter. This separates what was measured from what was projected.

Primary results: midpoint 107.83, within-edition standard deviation 13.77,
between-edition standard deviation 48.09, between share 92.42 percent, two-IVL
share 91.74 percent.

Reference case: midpoint 87.75, within 12.95, between 54.26, between share
94.61 percent.

## 3. The boundary difference between the two IVL editions is stated

The 2017 IVL edition includes about 15 kilograms of carbon dioxide equivalent
per kilowatt hour of recycling-related emissions that the 2019 edition excludes.
The vintage effect is therefore a compound of technology, method and boundary.
The paper says so and reports the conservative endpoint pairing, which reduces
the 2017 to 2019 ratio from 2.10 to 1.42.

## 4. The regulatory conversion uses the Article 7 functional unit

Article 7 of Regulation (EU) 2023/1542 expresses the carbon footprint per
kilowatt hour of total energy delivered over the lifetime of the battery, not
per kilowatt hour of capacity. Section 6.7 now gives the indicative conversion:
1,500 cycles at 90 percent depth of discharge deliver 1,350 kilowatt hours per
kilowatt hour of capacity, so 107.83 per unit of capacity is about 0.080 per
kilowatt hour delivered, and 87.75 is about 0.065.

## 5. The payback metric is renamed

The metric is now called battery-production carbon payback. It excludes the
glider, the powertrain and the pack overhead, and the paper says so.

## Unchanged results

The 2017 to 2020 comparison, the two-IVL share, the grid sensitivity and the
recycling credit are unchanged. The payback values are unchanged: 128,676
kilometres for 2017, 61,397 for 2019 and 47,794 for 2020.

## Reproduction

Run `python3 tools/p02_vintage_model.py` and `python3 tools/p02_figures.py`
from the package root. The model writes the JSON and CSV outputs to `data/`.
The figures are written to `figures/`. The SHA256 manifest covers every file
except itself.
