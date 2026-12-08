# The date travels with the number: source-family comparisons of published lithium-ion battery footprints and an illustrative carbon payback

Working paper, version 2.3, 8 December 2026

Armin Kajevic

## Abstract

Published battery footprint estimates are reused long after the production systems and assumptions behind them have changed. This paper asks how much the reported ranges differ across dated source editions and what that difference does to a battery-production carbon payback calculation. Two source families are analysed separately rather than pooled as if they shared one boundary. The first is the IVL 2017 and 2019 series, expressed per kilowatt hour of battery capacity. The 2019 report states that the earlier range included about 15 kilograms of carbon dioxide equivalent per kilowatt hour from recycling, so an approximate subtraction is reported only as a boundary sensitivity. The second is the prospective model of Xu et al. (2022), which reports a modelled 2020 baseline and a 2050 scenario for cell production. Within and between components are calculated for each pair under an illustrative equal-weight, uniform-on-range assumption. The unadjusted IVL pair gives a between-source share of 91.74 percent. The recycling sensitivity reduces it to 88.58 percent, and the Xu 2020 and 2050 pair gives 70.51 percent. On a fixed 210 gram grid the midpoint battery-production payback is 128,676 kilometres for the IVL 2017 range, 61,397 for IVL 2019, 47,794 for the Xu 2020 baseline and 20,221 for the Xu 2050 scenario. The percentages describe the selected mixtures, not a population variance, and the payback is not the Article 7 regulatory metric. The date, source and boundary should travel with the number, and the estimate should be refreshed when a new edition appears.

Keywords: life cycle assessment, lithium-ion battery, vintage variation, source comparability, carbon payback, reproducibility

JEL codes: Q54, Q55, L62, O33

Version note. Version 2.3 responds to an external review of version 2.2. It withdraws the pooled four-source distribution, because the IVL and Xu estimates do not share a sufficiently harmonised boundary, and replaces it with pairwise decompositions within each source family. It corrects the title of Xu et al. (2022), keeps the 2050 value as a scenario, labels the 15 kilogram recycling subtraction as a sensitivity, and states that the payback is not the metric required by Article 7 of Regulation (EU) 2023/1542.

## 1 Introduction

### 1.1 A number without a date

A product planner who needs the carbon footprint of a battery in 2026 faces a quiet problem. The number exists, it is published, it is peer reviewed, and it is almost certainly out of date. The most quoted values for cell production were produced between 2017 and 2020, on production systems that have since been rebuilt, in factories that have since been scaled, and on electricity grids that have since changed. The number travels into a business case, a declaration or a dissertation without the date on which it was measured, and the date is the part that determines whether the number is still true.

The scale of the problem is visible in the published record. The 2017 edition of the IVL study reported 150 to 200 kilograms of carbon dioxide equivalent per kilowatt hour of cell capacity. The 2019 edition of the same study, by the same institute, with a comparable boundary, reported 61 to 106 (IVL Swedish Environmental Research Institute 2017, 2019). The midpoint fell by a factor of 2.10 in two years. The physical process did not change by a factor of two. The production system did: larger factories, higher utilisation, a different chemistry mix and a cleaner electricity supply. A study that quotes the 2017 value in 2026 is not quoting a slightly conservative estimate. It is quoting a different production system.

This is not a criticism of the earlier studies. Each was correct for the system it measured. The problem is that the literature is organised as a set of estimates rather than a set of dated measurements. A review that places 150 and 61 in the same table invites the reader to average them, and the average has no physical meaning, because the two numbers describe different systems at different times.

### 1.2 Why the usual sensitivity analysis cannot see it

The standard response to uncertainty in life cycle assessment is a sensitivity analysis inside one study. The analyst varies the electricity mix, the transport distance, the cell chemistry or the allocation rule, and reports how much the result moves. That practice is necessary, and it is well codified (ISO 14040 and ISO 14044, International Organization for Standardization 2006a, 2006b). It is also structurally unable to detect the vintage problem.

The reason is that a within-study sensitivity analysis holds the production system fixed. It asks what would happen if the grid were cleaner, not what happened when the grid became cleaner. The parameter that changed between 2017 and 2019, which is the scale and utilisation of the factory, is not a parameter in either study's sensitivity table. It is the system itself. The uncertainty that matters for a long-horizon decision is therefore outside the frame of the method that is used to quantify uncertainty.

The same blind spot appears in reviews. Aichberger and Jungmeier (2020) collected a large set of battery estimates and reported a wide spread, usually interpreted as disagreement about method or boundary. Part of it is disagreement, but part of it is time. Two studies with the same boundary, chemistry and functional unit can differ by a factor of two if they were measured several years apart, and a meta-analysis that does not record the year cannot separate the two sources.

### 1.3 What this paper does

This paper treats a published battery footprint estimate as a dated, source-specific result rather than as an undated constant. The empirical material is organised into two source families. The first comprises the IVL 2017 and 2019 reports, which both express estimates per kilowatt hour of battery storage capacity but differ in the treatment of recycling and in the underlying literature, manufacturing data and electricity assumptions. The second comprises the prospective model of Xu et al. (2022), which reports a modelled 2020 baseline and a 2050 scenario for cell production across chemistries and production regions. The 2050 value is a scenario projection, not a 2030 observation.

For each source family the paper calculates the law of total variance decomposition of an equal-weight mixture of the published intervals. The weights and the uniform distributions are modelling assumptions used to illustrate the spread of the chosen ranges. They are not estimated from a population of battery assessments. The paper therefore reports pair-specific results and does not combine the IVL and Xu values into one primary distribution.

A separate vehicle-use illustration converts each source-specific estimate into a distance at which the production impact is offset by the difference in use-phase emissions between an electric and a petrol vehicle. The calculation is deliberately narrower than a full vehicle life cycle assessment. It omits non-battery vehicle production and other life cycle stages, and it does not reproduce the functional unit required for the battery carbon footprint declaration under Regulation (EU) 2023/1542.

The paper makes three contributions. The first is a decomposition that separates the width of a published range from the distance between editions, computed within a source family so that the comparison is not confounded by a change of boundary. The second is a demonstration that the difference between editions is large enough to change a product-planning calculation by years, expressed in kilometres of battery-production carbon payback. The third is a provenance rule: a footprint value should be cited with its source, its date, its status as measurement or model, its functional unit and its system boundary, and it should be replaced when a newer edition of the same source family appears.

### 1.4 Contribution and positioning

The paper sits between three literatures that rarely meet. The life cycle assessment literature has produced a large set of battery estimates, reviewed by Peters et al. (2017), Arshad et al. (2022) and Xia et al. (2022). The uncertainty literature has developed a taxonomy of parameter, scenario and model uncertainty (Reap et al. 2008; Finnveden et al. 2009). The regulation literature has begun to treat life cycle information as a compliance object (Sanyé-Mengual et al. 2022). What is missing is a treatment of the estimate as a dated object, in which editions are the observations and the revision between editions is the quantity of interest.

The claim is narrow. Within the IVL lineage, the between-edition component dominates the variance of the impact per kilowatt hour, and the size of the revision is large enough to change a payback by more than 40 percent. Within the Xu prospective model, the distance between the 2020 baseline and the 2050 scenario also dominates, although less strongly. The paper does not claim that either share is a universal rate of decay, and it does not pool the two families. It claims that the shares are measurable, that they are large, and that a planner who ignores them is carrying a distribution that is too narrow.

