# P02 build state, 7 December 2026

## What exists

- Manuscript: `papers/P02_battery_lca_vintage_v2.md`, rebuilt from the 8 page note into a quantitative paper with formulas, four vintages, Monte Carlo, variance decomposition, pack case study, grid sensitivity, recycling, regulation and appendix.
- Model: `tools/p02_vintage_model.py`, seed 20261207, 200,000 draws. Outputs `data/model/p02_vintages.csv`, `p02_payback.csv`, `p02_recycling.csv`, `p02_summary.json`.
- Figures: `tools/p02_figures.py`, outputs `figures/p02_vintages.png`, `p02_variance.png`, `p02_payback.png`, and `data/model/p02_payback_by_vintage.csv`.
- Robustness: `data/model/p02_robustness.json`.
- References verified against OpenAlex: `data/reference/p02_openalex.json` and `p02_openalex2.json`.

## Key numbers

Vintages, kg CO2e per kWh, cell level, cradle to gate:
- 2017 IVL: 150 to 200, mean 175.0, sd 14.43
- 2019 IVL: 61 to 106, mean 83.5, sd 12.99; opaque case 146
- 2020 Xu et al.: 41 to 89, mean 65.0, sd 13.86
- 2030 Xu et al. projection: 10 to 45, mean 27.5, sd 10.10

Revision:
- 2017/2019 centre 2.09581, conservative 150/106 = 1.41509
- 2019/2020 centre 1.28462
- 2020/2030 centre 2.36364
- absolute fall 2017 to 2019 = 91.5 kg/kWh

Monte Carlo, equal weights:
- mean 87.75, total sd 55.79, within sd 12.95, between sd 54.26
- variance within 167.79, between 2944.56, share between 94.61 percent
- p05 16.99, p50 74.57, p95 189.86
- pack 75 kWh: mean 6.58 t, p05 1.27 t, p95 14.24 t
- one million packs: 6.58 Mt mean

Weights:
- fleet 10/30/40/20: mean 74.05, share between 89.96 percent
- recent 2/8/40/50: mean 49.93, share between 83.67 percent
- three measured vintages: share 92.42 percent
- two vintages 2017/2019: share 91.74 percent
- triangular four: share 97.23 percent

Payback, 75 kWh, 200,000 km, 0.18 kWh/km, charging efficiency 0.90, petrol 120 g/km tailpipe x 1.20 upstream = 144 g/km:
- EU grid 210: 2017 128,676 km (8.58 years), 2019 61,397 km (4.09), 2020 47,794 km (3.19), 2030 20,221 km (1.35)
- 2019 grid scenarios: 50 g 46,735 km, 3.12 y, saving 20.54 t; 210 g 61,397 km, 4.09 y, 14.14 t; 400 g 97,852 km, 6.52 y, 6.54 t; 700 g 1,565,625 km, 104.38 y, -5.46 t

Recycling credit on 83.5: 5 percent 79.325, 10 percent 75.15, 15 percent 70.975.

## Regulation facts used

Regulation (EU) 2023/1542:
- carbon footprint declaration from 18 August 2025
- performance class label from 18 August 2026
- battery passport from 18 February 2027
- recycled content from 18 August 2031: 16 percent cobalt, 85 percent lead, 6 percent lithium, 6 percent nickel
- from 18 August 2036: 26 percent cobalt, 85 percent lead, 12 percent lithium, 15 percent nickel

IEA Global EV Outlook 2024:
- LFP pack emissions about one third lower than NMC
- battery lifecycle emissions fall about 35 percent by 2035 in the Announced Pledges Scenario
- electricity in battery supply chain 400 to 420 g/kWh
- medium BEV 15 t lifetime against 38 t for ICE, 2035 purchase, global average
- BEV sold 2023 about half the lifetime emissions of an equivalent ICE

## Remaining steps

1. Add in-text citations for the references not yet cited: Argonne GREET, Bieker 2021, Ember 2025, IEA 2021, ISO 14040, ISO 14044, ISO 14067, IPCC 2021, Klöpffer 1997, Weidema 2013, Fraunhofer ISI 2023.
2. Build the PDF with `python3 tools/build_paper.py papers/P02_battery_lca_vintage_v2.md`.
3. Run the independent review with `python3 tools/independent_review.py papers/P02_battery_lca_vintage_v2.md docs/P02_INDEPENDENT_REVIEW.md`.
4. Fix the review findings and rebuild.
5. Then Zenodo. The local browser went offline at 11:59 UTC on 7 December, so the upload needs the browser back or a Zenodo token.

## P10 state

- Corrected after the independent review: bootstrap share 0.8632 not 0.9384, credit changes 128 not 130, reverse t 0.120510, cumulative t -1.540173, log t -0.610220, rolling last window 2015, HHI figure description, post 1950 "less independent information", Pearson 1895 reference, Table 4 boundary note.
- Rebuilt at 35 pages. Review file `docs/P10_INDEPENDENT_REVIEW.md`.
- Not uploaded yet, because the user asked for review before sending and the browser went offline.
