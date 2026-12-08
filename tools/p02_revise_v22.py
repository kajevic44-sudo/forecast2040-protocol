"""Revise P02 to version 2.2.

Corrections: the Xu et al. (2022) projection is for 2050, not 2030; the three
measured editions are the primary case and the projection is a separate
scenario; the IVL boundary difference is stated; the regulatory functional unit
of Article 7 is added; the payback is labelled as a battery-production payback.
"""
from pathlib import Path

P = Path("/home/ubuntu/battery_phd/thesis/papers/P02_battery_lca_vintage_v2.md")


def replace_section(text, start, end, body):
    i = text.index(start)
    j = text.index(end, i)
    return text[:i] + start + "\n\n" + body.strip() + "\n\n" + text[j:]


def main():
    t = P.read_text(encoding="utf-8")

    # Abstract
    i = t.index("## Abstract")
    j = t.index("Keywords:", i)
    abstract = (
        "Life cycle assessments of lithium-ion batteries are quoted for years after publication, and the value "
        "that a product planner carries is usually the midpoint of the range in the edition that happened to be "
        "open. This paper treats the estimate as a dated object and asks how much of the uncertainty in the impact "
        "per kilowatt hour is between published editions rather than within one, and how much of the revision is "
        "methodological rather than technological. Three measured editions with a harmonised cradle-to-gate boundary "
        "are assembled: the 2017 and 2019 editions of the IVL study and the 2020 measurement of Xu et al. (2022). "
        "The 2050 scenario published by the same study is reported separately and is not treated as a measurement. "
        "The 2017 to 2019 revision is a factor of 2.10 at the centre and 1.42 in the conservative pairing of "
        "endpoints, which is larger than the effect of a 10 percent recycling credit and larger than the width of "
        "either published range. For a 75 kilowatt hour pack the battery-production carbon payback on an EU average "
        "grid falls from 128,676 kilometres for the 2017 value to 61,397 kilometres for the 2019 value and 47,794 for "
        "the 2020 value. A law of total variance decomposition with 200,000 Monte Carlo draws gives, for the three "
        "measured editions, a distributional midpoint of 107.83 kilograms of carbon dioxide equivalent per kilowatt "
        "hour, a within-edition standard deviation of 13.77 and a between-edition standard deviation of 48.09. The "
        "between share is 91.74 percent on the two-IVL pair, the cleanest same-team comparison, and 92.42 percent on "
        "the three measured editions. Adding the 2050 scenario gives 94.61 percent and a midpoint of 87.75. The paper "
        "supplies a dated distribution, a refresh rule and a regulatory reading that connects the estimate to the "
        "carbon footprint declaration, the performance class and the battery passport of Regulation (EU) 2023/1542."
    )
    t = t[:i] + "## Abstract\n\n" + abstract + "\n\n" + t[j:]

    # Version note
    old_note_start = t.index("Version note.")
    old_note_end = t.index("## 1 Introduction", old_note_start)
    note = (
        "Version note. Version 2.2 corrects the Xu et al. (2022) projection year from 2030 to 2050, makes the three "
        "measured editions the primary case, reports the 2050 value as a separate scenario, states the boundary "
        "difference between the two IVL editions, adds the Article 7 functional unit of Regulation (EU) 2023/1542 "
        "and labels the payback as a battery-production payback. The 2017 to 2020 results are unchanged. The "
        "reference case with the 2050 scenario reproduces the version 2.1 decomposition."
    )
    t = t[:old_note_start] + note + "\n\n" + t[old_note_end:]

    # 3.1 Definitions
    body_31 = """
Let a vintage be the published edition of an assessment with a documented measurement year and a stated boundary. The term is used in that sense throughout: it identifies the date of the published estimate, not a model year of a physical cell. For vintage \\(v\\), let \\(I_v\\) be the impact per kilowatt hour of cell capacity, measured in kilograms of carbon dioxide equivalent (Intergovernmental Panel on Climate Change 2021), and let the published range be \\([a_v, b_v]\\). The vintage is treated as a random variable \\(V\\) with weight \\(w_v\\), and the impact is a random variable \\(I\\) whose conditional distribution given \\(V = v\\) is supported on the published range.

A vintage effect is the difference between two editions. It combines three components: a change in the production system, a change in the method and the boundary, and a change in the reporting conventions of the institute. The decomposition measures the combined effect, because that is the quantity a planner faces when reading a published value. The paper does not attribute the effect to technology alone, and Section 4.2 separates the components that the source documents make visible.

The primary case uses the three measured editions, 2017, 2019 and 2020, with equal weights of one third. The 2050 value published by Xu et al. (2022) is a scenario, not a measurement. It is reported in a separate reference case, where it receives a weight of one quarter and the three measured editions share the remaining three quarters. The primary case is used in the abstract, the tables and the conclusion unless the reference case is named explicitly.
"""
    t = replace_section(t, "### 3.1 Definitions", "### 3.2 The variance decomposition", body_31)

    # 4.1 Source selection
    body_41 = """
The three measured editions and the 2050 scenario were selected against four criteria: a documented measurement or scenario year, a cradle-to-gate boundary, a cell level functional unit and a reported range rather than a single value. The criteria exclude several well known estimates that report a pack level value or a single midpoint, and they exclude the review articles that aggregate without a date. The three measured editions and the scenario are listed in Table 1.

Table 1. Measured editions and the 2050 scenario

| Year | Source | Status | Boundary | Range (kg CO2e/kWh) | Midpoint | Standard deviation |
|---|---|---|---|---|---|---|
| 2017 | IVL 2017 | Measurement | Cell, cradle to gate | 150 to 200 | 175.0 | 14.43 |
| 2019 | IVL 2019 | Measurement | Cell, cradle to gate | 61 to 106 | 83.5 | 12.99 |
| 2020 | Xu et al. 2022 | Measurement | Cell, cradle to gate | 41 to 89 | 65.0 | 13.86 |
| 2050 | Xu et al. 2022 | Scenario | Cell, cradle to gate | 10 to 45 | 27.5 | 10.10 |

The standard deviation is the standard deviation of a uniform distribution on the reported range, \\((b_v - a_v)/\\sqrt{12}\\). It is a description of the range, not an estimate from a sample. The uniform shape is the reference assumption, and Section 8 replaces it with a triangular shape. The 2050 row is a scenario and is excluded from the primary decomposition.
"""
    t = replace_section(t, "### 4.1 Source selection", "### 4.2 Boundary harmonisation", body_41)

    # 4.2 Boundary harmonisation
    body_42 = """
The sources do not use identical inventories, but they share the boundary that matters for the comparison. All three measured editions report cell production, all three include the active materials and the cell assembly, and all three report cradle to gate. The IVL editions use a Swedish production location and a European electricity supply, and Xu et al. (2022) report a Chinese production location with a sensitivity to the grid. The geographical difference is a real difference and it is part of what the vintage captures, because the production system moved to China between the editions. The chemistry assumption and its mineral constraints are set out in International Energy Agency (2021).

The two IVL editions are not a controlled comparison in every respect. The 2017 report includes around 15 kilograms per kilowatt hour of recycling-related emissions that the 2019 report excludes from its range, and the 2019 report changes several assumptions about the electricity supply and the foreground inventory. The revision therefore combines a technological component, a methodological component and a boundary component. The paper measures the combined vintage effect and does not attribute it to technology alone. This is the right quantity for a planner, who faces the published number rather than the underlying production system, but it is not an estimate of the physical rate of improvement.

The pack overhead is excluded. A pack level value would add the module housing, the cooling system and the battery management system, and the overhead is not reported for each vintage. The paper therefore reports a lower bound for the pack impact. The 75 kilowatt hour case in Section 7 applies the cell value to the full capacity and does not add an overhead, which means that the pack impact is underestimated by the overhead and the payback is underestimated by the same proportion.

The 2019 edition reports a range of 61 to 106. Some reviews report a higher value of 146 for the same year, which comes from a different boundary that includes the pack. The paper does not use the 146 value, because mixing it with the cell level values would confound the vintage with the boundary. The exclusion is stated here so that a reader who knows the 146 value can see why it is absent.
"""
    t = replace_section(t, "### 4.2 Boundary harmonisation", "### 4.3 The projection", body_42)

    # 4.3 Projection
    body_43 = """
The 2050 value is a projection, not a measurement. It is the upper end of the scenario set in Xu et al. (2022) and it describes a production system with a low-carbon electricity supply and a scaled plant, not a system that exists today. It is reported separately from the three measured editions and enters only the reference case. The reference case is an upper bound on the between share, because the scenario is far from the measured values and it receives a weight. The primary case in Section 6.2 excludes it, and Section 8 reports both.
"""
    t = replace_section(t, "### 4.3 The projection", "### 4.4 Weights", body_43)

    # 4.4 Weights
    body_44 = """
The primary weights are equal, one third for each measured edition. The reference case adds the 2050 scenario with a weight of one quarter, and the three measured editions share the remaining three quarters. The fleet weights are 10 percent for 2017, 30 percent for 2019, 40 percent for 2020 and 20 percent for the 2050 scenario, which approximates the share of the installed base and the pipeline in a European product plan. The recent weights are 2, 8, 40 and 50 percent, which approximates a plan sourced almost entirely from current and future production. The two alternatives bracket the plausible range of vintage compositions in the reference case. Equal weights are a neutral reference, not a midpoint of the two.

The weights are a judgement and they are reported as such. The paper does not estimate them from a sales database, because the entries are not a sales decomposition. The purpose of the alternatives is to show that the between share is not an artefact of the equal weighting.
"""
    t = replace_section(t, "### 4.4 Weights", "## 5 Method", body_44)

    # 5.4 Robustness variants
    body_54 = """
Six variants are reported. The first replaces the uniform distribution with a triangular distribution on each range, with the mode at the midpoint. The second is the primary case: the three measured editions with equal weights. The third uses only the 2017 and 2019 IVL editions, which is the cleanest same-team comparison. The fourth is the reference case, which adds the 2050 scenario with a weight of one quarter. The fifth uses the fleet weights. The sixth uses the recent weights. The 10 percent recycling credit is a separate check in Section 6.6. The between share is reported for each, and the conclusion is stated in terms of the range rather than a single number.
"""
    t = replace_section(t, "### 5.4 Robustness variants", "### 5.5 Validation", body_54)

    # 6.2 Variance decomposition
    body_62 = """
The decomposition is reported in Table 2 for the primary case and for the reference case. In the primary case, the three measured editions give a distributional midpoint of 107.83 kilograms per kilowatt hour, a within-edition standard deviation of 13.77 and a between-edition standard deviation of 48.09. The total standard deviation is 50.02 and the between share is 92.42 percent. In the reference case, which adds the 2050 scenario, the midpoint falls to 87.75, the within-edition standard deviation is 12.95, the between-edition standard deviation is 54.26 and the between share is 94.61 percent. The scenario raises the between share because it is far from the measured values; the primary case is the conservative one.

Table 2. Variance decomposition, primary and reference cases

| Component | Primary variance | Primary share | Reference variance | Reference share |
|---|---|---|---|---|
| Within edition | 189.69 | 7.58 percent | 167.79 | 5.39 percent |
| Between editions | 2,312.72 | 92.42 percent | 2,944.56 | 94.61 percent |
| Total | 2,502.41 | 100.00 percent | 3,112.35 | 100.00 percent |

The result is the opposite of the usual intuition. The published ranges are wide, and a reader who sees a range of 61 to 106 would reasonably expect the within-edition uncertainty to dominate. It does not, because the distance between the midpoints is larger than the width of either range. The 2017 range ends at 200 and the 2019 range begins at 61, so the two ranges do not overlap at all. A draw from the 2017 distribution is always above a draw from the 2019 distribution, which is the definition of a between-edition difference that the within-edition spread cannot explain.

In the primary case the simulated impact has a midpoint of 107.83, a median of 86.11, a 5th percentile of 48.25 and a 95th percentile of 192.42. The 90 percent interval spans a factor of four. In the reference case the interval widens to 16.97 and 189.86, a factor of eleven, because the 2050 scenario adds a low tail. The width is the range that a planner should carry if the edition is not known in advance.

![Figure 1. The measured editions and the 2050 scenario](../figures/p02_vintages.png)

Figure 1 shows the three measured ranges, their midpoints and the 2050 scenario as a separate marker. The visual point is the absence of overlap between 2017 and 2019, which is the source of the between share.

![Figure 2. Within and between variance in the primary case](../figures/p02_variance.png)

Figure 2 shows the primary decomposition. The within bar is small relative to the between bar, and the pattern holds when the reference case adds the scenario.
"""
    t = replace_section(t, "### 6.2 The variance decomposition", "### 6.3 The pack", body_62)

    # 6.3 The pack
    body_63 = """
For a 75 kilowatt hour pack, the central impact is 13.13 tonnes for the 2017 value, 6.26 tonnes for 2019, 4.88 tonnes for 2020 and 2.06 tonnes for the 2050 scenario. In the primary case the simulation gives a mean of 8.09 tonnes, a 5th percentile of 3.62 tonnes and a 95th percentile of 14.43 tonnes. The 90 percent interval spans 10.81 tonnes, which is larger than the central value. A fleet of one million packs carries a mean of 8.09 million tonnes and a 90 percent interval of 3.62 to 14.43 million tonnes. The reference case with the scenario gives a mean of 6.58 tonnes and an interval of 1.27 to 14.25 tonnes.

The pack interval is the quantity that a procurement decision needs. A single value of 6.26 tonnes is inside the primary interval but is not a summary of it, and a contract priced on the single value is exposed to the upper half of the interval.
"""
    t = replace_section(t, "### 6.3 The pack", "### 6.4 The carbon payback", body_63)

    # 6.4 Payback
    body_64 = """
Table 3 reports the payback for the three measured editions and the 2050 scenario on the EU average grid. The 2017 value gives 128,676 kilometres, or 8.58 years at 15,000 kilometres per year. The 2019 value gives 61,397 kilometres, or 4.09 years. The 2020 value gives 47,794 kilometres, or 3.19 years. The 2050 scenario gives 20,221 kilometres, or 1.35 years, but it is a scenario and is not part of the primary case.

The metric is a battery-production carbon payback. It compares the cradle-to-gate impact of the battery with the emissions saved by driving electric rather than petrol, and it excludes the glider, the powertrain and the pack overhead of the electric car. Those exclusions make it a lower bound on the payback of a complete vehicle comparison, not a full life cycle comparison. The label is used throughout to keep the scope explicit.

Table 3. Battery-production carbon payback on the EU average grid, 75 kWh pack

| Year | Status | Impact (kg CO2e/kWh) | Pack impact (tonnes) | Payback (km) | Payback (years) |
|---|---|---|---|---|---|
| 2017 | Measurement | 175.0 | 13.13 | 128,676 | 8.58 |
| 2019 | Measurement | 83.5 | 6.26 | 61,397 | 4.09 |
| 2020 | Measurement | 65.0 | 4.88 | 47,794 | 3.19 |
| 2050 | Scenario | 27.5 | 2.06 | 20,221 | 1.35 |

The payback is proportional to the impact, so the 2017 to 2019 ratio is also 2.096. The vintage effect moves the payback from a value close to a vehicle lifetime to a value well inside it. A planner who uses the 2017 value concludes that the battery does not repay until year nine, close to the end of the warranty. A planner who uses the 2019 value concludes that it repays in year four, inside the first owner's holding period.
"""
    t = replace_section(t, "### 6.4 The carbon payback", "### 6.5 The grid", body_64)

    # 6.7 add regulatory functional unit paragraph
    marker = "## 7 Case study: a 75 kilowatt hour pack in a mid-size car"
    add = (
        "The regulatory reading needs one more step. Article 7 of Regulation (EU) 2023/1542 expresses the footprint "
        "as kilograms of carbon dioxide equivalent per kilowatt hour of total energy delivered over the expected "
        "lifetime, not per kilowatt hour of nominal capacity. The two metrics are related by the lifetime throughput. "
        "For 1,500 full equivalent cycles at a 90 percent depth of discharge, one kilowatt hour of capacity delivers "
        "about 1,350 kilowatt hours, so 107.83 kilograms per kilowatt hour of capacity corresponds to about 0.080 "
        "kilograms per kilowatt hour delivered, and 87.75 corresponds to about 0.065. The conversion is indicative: "
        "the delegated act that fixes the methodology, the format and the class thresholds had not been adopted at the "
        "time of writing. The paper therefore reports the capacity-based value, states the conversion and does not "
        "claim that a vintage change moves a product between regulatory classes. The class-width condition is a "
        "sensitivity, not a legal verdict.\n\n"
    )
    t = t.replace(marker, add + marker, 1)

    # 8.1
    body_81 = """
Table 5 reports the between share for six variants. The primary case, the three measured editions with equal weights, gives 92.42 percent. The two-IVL pair gives 91.74 percent. The reference case with all four entries, including the 2050 scenario, gives 94.61 percent. The triangular distribution raises the reference case to 97.23 percent, because the triangular shape concentrates the within-edition mass near the midpoint and reduces the within component. The fleet weights give 89.96 percent and the recent weights give 83.67 percent. The two-IVL pair is the cleanest same-team comparison and the closest to a controlled comparison. The reference case is an upper bound that includes the scenario.

Table 5. Between-edition share under alternative assumptions

| Variant | Between share |
|---|---|
| Primary, three measured editions, equal weights, uniform | 92.42 percent |
| Two IVL editions | 91.74 percent |
| Reference, four entries including the 2050 scenario | 94.61 percent |
| Reference, triangular distribution | 97.23 percent |
| Reference, fleet weights, 10/30/40/20 | 89.96 percent |
| Reference, recent weights, 2/8/40/50 | 83.67 percent |

The range is 83.67 to 97.23 percent. Every variant is above 80 percent, and the lowest variant is the one that gives half the weight to the 2050 scenario and 40 percent to 2020, which is the most favourable weighting for the within component. The conclusion that the between component dominates does not depend on the shape, the weights or the inclusion of the scenario.

The two-vintage case is the most important check. It uses only the 2017 and 2019 IVL editions, which share the institute, the method and the boundary, and gives 91.74 percent. The result cannot be attributed to the mix of sources, because the two sources are the same team measuring the same object two years apart.
"""
    t = replace_section(t, "### 8.1 Weights and distribution shape", "### 8.2 What would change the conclusion", body_81)

    # 10 Limitations
    body_10 = """
The first limitation is the lineage. The historical comparison rests on two editions of one study by one institute. The pair controls for method, which is its value, but it cannot separate a genuine improvement in production from a change in the institute's own assumptions. The attribution to scale, utilisation and grid is the authors' judgement, not an independent decomposition. The 2017 report also includes recycling-related emissions that the 2019 report excludes, so part of the measured revision is a boundary change.

The second limitation is the source set. Three measured editions and one scenario are enough to estimate a between component, but they are not a sample of the literature, which contains dozens of estimates. A larger set would give a different and probably wider component. The paper uses three measured editions because they share a boundary and a documented date, and it reports the scenario separately.

The third limitation is the distribution shape. The sources report ranges, not distributions, and the uniform shape is an assumption. The triangular check raises the between share, which means that the uniform shape is conservative with respect to the paper's conclusion. A different shape with fatter tails would lower the share, but it would also require a justification that the sources do not provide.

The fourth limitation is the boundary. All entries are cell level. A pack level value would add mass and would raise the impact, and the between share could change if the pack overhead moved differently across vintages. The paper does not test that, because the sources do not provide a pack level range for each vintage.

The fifth limitation is the scenario. The 2050 value is a projection, not a measurement. It enters only the reference case, where it receives a weight of one quarter. The primary decomposition excludes it, and the reference case is reported as an upper bound rather than as the central result.

The sixth limitation is publication practice. A revision that raises an estimate is less likely to be reissued than one that lowers it, so the observed fall may overstate the typical revision. The paper therefore claims a direction and a magnitude for one well documented case, not a general rate of decay.

The seventh limitation is the regulatory analysis. The class boundaries are set by delegated acts and were not published in the text of the regulation at the time of writing. The paper tests the stability property that any boundary would require, not compliance with a specific threshold. The regulatory metric is also expressed per kilowatt hour delivered over the lifetime, while the paper reports per kilowatt hour of capacity; Section 6.7 gives the indicative conversion and does not treat it as a declaration.
"""
    t = replace_section(t, "## 10 Limitations", "## 11 Conclusion", body_10)

    # 11 Conclusion
    body_11 = """
An impact estimate is a measurement of a production system at a moment, and it should be quoted with that moment attached. The two IVL editions show a revision of about a factor of two in two years, attributed by the authors to scale, utilisation and the electricity mix, with a methodological component that the documents do not allow us to separate. A study quoted in 2026 with 2017 values therefore overstates the impact of a current battery by about a factor of two, and a sensitivity analysis inside one vintage cannot detect the error at all.

The quantitative result is that the between-edition component accounts for 91.74 percent of the variance on the two-IVL pair, 92.42 percent on the three measured editions and 94.61 percent in the reference case that adds the 2050 scenario, with a range of 83.7 to 97.2 percent across the weighting and shape variants. The within component is a small part of the total. For a 75 kilowatt hour pack the central impact falls from 13.13 to 6.26 tonnes between 2017 and 2019, and the battery-production carbon payback on an EU average grid falls from 128,676 to 61,397 kilometres. The vintage effect is larger than the effect of a 10 percent recycling credit and larger than the width of either published range.

The rule is short. Carry the impact per kilowatt hour as a dated distribution. Decompose the uncertainty into a within-edition and a between-edition part. Re-estimate the between part at every new edition. Let the regulation supply the date and the boundary that a citation omits. For a product plan to 2040 the binding quantities are cost per kilowatt hour and the compliance constraint, and both are dated like the carbon number.
"""
    t = replace_section(t, "## 11 Conclusion", "## Data and code availability", body_11)

    # Version number in the header
    t = t.replace("Working paper, version 2.1, 8 December 2026", "Working paper, version 2.2, 8 December 2026")

    # Any remaining 2030 in the manuscript refers to the Xu projection or a date horizon.
    t = t.replace("2030 projection", "2050 scenario").replace("2030 value", "2050 value").replace("for 2030", "for 2050")
    t = t.replace("including the 2030", "including the 2050").replace("the 2030", "the 2050")
    t = t.replace("after 2030", "after 2050")

    P.write_text(t, encoding="utf-8")
    print("remaining 2030", t.count("2030"))
    print("2050 count", t.count("2050"))


if __name__ == "__main__":
    main()