The paper proceeds from the literature to the framework, the data, the method, the results, the case, the robustness checks and the discussion. The appendix records the reproduction commands and the output files.

## 2 Literature

### 2.1 The battery assessment literature and its revisions

The life cycle assessment of lithium-ion batteries began as a small literature around a single question: how much energy and carbon does a battery carry before it is installed in a vehicle? Notter et al. (2010) gave an early answer for a lithium-ion pack and showed that the production stage was a material share of the lifetime impact. Hawkins et al. (2013) compared conventional and electric vehicles and made the electricity mix the central parameter. Ellingsen et al. (2014) measured a pack and reported the contribution of the cell, the module and the pack overhead. Dunn et al. (2012) examined recycling and showed that the credit depends on the process and on the material recovered. Bobba et al. (2018) extended the method to repurposed batteries and showed that the credit depends on the use that the battery is put to after retirement.

The literature then grew in two directions. The first was geographic and methodological: Dai et al. (2019) and Cusenza et al. (2019) produced inventories for particular cells and packs, and Porzio and Scown (2021) set out the considerations that a battery assessment has to address, including the boundary, the allocation and the end of life. The second was synthetic: Peters et al. (2017) reviewed the key parameters and their effect on the result, Arshad et al. (2022) reviewed the methods and the reported ranges, and Xia et al. (2022) reviewed the vehicle level assessments with attention to the battery. The synthetic literature is where the vintage problem becomes visible, because a review table places estimates from different years side by side.

The most useful lineage for this paper is the IVL series. The 2017 edition reported a range of 150 to 200 kilograms of carbon dioxide equivalent per kilowatt hour for cell production. The 2019 edition, with a comparable boundary, reported 61 to 106. The authors attributed the fall to scale, utilisation and the electricity mix, and the attribution is the one used in this paper. The two editions are not a controlled experiment, but they are one of the few repeated measurements of the same object by the same team with a documented boundary.

The Xu et al. (2022) study forms a second source family. It reports a modelled 2020 baseline of 41 to 89 kilograms per kilowatt hour for cell production and a 2050 scenario of 10 to 45 under a set of assumptions about chemistry, region and electricity supply. The 2020 value is a model baseline, not a direct measurement of a factory, and the 2050 value is a projection. The two values are paired with each other and are not pooled with the IVL ranges, because the functional units and the modelling status differ.

The recent cohort has moved from a single value to a range and from a range to a distribution. Bieker (2021) compared the life cycle emissions of combustion engine and electric passenger cars across markets and found the same dependence on the grid, and Fraunhofer ISI (2023) described the scale up, the chemistry shift and the European capacity to 2030 without converting them into a revised value. The pattern is consistent: the estimates improve, the boundary language improves, and the date of the estimate becomes more important rather than less.

### 2.2 The treatment of uncertainty

The second literature is the treatment of uncertainty itself, which has a history as long as the method (Klöpffer 1997). The standard framework distinguishes parameter uncertainty, scenario uncertainty and model uncertainty, and it recommends a sensitivity analysis for the first and a scenario analysis for the second (Reap et al. 2008; Finnveden et al. 2009). The framework is well suited to a single study and poorly suited to a comparison across studies, because it has no category for the revision of an estimate between editions.

The methodological standards define the boundary and the functional unit but not the shelf life of a result. Finkbeiner et al. (2006) set out the international standards that define the method, ISO 14040 and ISO 14044 (International Organization for Standardization 2006a, 2006b), and made the boundary and the functional unit the first objects of a review. The carbon footprint standard that a declaration uses is ISO 14067 (International Organization for Standardization 2018). Neither standard requires the publication date to travel with the number, and neither sets a maximum age for a background coefficient.

The impact assessment literature supplies the characterisation factors that convert emissions into a single indicator. Huijbregts et al. (2017) published ReCiPe2016, Hauschild et al. (2013) identified best practice for characterisation modelling, and Frischknecht et al. (2016) set out the global guidance. These choices matter for the level of the estimate, and they are a source of between-study variation. They are not, however, the source of the IVL revision: the two editions use comparable characterisation, and the fall is attributed to the foreground system.

Data quality is the closest existing concept to vintage. Weidema et al. (2013) set out a data quality guideline for the ecoinvent database that scores technological, geographical and temporal representativeness. The temporal score is a step in the right direction, but it records the age of a dataset rather than the difference between two editions of the same study, and it is attached to a background dataset rather than to the published estimate that a planner reads. The paper's between-vintage component can be read as an attempt to give the temporal dimension a magnitude.

### 2.3 Vintage, data quality and the shelf life of a coefficient

The third literature is the one that treats a coefficient as an asset with a shelf life. Bjørn et al. (2020) applied planetary and regional boundaries to the process level and showed that the same process can be assessed against different boundaries. Laurent et al. (2014) reviewed the lessons of a large body of waste management assessments and found that the comparability of results depends on assumptions that are often left implicit. Sanyé-Mengual et al. (2022) described how life cycle assessment supports EU policy and made the point that a policy use imposes a date and a boundary that a research use does not.

The regulation adds a further constraint. The battery regulation does not ask for a study; it asks for a declaration, a class and a passport, each attached to a reporting period and a conformity procedure. A legal object has a date by construction, and the research literature has no equivalent convention, which is why a paper can cite a 2017 value in 2026 without any sense of irregularity.

### 2.4 The gap

The gap is now easy to state. The literature has many estimates, a well developed method for uncertainty inside one estimate, and a regulatory framework that dates the estimate at the point of use. It does not have a method for the uncertainty between estimates of the same object at different times, and it does not have a convention that carries the date into the comparison. The paper fills the first gap with a variance decomposition and the second with a refresh rule. The IVL pair is the cleanest case for measuring both, and the Xu pair provides a second, independent check.

## 3 Framework

### 3.1 Definitions

A source family is a set of estimates produced by the same team, with the same stated method and a comparable functional unit, so that a difference between two of its editions can be interpreted. An estimate is one published range within a family, identified by its year and its status as a measurement, a model baseline or a scenario. A pair is two estimates from the same family, and it is the unit of analysis in this paper. The term vintage is used for the year of the estimate, not for the model year of a physical cell.

For estimate \(v\), let \(I_v\) be the impact per kilowatt hour, measured in kilograms of carbon dioxide equivalent (Intergovernmental Panel on Climate Change 2021), and let the published range be \([a_v, b_v]\). The impact is a random variable \(I\) whose conditional distribution given \(V = v\) is supported on the published range. The pair is treated as an equal-weight mixture of its two estimates, \(w_v = 1/2\).

The source families are not pooled. The IVL reports express the result per kilowatt hour of battery storage capacity and are literature assessments of battery production. The Xu et al. (2022) model expresses the result per kilowatt hour of cell production capacity and covers eight chemistries and three production regions across 2020 to 2050. The functional units and the modelling status differ, and a single distribution across the two families would mix a boundary change with a time change. Section 4.2 states the difference in full.

### 3.2 The variance decomposition

The law of total variance decomposes the variance of the impact into a within-interval and a between-source part:

\[
\operatorname{Var}(I) = \underbrace{\mathbb{E}\left[\operatorname{Var}(I \mid V)\right]}_{\text{within}} + \underbrace{\operatorname{Var}\left(\mathbb{E}[I \mid V]\right)}_{\text{between}}.
\]

With two estimates and a mean \(\mu_v\) and variance \(\sigma_v^2\) for each, the two terms are

