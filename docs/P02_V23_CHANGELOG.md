# P02 version 2.3, 8 December 2026

Version 2.3 responds to an external review of version 2.2. The review made one
methodological objection that changed the design and several smaller
corrections that are recorded here.

## 1. The pooled four-source distribution is withdrawn

Version 2.2 pooled the three measured editions and reported a between share of
92.42 percent for the pooled case and 94.61 percent when the 2050 scenario was
added. The IVL reports express the result per kilowatt hour of battery
capacity, while Xu et al. (2022) model cell production across eight chemistries
and three regions. The functional units and the modelling status differ, so a
pooled distribution mixes a boundary change with a time change.

The paper now analyses two source families separately and reports three
pairwise comparisons:

- IVL 2017 and 2019, unadjusted: between share 91.74 percent
- IVL 2017 minus about 15 kilograms per kilowatt hour, and 2019: 88.58 percent
- Xu 2020 baseline and 2050 scenario: 70.51 percent

## 2. The recycling subtraction is a sensitivity

The 2019 IVL report states that the earlier range included about 15 kilograms
of carbon dioxide equivalent per kilowatt hour associated with recycling. The
paper subtracts that amount from each endpoint of the 2017 range as a
transparent sensitivity and does not present the result as a harmonised
measurement.

## 3. The Xu citation is corrected

The reference is Xu, C., Steubing, B., Hu, M., Harpprecht, C., van der Meide,
M., and Tukker, A. 2022. "Future greenhouse gas emissions of automotive
lithium-ion battery cell production." Resources, Conservation and Recycling
187: 106606. The earlier title referred to a different paper by the same group.

## 4. The payback is separated from the regulatory metric

The paper states that the battery-production carbon payback is a partial
comparison and is not the metric required by Article 7 of Regulation (EU)
2023/1542. The indicative conversion to energy delivered over the lifetime is
reported as arithmetic only, with the assumptions stated.

## 5. The 2050 value remains a scenario

The 2050 range of 10 to 45 kilograms per kilowatt hour is paired only with the
2020 baseline of the same model. It is not pooled with the IVL values and it is
not treated as an observation.

## Unchanged

The payback values are unchanged: 128,676 kilometres for the IVL 2017 range,
61,397 for IVL 2019, 47,794 for the Xu 2020 baseline and 20,221 for the Xu 2050
scenario. The grid sensitivity and the recycling credit are unchanged.

## Reproduction

Run `python3 tools/p02_vintage_model.py` and `python3 tools/p02_figures.py`
from the package root. The model writes the pairwise decomposition, the
robustness variants, the source table and the payback scenarios to `data/`.
The SHA256 manifest covers every file except itself.