\[
\operatorname{Var}(I) = \sum_v w_v \sigma_v^2 + \sum_v w_v (\mu_v - \mu)^2, \qquad \mu = \sum_v w_v \mu_v.
\]

The within term uses the variance of a uniform distribution on the published range, \(\sigma_v^2 = (b_v - a_v)^2 / 12\), because the sources publish ranges and not probability distributions. The between share is the second term divided by the total:

\[
S_B = \frac{\sum_v w_v (\mu_v - \mu)^2}{\sum_v w_v \sigma_v^2 + \sum_v w_v (\mu_v - \mu)^2}.
\]

The share is a property of the constructed two-interval mixture. It is not a population parameter for the life cycle assessment literature, it is not a direct measure of physical process uncertainty, and it is not evidence that the difference was caused by time alone. It is the quantity that decides the investment: a low share means that the width of the current study is the dominant uncertainty, and a high share means that the choice of edition is the dominant uncertainty.

### 3.3 The battery-production carbon payback

The impact is translated into a distance that a planner can compare with a vehicle lifetime. Let \(C\) be the pack capacity in kilowatt hours, \(e\) the consumption at the wall in kilowatt hours per kilometre, \(g\) the grid intensity in kilograms of carbon dioxide equivalent per kilowatt hour, and \(g_0\) the tailpipe emissions of the reference petrol car in kilograms per kilometre, including the upstream emissions of the fuel (Argonne National Laboratory 2023). The battery-production carbon payback for estimate \(v\) is the distance \(d_v\) at which the production impact equals the emissions saved:

\[
d_v = \frac{I_v C}{g_0 - g e}.
\]

The numerator is the battery impact in kilograms, because \(I_v\) is in kilograms per kilowatt hour and \(C\) is in kilowatt hours. The denominator is the saving per kilometre in kilograms. The distance is expressed in kilometres and, at an annual mileage \(m\), in years \(d_v / m\). The formula assumes that the production impact is incurred at the start and that the grid intensity is constant over the distance, which is a simplification that Section 10 records.

The reference parameters are a 75 kilowatt hour pack, a consumption of 0.18 kilowatt hours per kilometre at the wheels, a charging efficiency of 0.90 so that \(e = 0.20\) kilowatt hours per kilometre at the wall, a petrol car with 120 grams of carbon dioxide per kilometre at the tailpipe and an upstream factor of 1.20, so that \(g_0 = 0.144\) kilograms per kilometre, and an annual mileage of 15,000 kilometres. The EU average grid is 210 grams per kilowatt hour, following Ember (2025). The other grid intensities are 50, 400 and 700 grams per kilowatt hour.

The break-even grid intensity is the value of \(g\) at which the payback equals the vehicle lifetime \(L\):

\[
g_{\mathrm{be}} = \frac{g_0 - I_v C / L}{e}.
\]

A grid above \(g_{\mathrm{be}}\) gives a payback longer than the lifetime, which means that the battery never repays its production emissions over the distance considered. The break-even is reported for the IVL 2019 value and a lifetime of 200,000 kilometres.

### 3.4 What the payback is not

The payback is a partial comparison. It covers battery production and the use phase of the vehicle. It excludes the production of the glider, the powertrain and the pack overhead, the maintenance and the end of life of the vehicle. It assumes a constant grid intensity, a constant consumption and a single reference petrol car. It is not a full vehicle life cycle assessment, and it is not the carbon footprint declaration required by Article 7 of Regulation (EU) 2023/1542.

The regulatory metric is expressed per kilowatt hour of total energy delivered over the expected lifetime of the battery, while the published IVL ranges are expressed per kilowatt hour of capacity. The two are related by the lifetime throughput. For 1,500 full equivalent cycles at a 90 percent depth of discharge, one kilowatt hour of capacity delivers about 1,350 kilowatt hours. The paper does not convert the capacity-based ranges into the regulatory metric, because the delegated act that fixes the methodology, the format and the class thresholds had not been adopted at the time of writing. Section 6.7 states the arithmetic as an illustration only and does not treat it as a declaration.

The regulation nonetheless supplies the date. It requires a carbon footprint declaration for electric vehicle batteries from 18 February 2025, or 12 months after the delegated or implementing act, whichever is later; a performance class label from 18 August 2026; and a battery passport from 18 February 2027 (European Parliament and Council 2023). Each of these is a dated object: it reports a value for a reporting period, not a value for the literature. The regulation therefore does not solve the vintage problem. It makes the date mandatory, which is a necessary but not a sufficient condition.

### 3.5 The recycling credit

The recycling credit is modelled as a proportional reduction of the primary impact:

\[
I^{\text{net}}_v = I_v (1 - r c),
\]

where \(r\) is the fraction of material assumed to come from recycling and \(c\) is the credit per unit of recycled material. The reference uses a 10 percent credit, and the sensitivity uses 5 and 15 percent. The credit is applied to the cell level impact, which is the total impact in this boundary because no pack overhead is included. The credit is independent of the estimate, so the comparison is between two separate reductions.

## 4 Data

### 4.1 Source selection

Four published ranges were selected against five criteria: a documented measurement or scenario year, a stated functional unit, a stated system boundary, a reported range rather than a single value, and a source family with at least two dated editions or a dated baseline and scenario. The criteria exclude estimates that report a pack level value without a cell level counterpart, single midpoints without a range, and reviews that aggregate without a date. The four ranges are listed in Table 1.

Table 1. Source families, ranges and status

| Family | Year | Source | Status | Functional unit | Range (kg CO2e/kWh) |
|---|---|---|---|---|---|
| IVL | 2017 | IVL 2017 | Published literature review | kWh battery capacity | 150 to 200 |
| IVL | 2019 | IVL 2019 | Published estimate, selected transparent data | kWh battery capacity | 61 to 106 |
| Xu et al. | 2020 | Xu et al. 2022 | Modelled baseline | kWh cell production | 41 to 89 |
| Xu et al. | 2050 | Xu et al. 2022 | Scenario projection | kWh cell production | 10 to 45 |

The standard deviation of a uniform distribution on a range is the width of the range divided by the square root of 12. It is a description of the published range, not an estimate from a sample. The uniform shape is the reference assumption, and Section 8 replaces it with a triangular shape within each pair. The 2050 row is a scenario and is paired only with the 2020 baseline of the same model.

### 4.2 Comparability within and between families

The two IVL reports are the closest available pair. They come from the same institute, they use a battery-capacity denominator, and they describe the same class of product. They are not a controlled experiment. The 2019 report states that the earlier 2017 range included approximately 15 kilograms of carbon dioxide equivalent per kilowatt hour associated with recycling, which the 2019 range does not include. It also identifies changes in the underlying production data, including commercial scale dry room data, solvent slurry evaporation assumptions and the inclusion of near fossil free electricity scenarios. The difference between the two editions therefore combines a technological component, a methodological component and a boundary component. The paper measures the combined difference and does not attribute it to technology alone.

The Xu et al. (2022) pair is a different kind of comparison. The model reports a 2020 baseline and a 2050 scenario for cell production across eight chemistries and three production regions. The 2020 value is a modelled baseline, not a direct measurement, and the 2050 value is a scenario, not an observation. The pair measures the distance that the model places between the current system and a future system under stated assumptions. It is informative about the potential size of a revision, and it is not a revision of a published measurement.

The two families are not pooled. The IVL values are expressed per kilowatt hour of battery capacity and describe battery production. The Xu values are expressed per kilowatt hour of cell production capacity and describe a prospective model. A pooled distribution would treat a boundary change and a change of modelling status as if they were two draws from one population, and the resulting share would describe the construction rather than the sources. The paper therefore reports two family-level pairs and one boundary sensitivity, and it does not report a four-source primary distribution.

The pack overhead is excluded from every value. A pack level value would add the module housing, the cooling system and the battery management system, and the overhead is not reported for each year. The paper therefore reports a lower bound for the pack impact. The 75 kilowatt hour case in Section 7 applies the cell value to the full capacity and does not add an overhead, which means that the pack impact is underestimated by the overhead and the payback is underestimated by the same proportion.

The 2019 edition reports a range of 61 to 106. Some reviews report a higher value of 146 for the same year, which comes from a different boundary that includes the pack. The paper does not use the 146 value, because mixing it with the cell level values would confound the year with the boundary. The exclusion is stated here so that a reader who knows the 146 value can see why it is absent.

### 4.3 The 2050 scenario

The 2050 value is a projection, not a measurement. It is the range that Xu et al. (2022) report for a production system with a low carbon electricity supply and a scaled plant, not a system that exists today. It is paired with the 2020 baseline of the same model, and it is not compared with the IVL values. The pair is reported as a scenario comparison and is not used to forecast a 2050 footprint. Section 8 reports the sensitivity of the pair to the distribution shape.

### 4.4 Weights

The pair weights are equal, one half for each estimate. Equal weights are the neutral choice for a two-interval illustration, and they make the between term the squared distance between the two midpoints divided by four. The paper does not estimate the weights from a sales database, because the entries are not a sales decomposition. Section 8 reports the effect of alternative weights within the IVL pair, including weights that favour the newer edition, and shows that the qualitative conclusion does not depend on the choice.

## 5 Method

### 5.1 Monte Carlo design

For each pair the model draws 200,000 values of the impact. In each draw an estimate is selected with probability one half, and a value is drawn uniformly from the range of that estimate. The draw produces a sample of the unconditional distribution of \(I\), from which the mean, the standard deviation and the 5th, 50th and 95th percentiles are computed. The variance components are computed directly from the two midpoints and the two uniform variances, and the simulation is used to confirm that the analytical decomposition and the sample decomposition agree.

The seed is 20261208. The number of draws keeps the Monte Carlo error of the mean below 0.2 kilograms per kilowatt hour and the error of the 5th percentile below 0.5. The simulation checks the analytical formula and produces the distribution that the pack case uses. The model writes the pairwise results, the source table, the payback scenarios and the summary to the data directory, and the figures are generated from those files.

### 5.2 Payback and grid

The payback is computed from the formula in Section 3.3 for each of the five source values (IVL 2017, IVL 2017 after the recycling sensitivity, IVL 2019, Xu 2020 and Xu 2050) and for each of the four grid intensities. The result is reported in kilometres and in years at 15,000 kilometres per year. The saving over a 200,000 kilometre lifetime is computed in kilograms as the difference between the petrol emissions and the sum of the battery impact and the grid emissions, and it is reported in tonnes:

\[
S_v = g_0 L - \left( I_v C + g e L \right).
\]

A negative saving means that the electric vehicle emits more over its lifetime than the petrol reference, which happens on the 700 gram grid for the IVL 2019 value. The break-even grid is computed from the same parameters.

### 5.3 Recycling sensitivity

The recycling sensitivity subtracts 15 kilograms of carbon dioxide equivalent per kilowatt hour from each endpoint of the IVL 2017 range, which gives 135 to 185, and recomputes the pair against the IVL 2019 range. The subtraction is a transparent approximation of the recycling contribution that the 2019 report attributes to the earlier range. It is not a full harmonisation, because the reports also differ in their foreground data and electricity assumptions. The result is reported as a sensitivity and is not used as the primary IVL result.

A separate credit is applied to the 2019 value as a proportional reduction with \(r c\) equal to 0.05, 0.10 and 0.15. The comparison of interest is the size of the credit against the size of the difference between editions: a 10 percent credit reduces the 2019 value from 83.5 to 75.15, which is a smaller change than the fall from 175.0 to 83.5.

### 5.4 Robustness variants

Four variants are reported. The first replaces the uniform distribution with a triangular distribution on each range, with the mode at the midpoint. The second changes the weights within the IVL pair to 25 and 75 percent in favour of the newer edition. The third uses the endpoint pairing, 150 against 106 and 200 against 61, which gives the range of ratios that the two published ranges support. The fourth repeats the Xu pair with a triangular shape. The between share is reported for each variant, and the conclusion is stated in terms of the range rather than a single number.

### 5.5 Validation

The analytical decomposition is checked against the simulation in three ways: the mean against the weighted midpoints, the variance against the sum of the two components, and the between component against the variance of the midpoints. All three agree to the reported precision, and the comparison is recorded in the summary file. The code and the data are archived with the paper, and the reproduction commands are in Appendix A.

## 6 Results

### 6.1 The size of the IVL revision

The 2017 IVL midpoint is 175.0 kilograms of carbon dioxide equivalent per kilowatt hour and the 2019 midpoint is 83.5. The ratio at the centre is 2.096. The conservative pairing of the endpoints, 150 against 106, gives 1.415, and the widest pairing, 200 against 61, gives 3.279. The absolute fall at the centre is 91.5 kilograms per kilowatt hour, which is larger than the entire 2019 range of 45.

The revision is not a small correction. A planner who carries the 2017 midpoint in 2026 carries a value that is more than twice the 2019 midpoint, and the difference is larger than the width of the newer published range. The next subsection asks how much of the variance of a two-interval mixture this difference represents.

![Figure 1. Published ranges by year and source family](../figures/p02_vintages.png)

Figure 1 shows the four published ranges. The two IVL ranges are separated by a distance that is larger than either range, and the two Xu ranges overlap at the boundary between 45 and 41.

### 6.2 The IVL pair

The unadjusted IVL pair gives a mixture mean of 129.25 kilograms per kilowatt hour, a within-interval standard deviation of 13.73 and a between-source standard deviation of 45.75. The total standard deviation is 47.77, and the between-source share is 91.74 percent. The 5th percentile of the mixture is 65.51, the median is 150.01 and the 95th percentile is 194.93.

Table 2. Pairwise decompositions

| Pair | Mean | Within SD | Between SD | Total SD | Between share |
|---|---|---|---|---|---|
| IVL 2017 and 2019, unadjusted | 129.25 | 13.73 | 45.75 | 47.77 | 91.74 percent |
| IVL 2017 minus 15, and 2019 | 121.75 | 13.73 | 38.25 | 40.64 | 88.58 percent |
| Xu 2020 baseline and 2050 scenario | 46.25 | 12.13 | 18.75 | 22.33 | 70.51 percent |

![Figure 2. Within and between components in the three pairwise comparisons](../figures/p02_variance.png)

Figure 2 shows the two components for the three comparisons. The between component is the larger one in all three, and it is largest in the unadjusted IVL pair.

The share is large because the two midpoints are far apart relative to the width of the two ranges. The within term is the average of the two uniform variances, 188.54, and the between term is 2,093.06. The distance between the midpoints, 91.5, is more than six times the average width of the two ranges. The decomposition is a description of the two published intervals, not a test of a hypothesis, and the share has no sampling distribution.

### 6.3 The recycling sensitivity

The 2019 IVL report states that the earlier range included approximately 15 kilograms per kilowatt hour associated with recycling. Subtracting 15 from each endpoint of the 2017 range gives 135 to 185, a midpoint of 160.0. Against the 2019 range the mixture mean falls to 121.75, the between standard deviation to 38.25 and the between share to 88.58 percent. The total standard deviation is 40.64.

The sensitivity reduces the share by 3.16 percentage points and does not change the conclusion. The difference between the editions remains the dominant component after the approximate boundary correction, which means that the result is not an artefact of the recycling treatment alone. The correction is approximate and it is not a full harmonisation: the reports also differ in foreground data and electricity assumptions, and the sensitivity cannot separate those components.

### 6.4 The Xu pair

The Xu et al. (2022) pair gives a mixture mean of 46.25 kilograms per kilowatt hour, a within-interval standard deviation of 12.13 and a between-source standard deviation of 18.75. The total standard deviation is 22.33, and the between share is 70.51 percent. The 5th percentile is 13.53, the median is 43.37 and the 95th percentile is 84.15.

The share is lower than in the IVL pair because the 2020 and 2050 ranges overlap more relative to their distance. The 2020 range is 41 to 89 and the 2050 range is 10 to 45, so the upper end of the scenario range overlaps the lower end of the baseline range. The pair still places most of the variance between the two states of the model, but the dominance is weaker than in the IVL lineage. The comparison is between a modelled baseline and a scenario, not between two measurements, and it is reported as a separate result.

### 6.5 The battery-production carbon payback

Table 3 reports the payback for the five source values on the EU average grid. The IVL 2017 value gives 128,676 kilometres, or 8.58 years at 15,000 kilometres per year. The IVL 2019 value gives 61,397 kilometres, or 4.09 years. The Xu 2020 baseline gives 47,794 kilometres, or 3.19 years. The Xu 2050 scenario gives 20,221 kilometres, or 1.35 years. The IVL 2017 value after the recycling sensitivity gives 117,647 kilometres, or 7.84 years.

Table 3. Battery-production carbon payback on the EU average grid, 75 kWh pack

| Source | Impact (kg CO2e/kWh) | Battery production (t) | Payback (km) | Payback (years) |
|---|---|---|---|---|
| IVL 2017 | 175.0 | 13.13 | 128,676 | 8.58 |
| IVL 2017 minus 15 | 160.0 | 12.00 | 117,647 | 7.84 |
| IVL 2019 | 83.5 | 6.26 | 61,397 | 4.09 |
| Xu 2020 baseline | 65.0 | 4.88 | 47,794 | 3.19 |
| Xu 2050 scenario | 27.5 | 2.06 | 20,221 | 1.35 |

![Figure 3. Battery-production payback by source and grid intensity](../figures/p02_payback.png)

Figure 3 shows the payback as a function of the grid intensity for the three measured ranges. The 2017 curve lies above the 2019 curve at every intensity, and the vertical distance between them is the source effect.

The payback is a battery-production payback. It excludes the glider, the powertrain and the pack overhead, and it is not the regulatory metric. The Xu values are cell-production estimates, and the pack overhead is excluded for them as well, so the comparison across sources is like for like at the cell level and understates the pack impact for all of them.

The difference between the IVL 2017 and IVL 2019 values is 67,279 kilometres, or 4.49 years. The difference between the IVL 2019 and Xu 2020 values is 13,603 kilometres, or 0.91 years. The first difference is larger than the effect of a 10 percent recycling credit, which moves the IVL 2019 payback by about 6,140 kilometres, and larger than the width of either published range expressed in kilometres. A product plan that uses the 2017 value and a plan that uses the 2019 value describe the same vehicle with a difference of four and a half years in the payback.

### 6.6 The grid

Table 4 reports the IVL 2019 value on four grid intensities. On a 50 gram grid the payback is 46,735 kilometres and the saving over 200,000 kilometres is 20.54 tonnes. On the EU average of 210 grams the payback is 61,397 kilometres and the saving is 14.14 tonnes. On a 400 gram grid the payback is 97,852 kilometres and the saving is 6.54 tonnes. On a 700 gram grid the payback is 1,565,625 kilometres and the saving is negative, at minus 5.46 tonnes.

Table 4. Grid sensitivity, IVL 2019 value, 75 kWh pack, 200,000 km

| Grid (g CO2e/kWh) | Payback (km) | Lifetime saving (t) |
|---|---|---|
| 50 | 46,735 | 20.54 |
| 210 | 61,397 | 14.14 |
| 400 | 97,852 | 6.54 |
| 700 | 1,565,625 | -5.46 |

The break-even grid for the IVL 2019 value and a 200,000 kilometre lifetime is 563 grams per kilowatt hour. Above that intensity the battery does not repay its production emissions over the lifetime considered. The vintage effect and the grid effect are additive in the payback, and the grid effect is larger on a dirty grid. The comparison in this paper holds the grid fixed and varies the source, because the question is what the date of the estimate does to the calculation.

### 6.7 What the shares do not mean

The shares in Table 2 describe the two-interval mixtures. They are not estimates of the population variance of battery life cycle assessments, and they are not causal estimates of technological improvement. A larger and harmonised source set would give a different and probably wider between component, because it would include estimates from other teams with different boundaries. The paper's claim is therefore about the selected pairs, and the claim is stated in that form in Section 10.

The shares also do not transfer to the regulatory metric. Article 7 of Regulation (EU) 2023/1542 expresses the footprint per kilowatt hour of total energy delivered over the expected lifetime. For 1,500 full equivalent cycles at a 90 percent depth of discharge, one kilowatt hour of capacity delivers about 1,350 kilowatt hours, so the IVL 2017 midpoint of 175.0 per unit of capacity corresponds to about 0.130 per kilowatt hour delivered, and the IVL 2019 midpoint of 83.5 corresponds to about 0.062. The arithmetic is indicative, the delegated act that fixes the methodology had not been adopted at the time of writing, and the paper does not claim that a source change moves a product between regulatory classes.

## 7 Case study: a 75 kilowatt hour pack in a mid-size car

The case is a mid-size battery electric vehicle sold in Germany in 2026 with a 75 kilowatt hour pack, a consumption of 0.18 kilowatt hours per kilometre at the wheels, a charging efficiency of 0.90 and a lifetime of 200,000 kilometres. The reference petrol car emits 120 grams of carbon dioxide per kilometre at the tailpipe, and the upstream emissions of the fuel are taken as 20 percent of the tailpipe value, which gives 144 grams per kilometre.

The battery impact is the cell impact multiplied by the capacity. The pack overhead is excluded, so the result is a lower bound. The use phase is the grid intensity multiplied by the wall consumption of 0.20 kilowatt hours per kilometre and by the distance. The saving is the petrol emissions minus the sum of the battery and the grid emissions.

With the 2019 value the battery carries 6.26 tonnes, the use phase carries 8.40 tonnes on the EU average grid, and the total is 14.66 tonnes. The petrol car carries 28.80 tonnes. The saving is 14.14 tonnes, which is 49 percent of the petrol total. The payback is 61,397 kilometres, or 4.09 years.

With the 2017 value the battery carries 13.13 tonnes, the total is 21.53 tonnes, and the saving is 7.27 tonnes, which is 25 percent of the petrol total. The payback is 128,676 kilometres, or 8.58 years. The difference between the two cases is 6.87 tonnes of saving and 4.49 years of payback, for the same vehicle, the same grid and the same driving pattern. The only difference is the edition of the assessment.

With the 2020 value the battery carries 4.88 tonnes, the total is 13.28 tonnes, and the saving is 15.52 tonnes, which is 54 percent of the petrol total. The payback is 47,794 kilometres, or 3.19 years. The comparison follows the logic of International Energy Agency (2024), which reports a medium battery electric vehicle at about 15 tonnes of lifetime emissions against about 38 tonnes for an equivalent combustion vehicle on a global average. The 2020 value is a modelled baseline for cell production, not a measurement of a specific plant, and it is the value that a 2026 product plan should use only with the model assumptions attached.

The case makes the vintage effect concrete. The three vintages support three different statements about the same vehicle: a modest saving with a payback close to the warranty (2017), a saving of about half with a payback inside the first ownership (2019), and a saving of more than half with a payback of about three years (2020). A report that quotes one of them without the date is not wrong about the arithmetic. It is wrong about the object.

## 8 Robustness

### 8.1 Distribution shape

Table 5 reports the between share for the uniform and triangular shapes and for two weightings of the IVL pair. The triangular shape places the mode at the midpoint of each range and halves the within variance, so every share rises. The unadjusted IVL pair moves from 91.74 to 95.69 percent, the recycling sensitivity from 88.58 to 93.95 percent and the Xu pair from 70.51 to 82.70 percent. The conclusion that the between component dominates does not depend on the shape, and the uniform shape is the conservative one for the IVL pair.

Table 5. Between-source share under alternative assumptions

| Pair | Shape | Weights | Between share |
|---|---|---|---|
| IVL 2017 and 2019 | Uniform | 50/50 | 91.74 percent |
| IVL 2017 and 2019 | Triangular | 50/50 | 95.69 percent |
| IVL 2017 and 2019 | Uniform | 25/75 | 89.78 percent |
| IVL 2017 and 2019 | Uniform | 10/90 | 81.35 percent |
| IVL 2017 minus 15, and 2019 | Uniform | 50/50 | 88.58 percent |
| IVL 2017 minus 15, and 2019 | Triangular | 50/50 | 93.95 percent |
| Xu 2020 and 2050 | Uniform | 50/50 | 70.51 percent |
| Xu 2020 and 2050 | Triangular | 50/50 | 82.70 percent |

The weighting check is the important one for the IVL pair. A planner who believes that the 2019 edition is the better description of current production can give it 90 percent of the weight. The between share falls to 81.35 percent and remains dominant. The share would fall below 50 percent only if the two midpoints were closer together than the widths of their ranges, which is not the pattern in either family.

### 8.2 Endpoint pairing and the ratio

The ratio between the editions depends on the endpoints that are paired. The centre to centre ratio is 2.096. The conservative pairing, 150 against 106, gives 1.415. The widest pairing, 200 against 61, gives 3.279. The three ratios bracket the size of the revision that the published ranges support. The conservative ratio of 1.415 is still large enough to move the payback from 128,676 to 61,397 kilometres, which is a change of 4.49 years.

The ratio is a size, not a rate. It describes what happened between two editions of one source family, and it does not imply that the same ratio will apply to the next edition. The next revision depends on factory scale, chemistry and the grid at the factory, and those forces can move in different directions. Section 9.3 states the point in full.

### 8.3 What would change the conclusion

The conclusion would change if a harmonised source set produced a between share below 50 percent for the IVL lineage. That would require the midpoints of the editions to be closer together than the widths of their ranges, which is not the case for the two IVL reports and is not the case for the Xu pair. It would also change if the IVL difference were shown to be a boundary artefact rather than a change in the production system. The 2019 report attributes the fall to scale, utilisation and the grid, and the recycling sensitivity accounts for about 3 percentage points of the share, so the artefact explanation is possible but not supported by the documents.

A third condition would change the conclusion: if the regulation fixed a single reference value for the class, the year would no longer enter the class assignment. It does not. It requires a declaration for a reporting period, so the value is dated and the date matters.

### 8.4 What the robustness does not cover

The checks do not cover the source set. Two estimates per family are enough to compute a between component, but they are not a sample of the literature. A larger set would give a different and probably wider between component, because it would include estimates from other teams with different boundaries. The paper's claim is therefore about the selected pairs, not about the literature as a whole.

The checks also do not cover the pack overhead, the use phase after 2050 or the end of life. These are separate sources of uncertainty, additive to the source effect rather than substitutes for it. A full budget would combine them and widen the interval rather than narrow it.

## 9 Discussion

### 9.1 What a planner should carry

The practical implication is not that the literature is wrong. It is that a single number is the wrong object to carry. A planner who needs an impact per kilowatt hour for a plan to 2040 should carry four things: a central value, its vintage, the between component estimated from published revisions, and a refresh rule.

The rule can be simple. A value is current for as long as no newer edition of the same lineage exists. When a newer edition exists, the value is replaced and the between component is re-estimated from the ratio of the two editions. It does not require a forecast of the next revision or assume that the revision continues in the same direction. It requires only that the date travels with the number.

The monitoring indicator is the ratio itself. A ratio above 1.4, the conservative pairing of the IVL endpoints, is large enough to change a payback by more than 40 percent and to cross a class boundary narrower than the movement. A ratio below 1.1 would be a refinement rather than a revision. The IVL pair is at 1.42 to 2.10, which places it firmly in the first category.

### 9.2 Cost and regulation bind before carbon

The paper has focused on carbon because that is where the vintage problem is documented. The binding constraint on a product plan to 2040 is more likely to be cost per kilowatt hour and the recycled content thresholds. If cost per kilowatt hour binds before carbon, a cell that costs less is adopted before a cell that emits less, and a cell that meets the 2031 cobalt threshold is adopted before a cell that improves its carbon class.

The vintage problem applies to both. A cost estimate from 2017 is as dated as a carbon estimate from 2017, and a recycled content estimate from a pilot line is as dated as a footprint from a pilot line. The method in this paper is not specific to carbon. It applies to any quantity that is measured on a production system that changes, quoted from a source that is not revised, and used in a decision that is auditable.

The regulatory reading reinforces the point. The declaration, the class label and the passport are all dated objects. They require a value for a reporting period, not a value for the literature. A manufacturer that treats the literature value as the declaration value is not complying with the regulation; it is citing it.

### 9.3 The revision is not a trend

The fall from 2017 to 2019 is documented, and it is tempting to extrapolate it. The paper does not. The next revision depends on three forces that move in different directions. Factory scale and utilisation push the value down. A chemistry shift toward material intensive cells pushes it up. The grid at the factory pushes it down if the factory is in a decarbonising system and up if it is in a coal system. The net effect is not determined by the past, and the 2050 scenario in Xu et al. (2022) is a scenario rather than a forecast.

The correct use of the 2017 to 2019 ratio is therefore as a size, not as a rate. It tells the planner how large a revision can be in two years, which is the number needed to size the between component. It does not tell the planner what the 2050 value will be, which is the number needed to plan a product. The two questions are different, and the paper answers only the first.

### 9.4 What the result does not say

The result does not say that the 2017 value was wrong. It was correct for the system it measured. It does not say that the 2019 value is the final value. It is correct for the system that the 2019 report describes, and the next edition will describe a different system. It does not say that the revision was caused by technology alone, because the boundary and the method moved with the technology.

The result says that the choice of edition is a first-order uncertainty for a planner, larger than the width of the published range and larger than a recycling credit. It says that the uncertainty can be measured with two published numbers, without a new inventory. And it says that the measurement should be repeated at every new edition, because the size of the next revision is not known in advance.

## 10 Limitations

The first limitation is the source set. The IVL comparison rests on two editions of one study by one institute, and the Xu comparison rests on a baseline and a scenario from one model. Two estimates per family are enough to compute a between component, but they are not a sample of the literature, which contains dozens of estimates. A larger and harmonised set would give a different and probably wider component.

The second limitation is the boundary. The IVL 2017 and 2019 ranges are not perfectly harmonised. The 2017 range includes approximately 15 kilograms of carbon dioxide equivalent per kilowatt hour associated with recycling that the 2019 range excludes. The approximate subtraction is a sensitivity only, and it does not correct the other differences in foreground data and electricity assumptions. The IVL values are expressed per kilowatt hour of battery capacity, while the Xu model covers cell production, and the two families must not be pooled as though they shared an identical system boundary.

The third limitation is the status of the values. The 2050 Xu value is a scenario projection, not a measurement and not a 2030 estimate. It is analysed separately from the historical source revision. The Xu 2020 value is a modelled baseline, not a direct measurement of a factory.

The fourth limitation is the distributional assumption. Uniform distributions and equal weights are assumptions. The resulting between-source shares describe constructed mixtures and are not estimates of population level physical uncertainty. The triangular and weighting checks show that the direction of the result is stable, but they do not turn the share into a population parameter.

The fifth limitation is the payback. The vehicle calculation is a partial comparison. It excludes non-battery vehicle production and other life cycle stages, it assumes a constant grid intensity, and it does not reproduce the functional unit in Article 7 of the Batteries Regulation. The pack overhead is excluded, so the payback is a lower bound for a full pack.

The sixth limitation is publication practice. A revision that raises an estimate is less likely to be reissued than one that lowers it, so the observed fall may overstate the typical revision. The paper therefore claims a magnitude for one well documented case, not a general rate of decay.

## 11 Conclusion

A battery footprint estimate should be cited with its source, its publication date, its status as measurement or model, its functional unit and its system boundary. The selected IVL reports show a large difference between two published battery-capacity ranges, but the difference reflects more than elapsed time: the 2019 report identifies changes in production data, electricity assumptions and the treatment of recycling. The Xu et al. (2022) prospective model provides a separate comparison between a 2020 modelled baseline and a 2050 scenario for cell production. The two source families are therefore analysed separately.

Under an equal-weight uniform-mixture illustration, the IVL published range pair has a between-source variance share of 91.74 percent. An approximate recycling-scope sensitivity reduces it to 88.58 percent. The Xu 2020 and 2050 pair has a corresponding share of 70.51 percent. These figures quantify the separation of the selected intervals under stated assumptions. They do not establish a universal vintage-uncertainty share, and they do not identify a causal rate of technological improvement.

The fixed-grid battery-production payback illustration shows how the source choice can change a product-planning calculation. The IVL 2017 value gives 128,676 kilometres on the EU average grid, the IVL 2019 value gives 61,397, the Xu 2020 baseline gives 47,794 and the Xu 2050 scenario gives 20,221. The difference between the two IVL values is 4.49 years of driving. The calculation is not a complete vehicle life cycle assessment and it is not the regulatory metric required by Article 7 of Regulation (EU) 2023/1542.

The practical recommendation is to carry each footprint number with its provenance and date, to retain source-specific boundaries, and to refresh the estimate when a newer source or a materially changed production system becomes available. A stronger general estimate of between-edition uncertainty will require a larger, harmonised source set with explicit treatment of chemistry, region, electricity mix, cell versus pack boundary, recycling and modelling status.

## Data and code availability

The data are the published ranges in Table 1, each cited to the document that reports it. The code that reproduces the decompositions, the payback and the figures is in the public repository at https://github.com/kajevic44-sudo/forecast2040-protocol, under `tools/p02_vintage_model.py` and `tools/p02_figures.py`. The archived version is available at https://doi.org/10.5281/zenodo.24937943, which resolves to the current version. The support package contains the model outputs, the figures and the SHA256 manifest. No proprietary database is used.

## References

Aichberger, Christian, and Gerfried Jungmeier. 2020. "Environmental Life Cycle Impacts of Automotive Batteries Based on a Literature Review." Energies 13 (23): 6345. https://doi.org/10.3390/en13236345.

Argonne National Laboratory. 2023. GREET: Greenhouse Gases, Regulated Emissions, and Energy Use in Technologies Model. Lemont, IL: Argonne National Laboratory. https://greet.anl.gov. Accessed 7 December 2026.

Arshad, Faiza, et al. 2022. "Life Cycle Assessment of Lithium-ion Batteries: A Critical Review." Resources, Conservation and Recycling 180: 106164. https://doi.org/10.1016/j.resconrec.2022.106164.

Bieker, Georg. 2021. A Global Comparison of the Life-Cycle Greenhouse Gas Emissions of Combustion Engine and Electric Passenger Cars. Washington, DC: International Council on Clean Transportation. https://theicct.org/publication/a-global-comparison-of-the-life-cycle-greenhouse-gas-emissions-of-combustion-engine-and-electric-passenger-cars/. Accessed 7 December 2026.

Bjørn, Anders, et al. 2020. "Life Cycle Assessment Applying Planetary and Regional Boundaries to the Process Level: A Case Study of Household Consumption." International Journal of Life Cycle Assessment 25 (11): 2241-2254. https://doi.org/10.1007/s11367-020-01823-8.

Bobba, Silvia, et al. 2018. "Life Cycle Assessment of Repurposed Electric Vehicle Batteries: An Adapted Method Based on Modelling Energy Flows." Journal of Energy Storage 19: 213-225. https://doi.org/10.1016/j.est.2018.07.008.

Cusenza, Maria Anna, et al. 2019. "Energy and Environmental Assessment of a Traction Lithium-ion Battery Pack for Plug-in Hybrid Electric Vehicles." Journal of Cleaner Production 215: 634-649. https://doi.org/10.1016/j.jclepro.2019.01.056.

Dai, Qiang, et al. 2019. "Life Cycle Analysis of Lithium-Ion Batteries for Automotive Applications." Batteries 5 (2): 48. https://doi.org/10.3390/batteries5020048.

Dunn, Jennifer B., et al. 2012. "Impact of Recycling on Cradle-to-Gate Energy Consumption and Greenhouse Gas Emissions of Automotive Lithium-Ion Batteries." Environmental Science and Technology 46 (22): 12704-12710. https://doi.org/10.1021/es302420z.

Ellingsen, Linda Ager-Wick, et al. 2014. "Life Cycle Assessment of a Lithium-Ion Battery Vehicle Pack." Journal of Industrial Ecology 18 (1): 113-124. https://doi.org/10.1111/jiec.12072.

Ember. 2025. European Electricity Review 2025. London: Ember. https://ember-energy.org/latest-insights/european-electricity-review-2025/. Accessed 7 December 2026.

European Parliament and Council. 2023. Regulation (EU) 2023/1542 of the European Parliament and of the Council of 12 July 2023 concerning batteries and waste batteries. Official Journal of the European Union, L 191, 28 July 2023. https://eur-lex.europa.eu/eli/reg/2023/1542/oj. Accessed 7 December 2026.

Finkbeiner, Matthias, et al. 2006. "The New International Standards for Life Cycle Assessment: ISO 14040 and ISO 14044." International Journal of Life Cycle Assessment 11 (2): 80-85. https://doi.org/10.1065/lca2006.02.002.

Finnveden, Göran, et al. 2009. "Recent Developments in Life Cycle Assessment." Journal of Environmental Management 91 (1): 1-21. https://doi.org/10.1016/j.jenvman.2009.06.018.

Fraunhofer Institute for Systems and Innovation Research ISI. 2023. Lithium-ion Battery Roadmap. Karlsruhe: Fraunhofer ISI. https://www.isi.fraunhofer.de/content/dam/isi/dokumente/cct/2023/Fraunhofer-ISI_LIB-Roadmap-2023.pdf. Accessed 7 December 2026.

Frischknecht, Rolf, et al. 2016. "Global Guidance on Environmental Life Cycle Impact Assessment Indicators: Progress and Case Study." International Journal of Life Cycle Assessment 21 (3): 429-442. https://doi.org/10.1007/s11367-015-1025-1.

Hawkins, Troy R., et al. 2013. "Comparative Environmental Life Cycle Assessment of Conventional and Electric Vehicles." Journal of Industrial Ecology 17 (1): 53-64. https://doi.org/10.1111/j.1530-9290.2012.00532.x.

Hauschild, Michael Zwicky, et al. 2013. "Identifying Best Existing Practice for Characterization Modeling in Life Cycle Impact Assessment." International Journal of Life Cycle Assessment 18 (3): 683-697. https://doi.org/10.1007/s11367-012-0489-5.

Huijbregts, Mark A. J., et al. 2017. "ReCiPe2016: A Harmonised Life Cycle Impact Assessment Method at Midpoint and Endpoint Level." International Journal of Life Cycle Assessment 22 (2): 138-147. https://doi.org/10.1007/s11367-016-1246-y.

International Energy Agency. 2021. The Role of Critical Minerals in Clean Energy Transitions. Paris: IEA. https://doi.org/10.1787/f262b91c-en.

International Energy Agency. 2024. Global EV Outlook 2024. Paris: IEA. https://www.iea.org/reports/global-ev-outlook-2024. Accessed 7 December 2026.

International Organization for Standardization. 2006a. ISO 14040:2006. Environmental Management. Life Cycle Assessment. Principles and Framework. Geneva: ISO.

International Organization for Standardization. 2006b. ISO 14044:2006. Environmental Management. Life Cycle Assessment. Requirements and Guidelines. Geneva: ISO.

International Organization for Standardization. 2018. ISO 14067:2018. Greenhouse Gases. Carbon Footprint of Products. Requirements and Guidelines for Quantification. Geneva: ISO.

Intergovernmental Panel on Climate Change. 2021. Climate Change 2021: The Physical Science Basis. Cambridge: Cambridge University Press. https://doi.org/10.1017/9781009157896.

IVL Swedish Environmental Research Institute. 2017. Lithium-ion Vehicle Battery Production, 2017 Edition. Stockholm: IVL.

IVL Swedish Environmental Research Institute. 2019. Lithium-ion Vehicle Battery Production, Status 2019. By Erik Dahllöf and Emilsson. Stockholm: IVL. https://ivl.diva-portal.org/smash/get/diva2:1549551/FULLTEXT01.pdf. Accessed 7 December 2026.

Klöpffer, Walter. 1997. "Life Cycle Assessment: From the Beginning to the Current State." Environmental Science and Pollution Research 4 (4): 223-228. https://doi.org/10.1007/BF02986351.

Laurent, Alexis, et al. 2014. "Review of LCA Studies of Solid Waste Management Systems, Part I: Lessons Learned and Perspectives." Waste Management 34 (3): 573-588. https://doi.org/10.1016/j.wasman.2013.10.045.

Notter, Dominic A., et al. 2010. "Contribution of Li-Ion Batteries to the Environmental Impact of Electric Vehicles." Environmental Science and Technology 44 (17): 6550-6556. https://doi.org/10.1021/es903729a.

Peters, Jens F., et al. 2017. "The Environmental Impact of Li-Ion Batteries and the Role of Key Parameters: A Review." Renewable and Sustainable Energy Reviews 67: 491-506. https://doi.org/10.1016/j.rser.2016.08.039.

Porzio, Jason, and Corinne D. Scown. 2021. "Life-Cycle Assessment Considerations for Batteries and Battery Materials." Advanced Energy Materials 11 (33): 2100771. https://doi.org/10.1002/aenm.202100771.

Reap, John, et al. 2008. "A Survey of Unresolved Problems in Life Cycle Assessment, Part 2: Impact Assessment and Interpretation." International Journal of Life Cycle Assessment 13 (5): 374-388. https://doi.org/10.1007/s11367-008-0009-9.

Sanyé-Mengual, Esther, et al. 2022. "Life Cycle Assessment Support to Environmental Ambitions of EU Policies and the Sustainable Development Goals." Integrated Environmental Assessment and Management 18 (5): 1221-1232. https://doi.org/10.1002/ieam.4586.

Weidema, Bo P., et al. 2013. The Ecoinvent Database: Overview and Methodology. Data Quality Guideline for the Ecoinvent Database Version 3. St. Gallen: Ecoinvent Centre. https://www.ecoinvent.org. Accessed 7 December 2026.

Xia, Xiaoning, et al. 2022. "A Review of the Life Cycle Assessment of Electric Vehicles: Considering the Influence of Batteries." Science of the Total Environment 814: 152870. https://doi.org/10.1016/j.scitotenv.2021.152870.

Xu, Chengjian, et al. 2022. "Future Greenhouse Gas Emissions of Automotive Lithium-Ion Battery Cell Production." Resources, Conservation and Recycling 187: 106606. https://doi.org/10.1016/j.resconrec.2022.106606.

## Appendix A. Reproduction

The analysis is reproduced from the package root with two commands:

```
python3 tools/p02_vintage_model.py
python3 tools/p02_figures.py
```

The first command writes `p02_source_ranges_corrected.csv`, `p02_pairwise_decomposition.csv`, `p02_payback_scenarios_corrected.csv` and `p02_summary_corrected.json` to the data directory. The second writes the three figures to the figures directory and the payback table to the data directory. The model uses 200,000 draws per pair and the seed 20261208, so the outputs are deterministic.

The analytical decomposition is checked against the simulation: the sample mean matches the weighted midpoints to within 0.2 kilograms per kilowatt hour, the sample variance matches the sum of the two components to within 1 percent, and the sample between component matches the variance of the midpoints. The checks are recorded in the summary file.

The support package contains the manuscript source, the PDF, the Word file, the figures, the two scripts, the data outputs and a SHA256 manifest. The archive is deposited at Zenodo and linked from the repository release.

## Declaration of generative AI and AI-assisted technologies in the writing process

During the preparation of this manuscript, the author used AI-assisted tools for language editing, improving English phrasing and linguistic clarity, as well as for limited technical assistance in reviewing and supporting the preparation of analytical code. These tools were used to support the efficiency of the research workflow and did not replace the author's independent scientific work. The research objectives, methodology, analytical framework, data interpretation and scientific conclusions were determined and critically reviewed by the author. The author independently evaluated the analytical outputs, verified the reported results against the underlying data and takes full responsibility for the accuracy, originality and integrity of the manuscript and its findings.
