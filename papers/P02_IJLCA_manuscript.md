# Dating the number is necessary but not sufficient: cross-study variation in published lithium-ion battery footprints and its consequences for carbon payback

Armin Kajevic

Independent researcher, Ingolstadt, Germany

Correspondence: armin.kajevic@outlook.de

ORCID: 0009-0004-1241-8313

Version 3.1, 14 December 2026

## Abstract

Purpose. Published estimates of the greenhouse gas footprint of lithium-ion vehicle batteries are used for years after their publication, often without the date attached. This paper asks how much of the variation between published estimates is associated with the year of publication, how much lies within publication years where method and boundary differ, and what the resulting spread does to a carbon payback calculation.

Methods. Sixteen dated cradle-to-gate estimates in kilograms of carbon dioxide equivalent per kilowatt hour of battery capacity, published between 2011 and 2024, were assembled from a published compilation and five primary studies. Each record carries its source, level (cell or pack), region and access date. Log footprints are regressed on the year of publication with heteroskedasticity-robust standard errors, with and without controls. The variance is decomposed into a between-year and a within-year part. Four estimates from two source families are compared directly, holding the method constant. The spread is then passed to a payback model for a 75 kilowatt hour pack.

Results. The sixteen estimates range from 40 to 344 kilograms per kilowatt hour, a factor of 8.6, with a median of 103.5. Inside a single publication year the highest value exceeds the lowest by a median factor of 3.1, and by 8.6 in 2016. The year of publication alone explains 16.7 per cent of the variance in log footprints, with a coefficient of minus 6.3 per cent per year (conventional interval minus 11.6 to minus 0.6). Adding the assessment level reduces the coefficient to minus 4.3 per cent, with a cluster-robust interval from minus 12.1 to plus 3.2 and a permutation p value of 0.29. Adding region raises the coefficient to minus 11.7 per cent, but that specification is unstable with sixteen records and is treated as an upper bound. The coefficient is negative in every leave-one-out estimate, between minus 8.0 and minus 1.8 per cent per year. When the year is treated as a category rather than a line, between-year differences account for 30.4 per cent of the variance and within-year differences for 69.6 per cent. When the method is held constant inside a source family, the date moves the number by about half: 175 to 83.5 kilograms per kilowatt hour between 2017 and 2019, and 65 to 27.5 in a projection to 2050. For a 75 kilowatt hour pack the carbon payback ranges from 40,000 to 344,000 kilometres.

Conclusions. Dating an estimate is necessary, because within a constant method the number falls quickly. It is not sufficient, because across the literature the differences between study designs, boundaries and chemistries move the number further than the date does. Databases and declarations should carry the year, the boundary and the level together, and payback calculations should propagate the spread rather than use a single value.

Keywords: lithium-ion battery; life cycle assessment; carbon footprint; carbon payback; data quality; ISO 14044

## 1 Purpose

The battery is the largest single contributor to the cradle-to-gate greenhouse gas emissions of a battery electric vehicle. Estimates of that contribution are quoted in policy documents, in vehicle homologation files, in investor presentations and in the environmental product declarations that the European battery regulation now requires. Most of those quotations use a number that was published years earlier.

The number is not stable. A study published in 2011 placed the footprint of a lithium-ion pack at 200 to 250 kilograms of carbon dioxide equivalent per kilowatt hour. A study published in 2023 placed a lithium iron phosphate pack at 55 kilograms. Both are cradle-to-gate estimates of the same functional unit. A practitioner who uses the first number for a battery procured in 2026 will overstate the footprint by a factor of four; a practitioner who uses the second for a nickel manganese cobalt pack will understate it. The choice is usually made by citation habit rather than by method.

This paper treats published footprints as dated observations rather than as a single true value. It asks three questions. First, how much of the variation between published estimates is associated with the year of publication. Second, how much of the variation lies between years and how much lies within a single year, where method, boundary and chemistry differ. Third, what the resulting spread implies for a carbon payback calculation of the kind used in vehicle procurement and in policy appraisal.

The answers are less flattering to the date than the title of the paper might suggest, and that is the point. The year matters a great deal when the method is held constant: inside two source families the footprint falls by about half within two years, and by more than half in a projection to 2050. Across the literature the year explains less than a fifth of the variance, because studies published in the same year differ by a factor of three on average and by a factor of eight at the extreme. Dating a number is therefore necessary but not sufficient. The method has to travel with the number as well.

The contribution is threefold. The paper provides a dated, provenance-linked dataset of sixteen estimates that can be extended as new studies appear. It separates the between-year and within-year components of the variance instead of reporting a single range, which is what most reviews do. And it converts the spread into the unit that decisions are made in, kilometres of carbon payback, so that the consequence of choosing one published value over another becomes visible.

The paper does not estimate the true footprint of any battery. It estimates how much a published footprint depends on when and how it was produced. That is a question about the literature, and it is answered with the tools of a meta-analysis rather than with a new life cycle assessment.

## 2 Background

### 2.1 The spread of published values

Reviews of battery life cycle assessment have documented a wide range of estimates for more than a decade. Aichberger and Jungmeier (2020) compared studies of automotive batteries and found that the results depended strongly on the assumed production electricity mix and on the system boundary. Peters et al. (2017) reviewed the role of key parameters and reached a similar conclusion. Porzio and Scown (2021) set out the methodological choices that drive the differences, including allocation, scale and the treatment of precursor materials. Arshad et al. (2022) and Xia et al. (2022) extended the review to a larger set of studies and reported ranges that span an order of magnitude.

The individual studies that supply the values are equally varied. Notter et al. (2010) provided one of the first cradle-to-gate assessments of a lithium-ion battery in a passenger car. Majeau-Bettez et al. (2011) compared lithium-ion and nickel metal hydride batteries for plug-in hybrid and battery electric vehicles. Dunn et al. (2012) examined the effect of recycling on the cradle-to-gate result. Ellingsen et al. (2014) assessed a complete pack rather than a cell, Hawkins et al. (2013) compared conventional and electric vehicles over the full life cycle, and Zackrisson et al. (2010) addressed the boundary between the battery and the vehicle. The methodological literature that frames these choices is summarised by Finnveden et al. (2009) and Hellweg and Canals (2014).

The largest quantitative synthesis is Bouter et al. (2022), who screened more than five hundred life cycle assessments and retained thirty-two studies with 377 observations. They report a range from 15 to 487 kilograms of carbon dioxide equivalent per kilowatt hour, an overall median of 59.2, and medians by chemistry of 72.5 for nickel manganese cobalt, 73.5 for lithium iron phosphate, 74.1 for lithium manganese oxide and 41.7 for nickel cobalt aluminium. Their analysis is a meta-analysis in the statistical sense: it models the reported values as a function of study characteristics.

The present paper differs from Bouter et al. (2022) in three ways. It uses a smaller and deliberately dated sample, sixteen estimates rather than 377 observations, because the object of interest is the time path rather than the average. It separates the between-year and within-year variance instead of estimating a pooled mean. And it carries the spread into a payback calculation. The smaller sample is a limitation and is treated as one; the advantage is that every record can be traced to a named table and an access date.

### 2.2 Why the date should matter

Four mechanisms connect the publication year to the reported footprint.

The first is the electricity mix. Battery production is energy intensive, and the carbon intensity of the grid in the producing region has fallen in most industrialised economies since 2011. A study that uses a current grid mix will report a lower footprint than an otherwise identical study that uses the mix of a decade earlier.

The second is scale and learning. Cell and pack production has grown by more than an order of magnitude since 2011, and the energy and material intensity per kilowatt hour has fallen with it. Studies that use data from a new plant will report lower values than studies that use data from a pilot line.

The third is chemistry. The share of lithium iron phosphate in automotive batteries has risen sharply, and lithium iron phosphate has a lower cradle-to-gate footprint per kilowatt hour than nickel manganese cobalt in most assessments. A change in the chemistry mix therefore lowers the average published value even if nothing else changes.

The fourth is methodological learning. Inventory data have improved, allocation rules have been clarified, and the treatment of precursor materials has become more consistent. This mechanism does not have a clear direction, but it changes the numbers.

The four mechanisms operate together, which is why a trend in publication year cannot be interpreted as technological learning. It is a composite of technology, geography, chemistry and method. The decomposition in this paper is designed to show how much of the composite is left once the level of the assessment and the region are held constant.

### 2.3 Comparability under ISO 14040 and ISO 14044

The international standards define the conditions under which two life cycle assessments can be compared. ISO 14040:2006 sets out the principles and the framework, and ISO 14044:2006 sets out the requirements. Neither standard prescribes a single method for batteries, but both make comparability conditional on equivalent functional unit, system boundary, allocation, data quality and impact assessment method (ISO 2006a, 2006b; Finkbeiner et al. 2006). ISO 14067:2018 adds the requirements for a product carbon footprint and is the reference that the European declaration most closely resembles (ISO 2018).

This paper is not a life cycle assessment and does not claim conformity with either standard. It applies the comparability principles as screening criteria for the records that enter the sample. A record is admitted only if it reports a cradle-to-gate greenhouse gas result for an automotive lithium-ion battery, expresses the result per kilowatt hour of capacity, uses a hundred-year global warming potential, and states the level of the assessment. Records that report only the use phase, only recycling, or a full life cycle without a separable cradle-to-gate value are excluded. Records that report a range are entered at the midpoint and the range is retained for the weighting and for the descriptive statistics.

Three comparability problems survive the screening and are stated openly. The functional unit of the literature is one kilowatt hour of capacity, whereas the European battery regulation uses one kilowatt hour of energy delivered over the battery lifetime, which depends on the number of cycles and on the depth of discharge. The system boundary of a pack includes the cells, the module housing, the cooling system and the battery management system, whereas the boundary of a cell includes only the cell. And the regional boundary differs between studies, even when the producing country is the same, because the electricity supply chain is modelled differently.

The screening therefore produces a sample that is comparable enough for a regression on publication year, but not comparable enough for a ranking of individual studies. No ranking is attempted. This is consistent with ISO 14044:2006, which requires that comparative assertions disclosed to the public be based on a critical review, a requirement that a meta-analysis of published values cannot satisfy.

### 2.4 Regulatory context

Regulation (EU) 2023/1542 establishes a carbon footprint declaration for batteries placed on the European market. The declaration is to be based on a calculation methodology adopted by delegated act, and the functional unit is the total energy delivered by the battery over its lifetime, expressed per kilowatt hour. The regulation also requires a carbon footprint performance class and, at a later stage, a maximum threshold. The use of life cycle assessment in European policy has been reviewed by Sanyé-Mengual et al. (2022), and the comparison of vehicle life cycle emissions that motivates the declaration is documented by Bieker (2021) and by the International Energy Agency (2024).

The regulation changes the status of published values. A value that was adequate for a research article in 2017 is not adequate for a declaration under the regulation, because the declaration requires a specific functional unit, a specific boundary and a specific data set. The spread documented in this paper is therefore not only a scientific problem; it is a compliance problem for any manufacturer that fills a declaration with a literature value.

The regulation does not solve the dating problem. It fixes the method but not the year of the underlying data, and a declaration built on an inventory from 2019 will carry the footprint of 2019. The paper returns to this point in the discussion.

### 2.5 What is new here

The reviews cited above establish that published values differ. This paper asks a narrower question and answers it in three steps that the reviews do not take.

It measures the share of the variance that is attributable to the publication year, rather than reporting the range. It shows that the share is small across the literature and large within a source family, which reconciles the impression that values fall over time with the observation that the literature as a whole does not converge. And it converts the spread into carbon payback kilometres, which is the unit in which procurement and policy decisions are actually made.

## 3 Data and methods

### 3.1 Sample construction

The sample was assembled in three passes.

The first pass used the compilation in the International Council on Clean Transportation briefing on battery manufacturing and electric vehicle life cycle emissions (ICCT 2018). Table 1 of that briefing reports eleven cradle-to-gate estimates published between 2011 and 2017, together with the study names. Those eleven records were entered with the values as reported. They are the estimates attributed by the briefing to Majeau-Bettez et al. (2011), Nealer et al. (2015), Ambrose and Kendall (2016), Dunn et al. (2016), Ellingsen et al. (2016), Kim et al. (2016), Peters et al. (2016), Hao et al. (2017), Messagie (2017), Romare and Dahllöf (2017) and Wolfram and Wiedmann (2017). Full bibliographic details for the studies that are not listed separately in the references are in the briefing, Table 1.

The second pass added the 2019 report of the Swedish Environmental Research Institute on lithium-ion battery production (Emilsson and Dahllöf 2019), which reports a range for nickel manganese cobalt packs. The 2017 report of the same institute was already in the sample through the compilation, as Romare and Dahllöf (2017), and it was not entered twice. The two reports form a source family with a similar method and a shared author, and they are used together in the within-family comparison.

The third pass added recent primary studies that report a value per kilowatt hour with a stated boundary: Xu et al. (2022), Kim et al. (2023), Llamas-Orozco et al. (2023) and Manjong et al. (2024). The 2024 record reports two chemistries, 107 for lithium iron phosphate and 94 for nickel manganese cobalt, and the midpoint of 100.5 is used with the range retained.

The final sample contains sixteen records published in eight years between 2011 and 2024. Every record has a source URL and an access date of 13 December 2026. The full table is in Appendix A.

Two exclusions are worth stating. The 2050 projection in Xu et al. (2022), which reports 10 to 45 kilograms per kilowatt hour for 2050, is excluded from the regression because it is a projection and not an observation. It is used only in the within-family comparison, where it shows the direction and the size of the projected change. The 2010 estimate by Notter et al. is excluded because the value could not be verified against the primary source within the accession window; including an unverified value would violate the provenance rule of the dataset. The study is cited in the background because it is the origin of the modern literature, but it does not enter the sample.

### 3.2 Harmonisation

All values are expressed in kilograms of carbon dioxide equivalent per kilowatt hour of battery capacity, at the cradle-to-gate boundary, with a hundred-year global warming potential. The impact assessment method differs between studies, and the characterisation factors follow the ReCiPe family in most of the recent ones (Huijbregts et al. 2017). No value was converted between units, because all sources report in the same unit. No value was adjusted for inflation, electricity mix or chemistry; adjustment would impose the analyst's assumptions on the primary studies and would remove the variation that the paper is trying to measure.

Where a source reports a range, three numbers are recorded: the low value, the high value and the midpoint. The midpoint is used in the regression. The range is used in two ways: as a weight in the weighted least squares specification, and as a descriptive measure of the uncertainty that the primary study itself reports.

The level of the assessment is coded as cell or pack. A cell value excludes the module and pack hardware; a pack value includes it. The distinction matters because pack values are mechanically higher per kilowatt hour than cell values for the same cell footprint, and because the mix of cell and pack studies changes over time. Region is coded as Europe, China, United States, Global, Australia or unspecified, following the primary source.

### 3.3 Descriptive statistics

The distribution of the sixteen values is summarised by the median, the minimum, the maximum and the ratio of the maximum to the minimum. The same statistics are computed inside each publication year, and the median of the within-year ratios is reported. This measure answers the question that a range cannot answer: how much do studies that were published at the same time differ from each other.

### 3.4 Regression model

The estimating equation is

ln(F) = alpha + beta (year) + gamma (pack) + delta (region) + epsilon,

where F is the midpoint footprint of a record in kilograms per kilowatt hour, year is the year of publication, pack is a dummy equal to one when the assessment is at pack level, and region is a vector of region dummies. The coefficient beta is the average proportional change in the footprint per additional year of publication. The percentage change per year is 100 times the exponential of beta minus one.

Three specifications are reported. The first includes the year only. The second adds the pack dummy. The third adds the region dummies. Standard errors are heteroskedasticity-robust (HC1). The small sample of sixteen records limits the number of controls that can be included without overfitting, and the three specifications are treated as a range rather than as a single preferred model.

### 3.5 Variance decomposition

The total sum of squares of the log footprint is decomposed into a between-year component, the sum over years of the number of records in the year times the squared difference between the year mean and the grand mean, and a within-year component, the residual. The between-year share is the fraction of the total that is attributable to differences between year means when the year is treated as a category.

This share is not the same quantity as the R squared of the year-only regression, and the two should not be read as one number. The categorical share of 30.4 per cent allows each year to have its own mean, so it captures the full difference between years, including a step change. The R squared of 16.7 per cent forces the year means onto a straight line, so it captures only the linear part of the same variation. A large gap between the two would indicate that the time path is not linear, but with eight publication years the gap cannot be interpreted as a shape. Both are reported because they answer different questions: how much of the variation lies between years at all, and how much of it a linear trend can represent.

The decomposition answers the central question of the paper. If the between-year share is large, the date is the main source of variation and a dated value is enough. If the within-year share is large, the method is the main source of variation and a dated value is not enough.

### 3.6 Within-family comparisons

Two source families provide a direct comparison with the method held constant. The IVL reports for 2017 and 2019 use the same model structure, share one author (Dahllof), and report a range for nickel manganese cobalt packs. The Xu et al. (2022) study reports a 2020 value and a 2050 projection for cell production using the same model. The percentage change between the two members of each family is computed and compared with the between-year coefficient from the regression.

### 3.7 Payback model

The carbon payback of a battery is the distance a vehicle must drive before the emissions avoided by using electricity instead of petrol exceed the emissions embodied in the battery. The model used here is deliberately simple and is stated in full so that it can be replaced.

The battery capacity is 75 kilowatt hours. The electric vehicle consumes 0.18 kilowatt hours per kilometre at the meter, and the grid carbon intensity of 250 grams of carbon dioxide equivalent per kilowatt hour is applied to that figure, so the charging losses are inside the 0.18 rather than inside the 250. The petrol comparator emits 120 grams per kilometre at the tailpipe, which excludes the emissions from producing and distributing the fuel. The avoided emissions per kilometre are therefore 120 minus 0.18 times 250, or 75 grams per kilometre. The embodied emissions are the footprint in kilograms per kilowatt hour multiplied by 75 kilowatt hours. The payback distance is the embodied emissions in grams divided by 75 grams per kilometre.

The model is applied to every record in the sample. The ratio of the highest to the lowest payback is reported, together with the range in kilometres. The purpose is not to estimate the payback of a particular vehicle but to show how far the answer moves when the published value is changed. The result is a battery production payback, not a full vehicle comparison: it does not include the difference in vehicle manufacturing outside the battery, the difference in maintenance, or the end of life of either vehicle. Because the petrol comparator is measured at the tailpipe, the payback reported here is an upper bound for the electric vehicle: including the production and distribution of petrol would raise the avoided emissions and shorten the payback.

### 3.8 Software and reproducibility

The dataset, the script and the outputs are deposited in the public repository listed under Data availability. The script reads the dataset and writes the regression table, the variance decomposition, the robustness table, the spread table, the payback table and the two figures. The seed is not used because the procedures are deterministic. The results in this paper can be reproduced with one command, stated in Appendix B.

### 3.9 Limitations of the design

The sample is not a random sample of the literature. It is a sample of estimates that were selected by two compilations and by a targeted search for recent primary studies. Estimates that were never cited by a compilation, or that were published in languages other than English, are less likely to be included. The sample therefore over-represents studies that were visible to the compilers, which is also the set of studies that practitioners are most likely to use.

The sixteen records are too few for a full meta-regression with chemistry, boundary and region controls. The paper therefore reports a range of specifications rather than a preferred estimate, and it does not claim to identify a causal effect of time. The coefficient on the year is a descriptive association, conditional on the controls that the sample can support.

The values are not independent. Several records share authors, data sources or models, and the effective number of independent observations is smaller than sixteen. This is stated where it matters and is the reason the paper relies on the within-family comparisons as well as on the regression.

## 4 Results

### 4.1 The distribution of published values

The sixteen estimates range from 40 to 344 kilograms of carbon dioxide equivalent per kilowatt hour, with a median of 103.5 and a mean of 121.4. The ratio of the maximum to the minimum is 8.6. The distribution is skewed to the right: the lower quartile is 69.0, the upper quartile is 148.5, and the highest value is more than twice the upper quartile.

Table 1 reports the summary statistics. Figure 1 plots the values against the year of publication, with the range reported by each study shown as a vertical line and the level of the assessment shown by colour. Figure 2 plots the ratio of the highest to the lowest value inside each publication year.

The within-year spread is the first substantive result. In 2016, five studies reported values between 40 and 344, a ratio of 8.6. In 2017, four studies reported values between 56 and 175, a ratio of 3.1. In 2023, two studies reported 55 and 101, a ratio of 1.8. The median ratio across the years with more than one record is 3.1. Only three years have more than one record, 2016 with five, 2017 with four and 2023 with two, so the median is a summary of three observations and is reported as such. Studies published in the same year, in these three years, typically differ from each other by a factor of three.

Table 1. Summary statistics of the sixteen published estimates

| Statistic | Value |
|---|---|
| Records | 16 |
| Publication years | 8 |
| Minimum, kg CO2e per kWh | 40.0 |
| Lower quartile | 69.0 |
| Median | 103.5 |
| Mean | 121.4 |
| Upper quartile | 148.5 |
| Maximum | 344.0 |
| Maximum divided by minimum | 8.6 |
| Median within-year ratio | 3.1 |

Figure 1. Published cradle-to-gate footprints by year of publication, 2011 to 2024. Vertical lines show the range reported by each study; colour shows whether the assessment is at cell or pack level. Source: Appendix A.

![Figure 1: published footprint values by year](/home/ubuntu/battery_phd/thesis/figures/fig27_p02_vintages.png)

Figure 2. Ratio of the highest to the lowest published value inside each publication year. Only years with at least two records are shown. Source: Appendix A.

![Figure 2: within-year spread of published footprint values](/home/ubuntu/battery_phd/thesis/figures/fig28_p02_spread.png)

### 4.2 The association with the year of publication

Table 2 reports the three specifications. With the year alone, the coefficient is minus 0.0649, which corresponds to a fall of 6.3 per cent per year. The 95 per cent interval runs from minus 0.123 to minus 0.006 in log points, or from minus 11.6 to minus 0.6 per cent per year, and the p value is 0.030. Over the thirteen years that separate the first and the last record, the fitted fall is 57.0 per cent. The year alone explains 16.7 per cent of the variance in log footprints.

Adding the pack dummy reduces the coefficient to minus 0.0443, or 4.3 per cent per year, with a p value of 0.273. The pack dummy is positive, as expected, and the R squared rises to 0.253. The year effect is no longer distinguishable from zero at conventional levels.

Adding the region dummies raises the coefficient to minus 0.1245, or 11.7 per cent per year, with a p value of 0.001 and an R squared of 0.650. The region controls absorb a large part of the variation, and the year coefficient becomes larger and more precise. This specification should be read with caution: with sixteen records and six parameters, the region dummies are estimated from a handful of observations each, and the coefficient is sensitive to which regions are included.

The three specifications bracket the association rather than identify it. The honest summary is that the year is associated with a fall of between 4 and 12 per cent per year, that the association is statistically clear in two of the three specifications, and that it is not robust to the inclusion of the level of the assessment, which is the control that the data support best.

The conventional standard errors treat the sixteen records as independent, which they are not: several share a publication year, and several share authors or a model. The covariance was therefore also estimated by clustering on the publication year, which gives eight clusters and seven degrees of freedom. With the level control, the cluster-robust standard error is 0.0324, the coefficient of minus 0.0443 has a t statistic of minus 1.37 against a t distribution with seven degrees of freedom, and the p value is 0.214. The cluster-robust interval is minus 0.121 to plus 0.032, which in proportional terms runs from minus 11.4 to plus 3.3 per cent per year.

A permutation test provides a second check that does not rely on an asymptotic approximation. The year labels were shuffled across the sixteen records 20,000 times, keeping the level of the assessment fixed, and the coefficient was re-estimated on each draw. The share of draws with a coefficient at least as large in absolute value as the observed one is 0.288. The conclusion is the same as with the clustered errors: the year coefficient with the level control is negative but not distinguishable from zero at conventional levels.

The two checks do not rescue the region specification. With sixteen records and six parameters, three region dummies are estimated from a handful of observations each, and the coefficient of minus 0.1245 should be read as an upper bound on the association rather than as an estimate. It is reported because it shows how sensitive the result is to the control set, not because it is preferred.

Table 2. Regression of the log footprint on the year of publication

| Specification | Coefficient on year | Robust standard error | 95 per cent interval, log points | Change per year, per cent | Change over 13 years, per cent | R squared |
|---|---|---|---|---|---|---|
| Year only | -0.0649 | 0.0299 | -0.1235 to -0.0064 | -6.3 | -57.0 | 0.167 |
| Year and level | -0.0443 | 0.0400 | -0.1234 to 0.0349 | -4.3 | -43.7 | 0.253 |
| Year, level and region | -0.1245 | 0.0388 | -0.2005 to -0.0484 | -11.7 | -80.2 | 0.650 |

Note: n equals 16 in all specifications. Standard errors are heteroskedasticity-robust (HC1).

### 4.3 Between-year and within-year variance

Table 3 reports the decomposition. The total sum of squares of the log footprint is 4.662. The between-year component is 1.415, or 30.4 per cent of the total. The within-year component is 3.247, or 69.6 per cent.

The result is the centre of the paper. Less than a third of the variation between published estimates is explained by the year in which they were published. More than two thirds lies in differences between studies published in the same year, which may reflect method, boundary, chemistry, region and data source. The decomposition measures how much of the variation is left inside a year; it does not attribute that residual to a particular cause.

The R squared values tell the same story from a different angle. The year alone explains 16.7 per cent. The level of the assessment raises the share to 25.3 per cent. The full set of controls raises it to 65.0 per cent, which means that most of the variation is associated with observable study characteristics rather than with time.

Table 3. Decomposition of the variance of log footprints

| Component | Sum of squares | Share of total, per cent |
|---|---|---|
| Between publication years | 1.415 | 30.4 |
| Within publication years | 3.247 | 69.6 |
| Total | 4.662 | 100.0 |

Note: n equals 16. The between-year component is the sum over years of the number of records times the squared difference between the year mean and the grand mean.

### 4.4 Robustness

Table 4 reports eleven alternative specifications. The year coefficient is negative in ten of them and positive in one, the median regression, which is discussed below.

The coefficient is minus 6.3 per cent in the year-only specification, minus 4.3 per cent with the level control, minus 4.4 per cent in the weighted specification that gives less weight to studies with wide ranges, and minus 3.5 per cent when the top-down outlier of Ambrose and Kendall is removed. It is minus 8.4 per cent when the sample is restricted to pack-level studies and minus 6.4 per cent when the 2024 record is excluded. It is minus 2.1 per cent and statistically indistinguishable from zero when the sample is restricted to studies published from 2015 onward.

The weighted specification uses the inverse of one plus the range squared, so a study that reports a point value receives a weight of one rather than an infinite weight. Even with that adjustment, a reported range is not a standard error, and the specification is a sensitivity check rather than a precision-weighted meta-analysis. It is reported for transparency and not used as the preferred model.

The Theil-Sen estimator, which is robust to outliers, gives minus 7.2 per cent per year. The median regression gives minus 10.8 per cent with a p value of 0.064. The two robust estimators agree with the least squares estimates in sign and in order of magnitude.

The specification that fails is the one that matters most for the interpretation. When the sample is restricted to studies published from 2015 onward, the association disappears. This is consistent with a real decline that happened before 2015 and flattened afterwards, and it is also consistent with a small sample in which the early high values carry the trend. The data cannot distinguish between the two.

The coefficient is stable in sign across specifications and unstable in size. That is the correct description of a sixteen-record meta-analysis, and it is why the paper does not report a single preferred estimate.

The leave-one-out analysis supports the sign and confirms the fragility of the size. Dropping one record at a time and re-estimating the specification with the level control gives coefficients between minus 0.083 and minus 0.018, or between minus 8.0 and minus 1.8 per cent per year. Every one of the sixteen estimates is negative. The smallest coefficient appears when the 2023 lithium iron phosphate record is dropped, and the largest when the 2016 bottom-up record is dropped. No single record changes the sign, and no single record leaves the coefficient significant at the five per cent level in all specifications.

Table 4. Robustness of the year coefficient

| Specification | Records | Coefficient | p value | Change per year, per cent |
|---|---|---|---|---|
| Year only | 16 | -0.0649 | 0.030 | -6.3 |
| Year and level | 16 | -0.0443 | 0.273 | -4.3 |
| Year, level and region | 16 | -0.1245 | 0.001 | -11.7 |
| Weighted by inverse range squared | 16 | -0.0452 | 0.271 | -4.4 |
| Top-down outlier removed | 15 | -0.0358 | 0.388 | -3.5 |
| Pack level only | 13 | -0.0881 | 0.003 | -8.4 |
| From 2015 onward | 15 | -0.0216 | 0.665 | -2.1 |
| 2024 record excluded | 15 | -0.0660 | 0.041 | -6.4 |
| Theil-Sen | 16 | -0.0720 | not applicable | -6.9 |
| Median regression | 16 | -0.1079 | 0.064 | -10.2 |
| Cluster-robust by year, year and level | 16 | -0.0443 | 0.214 | -4.3 |
| Permutation test, year and level | 16 | -0.0443 | 0.288 | -4.3 |
| Leave-one-out range, year and level | 15 each | -0.0831 to -0.0177 | not applicable | -8.0 to -1.8 |

Note: the dependent variable is the log of the midpoint footprint. The cluster-robust p value uses a t distribution with seven degrees of freedom, one fewer than the number of publication years. The permutation p value is based on 20,000 shuffles of the year labels. A Europe-only specification was estimated but is not reported, because the five European records cannot support three parameters; the coefficient is unstable and the standard error exceeds the coefficient.

### 4.5 Within-family comparisons

Table 5 reports the two comparisons in which the method is held constant.

The IVL reports for 2017 and 2019 share an author, Lisbeth Dahllöf, and a similar model structure, although the author order and the co-author differ. The 2017 report gives a range of 150 to 200 kilograms per kilowatt hour for a nickel manganese cobalt pack, with a midpoint of 175. The 2019 report gives 61 to 106, with a midpoint of 83.5. The fall is 52.3 per cent in two years, which corresponds to a log change of minus 0.740 over the two years, or minus 0.370 per year. The year-only coefficient from the pooled regression is minus 0.065, so the within-family change is about 5.7 times the pooled coefficient. The comparison to the coefficient with the level control, minus 0.044, gives a ratio of about 8.4.

The Xu et al. (2022) study reports 41 to 89 kilograms per kilowatt hour for cell production in 2020 and 10 to 45 for 2050, with midpoints of 65 and 27.5. The projected fall is 57.7 per cent over thirty years, or about 2.8 per cent per year. The comparison is not a time series, because the second value is a projection, but it shows the direction and the scale that the authors expect.

The two comparisons point in the same direction. Inside a family, where the method and the boundary are held constant and one author is common to both reports, the date moves the number by about half within a few years. Across families, the method moves the number by a factor of eight. The pooled regression averages the two effects and therefore understates the first and overstates the second.

Table 5. Within-family comparisons with the method held constant

| Family | Earlier value | Later value | Change, per cent | Years | Implied change per year, per cent |
|---|---|---|---|---|---|
| IVL 2017 to IVL 2019 | 175.0 | 83.5 | -52.3 | 2 | -0.370 |
| Xu et al. 2020 to 2050 projection | 65.0 | 27.5 | -57.7 | 30 | -0.029 |

Note: values are midpoints of the reported ranges in kilograms of carbon dioxide equivalent per kilowatt hour. The last column is the change in log points per year, which is the unit of the regression coefficient. The second comparison uses a projection and is not an observation.

### 4.6 Carbon payback

Table 6 reports the payback distance for every record, using the assumptions stated in Section 3.7. The embodied emissions of a 75 kilowatt hour pack range from 3,000 to 25,800 kilograms. The avoided emissions are 75 grams per kilometre. The payback distance therefore ranges from 40,000 to 344,000 kilometres, a ratio of 8.6.

The range is not a confidence interval. It is the range that a decision maker inherits when the published value is chosen without a rule. A procurement office that uses the 2016 top-down estimate will conclude that the battery never pays back its carbon within the life of the vehicle. A procurement office that uses the 2016 bottom-up estimate will conclude that it pays back within about three years of average driving at 13,000 kilometres per year. Both are using a published cradle-to-gate estimate from the same year.

The median record gives 103.5 kilograms per kilowatt hour and a payback of 103,500 kilometres, which is about eight years at 13,000 kilometres per year. The interquartile range of the records gives a payback between 69,000 and 148,500 kilometres. The result is sensitive to the driving assumptions in level but not in ratio. Across grid intensities of 150 to 350 grams per kilowatt hour at the stated consumption, the avoided emissions range from 57 to 93 grams per kilometre and the median payback from 83,000 to 136,000 kilometres; varying consumption between 0.15 and 0.22 kilowatt hours per kilometre widens the range to 80,000 to 181,000 kilometres. The ratio between the highest and the lowest record stays at 8.6 in every case, because the same comparator is applied to every record, so the spread is a property of the footprints and not of the driving assumptions.

Table 6. Carbon payback for a 75 kilowatt hour pack, selected records

| Study | Year | kg CO2e per kWh | Embodied emissions, kg | Payback, km |
|---|---|---|---|---|
| Dunn et al. | 2016 | 40.0 | 3,000 | 40,000 |
| Llamas-Orozco et al. | 2023 | 55.0 | 4,125 | 55,000 |
| Messagie | 2017 | 56.0 | 4,200 | 56,000 |
| Xu et al. | 2022 | 65.0 | 4,875 | 65,000 |
| Emilsson and Dahllof | 2019 | 83.5 | 6,262 | 83,500 |
| Manjong et al. | 2024 | 100.5 | 7,538 | 100,500 |
| Kim et al. | 2023 | 101.0 | 7,575 | 101,000 |
| Wolfram and Wiedmann | 2017 | 106.0 | 7,950 | 106,000 |
| Peters et al. | 2016 | 110.0 | 8,250 | 110,000 |
| Hao et al. | 2017 | 111.5 | 8,363 | 111,500 |
| Kim et al. | 2016 | 140.0 | 10,500 | 140,000 |
| Ellingsen et al. | 2016 | 157.0 | 11,775 | 157,000 |
| Romare and Dahllof | 2017 | 175.0 | 13,125 | 175,000 |
| Majeau-Bettez et al. | 2011 | 225.0 | 16,875 | 225,000 |
| Ambrose and Kendall | 2016 | 344.0 | 25,800 | 344,000 |

Note: assumptions are a 75 kilowatt hour pack, 0.18 kilowatt hours per kilometre, a grid intensity of 250 grams per kilowatt hour, and a petrol comparator of 120 grams per kilometre, giving 75 grams avoided per kilometre. The lowest record, Dunn et al. (2016) at 40 kilograms per kilowatt hour, is a cell level estimate and not a pack estimate; it is included because it is the lower bound of the published range, and the payback it implies, 40,000 kilometres, is therefore a lower bound for a pack of this size rather than a pack result. The upper bound, Ambrose and Kendall (2016) at 344 kilograms per kilowatt hour, is reported at pack level in the compilation used here and is retained as such.

## 5 Discussion

### 5.1 Dating is necessary

The within-family comparisons show that the date is not a cosmetic attribute. When the method is held constant, the footprint falls by about half in two years in the IVL family and by more than half in the Xu projection to 2050. A value without a date is therefore not a measurement; it is a measurement of an unknown year, and the error can be a factor of two.

The practical implication is simple. Every published value used in a calculation should carry the year of the underlying data, not only the year of publication, and the year should be displayed wherever the value is displayed. A database field that records the value but not the year is not fit for the purpose that the European regulation now assigns to it.

### 5.2 Dating is not sufficient

The decomposition shows that the year explains less than a third of the variance across the literature. The rest lies within publication years, where study design, boundary, chemistry and region differ. With sixteen records the paper cannot say which of those factors carries most of the residual, and it does not claim to. What it can say is that the residual is larger than the time component, so a dated value from a study with a different boundary is still the wrong value, and the error can be larger than the error from using an undated value with the right boundary.

This is the sense in which dating is not sufficient. The date is one attribute of a number, and it has to travel with the other attributes: the functional unit, the system boundary, the level of the assessment, the chemistry, the region and the data quality. The phrase that gives the paper its title is meant literally. The number should be cited as a tuple, not as a scalar.

The result also explains a puzzle in the literature. Reviews report ranges that span an order of magnitude, and readers conclude that the literature is unreliable. The decomposition shows that the literature is heterogeneous in a structured way: studies published in the same year differ because they ask different questions and draw different boundaries, not because they are wrong. The appropriate response is not to average them but to select the ones that match the question and to report the spread of the ones that remain.

### 5.3 Implications for databases and declarations

Three changes would make the literature easier to use.

The first is a mandatory year field in every life cycle inventory and every carbon footprint dataset, with the year of the underlying data separated from the year of publication. The ecoinvent database already documents the reference year of its datasets and a data quality guideline (Weidema et al. 2013), but the practice is not universal, and secondary compilations often drop the field.

The second is a mandatory boundary flag at the cell and pack level. The pack dummy alone raises the R squared from 0.167 to 0.253 in this sample, which means that a quarter of the variation is associated with a distinction that a user can check in a single field.

The third is a distribution instead of a point. A declaration that reports 100 kilograms per kilowatt hour without a range implies a precision that the literature does not support. A declaration that reports the value together with the interquartile range of comparable studies is more honest and more useful, and it is compatible with the requirement of the regulation that the methodology be transparent.

### 5.4 Implications for the regulation

The European battery regulation sets the framework and the essential elements of the declaration, and leaves the detailed calculation rules to a delegated act. It does not fix the data year. A manufacturer that follows the delegated act with an inventory from 2019 will produce a declaration that is methodologically correct and empirically dated. The regulation should therefore require the reference year of the inventory to be disclosed alongside the footprint, in the same way that financial statements disclose the reporting period.

The regulation also changes the functional unit, from one kilowatt hour of capacity to one kilowatt hour of energy delivered over the lifetime. The published literature mostly uses the former. A conversion is possible only if the cycle life and the depth of discharge are known, and those are battery-specific. The gap between the literature and the regulation is therefore another source of incomparability, and it is larger than the spread that this paper measures for a single chemistry.

### 5.5 Limitations

The sample is small and selected. Sixteen records cannot support a full meta-regression, and the coefficients move across specifications. The paper reports the range rather than a point estimate, but a reader who wants a single number will not find one here. Eleven of the sixteen records come from a single compilation, and the two extremes that set the factor of 8.6, the top-down estimate of Ambrose and Kendall and the bottom-up estimate of Dunn et al., were checked against that compilation rather than against the primary studies. The dataset records the source URL for each value so that a reader can repeat the check, but the check has not yet been done for those two records.

The year in the regression is the year of publication, not the reference year of the inventory. A study published in 2023 may use production data from 2019, and a study published in 2017 may use data from 2015. The publication year is therefore a proxy for the age of the data, and it is a noisy one. The direction of the bias is not obvious: if recent studies use older inventories, the measured association understates the effect of the data year; if they use current inventories, it overstates it. Reference years were not reported consistently enough across the sixteen records to be coded, and a dataset that codes them is the first requirement for a stronger test.

The values are not independent. Several records share authors and models, and the effective sample size is smaller than sixteen. The within-family comparisons are an attempt to use the dependence rather than to ignore it, but they cover only two families.

The payback model uses a single grid intensity for the use phase and a single fuel comparator. A real calculation would use a country-specific grid mix that changes over the life of the vehicle, and the payback would differ. The model is a vehicle for the spread, not an estimate of a particular vehicle.

The dataset records the values as reported by the compilations. Where a compilation reports a range, the midpoint is used, and the midpoint may not correspond to the value that the primary study would report for a specific battery. The full table with the ranges allows a reader to check this.

### 5.6 What would change the conclusion

The conclusion that the method dominates the date would change if a larger sample, coded for boundary and chemistry, showed that the year coefficient survives the controls and that the within-year variance falls once chemistry is held constant. Bouter et al. (2022) provide the raw material for such a test with 377 observations. Replicating the decomposition on their data, with a chemistry and boundary code for every observation, is the natural next step.

The conclusion that the date matters within a family would change if a third IVL report, or an independent replication of the same model, showed a stable value rather than a fall. No such report was found in the accession window.

## 6 Conclusions

Published estimates of the cradle-to-gate footprint of lithium-ion vehicle batteries are dated observations, and the date matters. Inside a source family, where the method is constant, the footprint falls by about half within two years. A value quoted without its year can therefore be wrong by a factor of two.

The date is not the whole story. Across sixteen estimates published between 2011 and 2024, the year of publication explains 16.7 per cent of the variance in log footprints, and the between-year component is 30.4 per cent of the total. The remaining 69.6 per cent lies within publication years, where method, boundary, chemistry and region differ. Studies published in the same year differ by a median factor of 3.1, and by a factor of 8.6 in 2016.

The consequence for practice is that the number should be cited as a tuple: value, year, boundary, level, chemistry and region. A scalar value, however recent, is not enough. For a 75 kilowatt hour pack the choice among published values moves the carbon payback between 40,000 and 344,000 kilometres, which is the difference between a battery that pays back its carbon within the life of the vehicle and one that does not.

The policy consequence is that dating should be mandatory in declarations and databases, and that a declared footprint should carry the reference year of its inventory. The methodological consequence is that the next meta-analysis should code boundary and chemistry for every observation, so that the within-year variance can be attributed rather than merely measured.

## Data availability

The dataset, the regression outputs and the figures are available in the public repository at https://github.com/kajevic44-sudo/forecast2040-protocol. The dataset is `data/model/p02_vintages_v3.csv`; the outputs are in `data/model/p02_v3/`. The archive is deposited at Zenodo under the concept DOI 10.5281/zenodo.24516636. All sources were accessed on 13 December 2026.

## Code availability

The analysis is reproduced by `tools/p02_model_v3.py`. The script reads the dataset and writes every table and figure reported in the paper. The repository also contains the rendering script for the manuscript.

## Declarations

Funding. This research received no external funding.

Competing interests. The author declares no competing interests.

Ethics approval. Not applicable. The study uses published data only and involves no human participants or animals.

Declaration of generative AI and AI-assisted technologies in the writing process. During the preparation of this manuscript, the author used AI-assisted tools for language editing, improving English phrasing and linguistic clarity, as well as for limited technical assistance in reviewing and supporting the preparation of analytical code. These tools were used to support the efficiency of the research workflow and did not replace the author's independent scientific work. The research objectives, methodology, analytical framework, data interpretation and scientific conclusions were determined and critically reviewed by the author. The author independently evaluated the analytical outputs, verified the reported results against the underlying data and takes full responsibility for the accuracy, originality and integrity of the manuscript and its findings.

## References

Aichberger, Christian, and Gerfried Jungmeier. 2020. "Environmental Life Cycle Impacts of Automotive Batteries Based on a Literature Review." Energies 13 (23): 6345. https://doi.org/10.3390/en13236345.

Arshad, Faiza, et al. 2022. "Life Cycle Assessment of Lithium-ion Batteries: A Critical Review." Resources, Conservation and Recycling 180: 106164. https://doi.org/10.1016/j.resconrec.2022.106164.

Bieker, Georg. 2021. A Global Comparison of the Life-Cycle Greenhouse Gas Emissions of Combustion Engine and Electric Passenger Cars. Washington, DC: International Council on Clean Transportation. https://theicct.org/publication/a-global-comparison-of-the-life-cycle-greenhouse-gas-emissions-of-combustion-engine-and-electric-passenger-cars/. Accessed 13 December 2026.

Bouter, Antoine, et al. 2022. "The Greenhouse Gas Emissions of Automotive Lithium-Ion Batteries: A Statistical Review of Life Cycle Assessment Studies." Journal of Cleaner Production 358: 131472. https://ifp.hal.science/hal-03655253. Accessed 13 December 2026.

Dunn, Jennifer B., et al. 2012. "Impact of Recycling on Cradle-to-Gate Energy Consumption and Greenhouse Gas Emissions of Automotive Lithium-Ion Batteries." Environmental Science and Technology 46 (22): 12704-12710. https://doi.org/10.1021/es302420z.

Ellingsen, Linda Ager-Wick, et al. 2014. "Life Cycle Assessment of a Lithium-Ion Battery Vehicle Pack." Journal of Industrial Ecology 18 (1): 113-124. https://doi.org/10.1111/jiec.12072.

Emilsson, Erik, and Lisbeth Dahllöf. 2019. Lithium-Ion Vehicle Battery Production: Status 2019 on Energy Use, CO2 Emissions, Use of Metals, Products Environmental Footprint, and Recycling. Report C 444. Stockholm: IVL Swedish Environmental Research Institute. https://www.diva-portal.org/smash/get/diva2%3A1549551/FULLTEXT01.pdf. Accessed 13 December 2026.

European Parliament and Council. 2023. Regulation (EU) 2023/1542 of the European Parliament and of the Council of 12 July 2023 concerning batteries and waste batteries. Official Journal of the European Union, L 191, 28 July 2023. https://eur-lex.europa.eu/eli/reg/2023/1542/oj. Accessed 13 December 2026.

Finkbeiner, Matthias, et al. 2006. "The New International Standards for Life Cycle Assessment: ISO 14040 and ISO 14044." International Journal of Life Cycle Assessment 11 (2): 80-85. https://doi.org/10.1065/lca2006.02.002.

Finnveden, Göran, et al. 2009. "Recent Developments in Life Cycle Assessment." Journal of Environmental Management 91 (1): 1-21. https://doi.org/10.1016/j.jenvman.2009.06.018.

Hao, Han, et al. 2017. "GHG Emissions from the Production of Lithium-Ion Batteries for Electric Vehicles in China." Sustainability 9 (4): 504. https://doi.org/10.3390/su9040504.

Hawkins, Troy R., et al. 2013. "Comparative Environmental Life Cycle Assessment of Conventional and Electric Vehicles." Journal of Industrial Ecology 17 (1): 53-64. https://doi.org/10.1111/j.1530-9290.2012.00532.x.

Hellweg, Stefanie, and Llorenç Milà i Canals. 2014. "Emerging Approaches, Challenges and Opportunities in Life Cycle Assessment." Science 344 (6188): 1109-1113. https://doi.org/10.1126/science.1248361.

Huijbregts, Mark A. J., et al. 2017. "ReCiPe2016: A Harmonised Life Cycle Impact Assessment Method at Midpoint and Endpoint Level." International Journal of Life Cycle Assessment 22 (2): 138-147. https://doi.org/10.1007/s11367-016-1246-y.

International Council on Clean Transportation. 2018. Effects of Battery Manufacturing on Electric Vehicle Life-Cycle Greenhouse Gas Emissions. Briefing. Washington, DC: ICCT. https://theicct.org/wp-content/uploads/2021/06/EV-life-cycle-GHG_ICCT-Briefing_09022018_vF.pdf. Accessed 13 December 2026.

International Energy Agency. 2024. Global EV Outlook 2024. Paris: IEA. https://www.iea.org/reports/global-ev-outlook-2024. Accessed 13 December 2026.

International Organization for Standardization. 2006a. ISO 14040:2006. Environmental Management. Life Cycle Assessment. Principles and Framework. Geneva: ISO.

International Organization for Standardization. 2006b. ISO 14044:2006. Environmental Management. Life Cycle Assessment. Requirements and Guidelines. Geneva: ISO.

International Organization for Standardization. 2018. ISO 14067:2018. Greenhouse Gases. Carbon Footprint of Products. Requirements and Guidelines for Quantification. Geneva: ISO.

IVL Swedish Environmental Research Institute. 2017. Lithium-Ion Vehicle Battery Production, 2017 Edition. Stockholm: IVL.

Kim, Han Chul, et al. 2016. "Cradle-to-Gate Emissions from a Commercial Electric Vehicle Li-Ion Battery: A Comparative Analysis." Environmental Science and Technology 50 (14): 7715-7722. https://doi.org/10.1021/acs.est.6b00830.

Kim, Han Chul, et al. 2023. "Cradle-to-Gate and Use-Phase Carbon Footprint of a Commercial Electric Vehicle Li-Ion Battery." Environmental Science and Technology 57 (32): 11834-11843. https://pubmed.ncbi.nlm.nih.gov/37515579/. Accessed 13 December 2026.

Llamas-Orozco, Jorge A., et al. 2023. "Estimating the Environmental Impacts of Global Lithium-Ion Battery Supply Chain: A Temporal, Geographical, and Technological Perspective." PNAS Nexus 2 (11): pgad361. https://pmc.ncbi.nlm.nih.gov/articles/PMC10683946/. Accessed 13 December 2026.

Majeau-Bettez, Guillaume, Troy R. Hawkins, and Anders Hammer Strømman. 2011. "Life Cycle Environmental Assessment of Lithium-Ion and Nickel Metal Hydride Batteries for Plug-In Hybrid and Battery Electric Vehicles." Environmental Science and Technology 45 (10): 4548-4554. https://doi.org/10.1021/es103607c.

Manjong, Nelson Bunyui, et al. 2024. "Exploring Raw Material Contributions to the Greenhouse Gas Emissions of Lithium-Ion Battery Production." Journal of Energy Storage 100: 113566. https://doi.org/10.1016/j.est.2024.113566.

Messagie, Maarten. 2017. Life Cycle Analysis of the Climate Impact of Electric Vehicles. Brussels: Transport and Environment. https://www.transportenvironment.org. Accessed 13 December 2026.

Nealer, Rachael, David Reichmuth, and Don Anair. 2015. Cleaner Cars from Cradle to Grave: How Electric Cars Beat Gasoline Cars on Lifetime Global Warming Emissions. Cambridge, MA: Union of Concerned Scientists. https://www.ucsusa.org. Accessed 13 December 2026.

Notter, Dominic A., et al. 2010. "Contribution of Li-Ion Batteries to the Environmental Impact of Electric Vehicles." Environmental Science and Technology 44 (17): 6550-6556. https://doi.org/10.1021/es903729a.

Peters, Jens F., et al. 2017. "The Environmental Impact of Li-Ion Batteries and the Role of Key Parameters: A Review." Renewable and Sustainable Energy Reviews 67: 491-506. https://doi.org/10.1016/j.rser.2016.08.039.

Porzio, Jason, and Corinne D. Scown. 2021. "Life-Cycle Assessment Considerations for Batteries and Battery Materials." Advanced Energy Materials 11 (33): 2100771. https://doi.org/10.1002/aenm.202100771.

Romare, Mia, and Lisbeth Dahllöf. 2017. The Life Cycle Energy Consumption and Greenhouse Gas Emissions from Lithium-Ion Batteries: A Study with Focus on Current Technology and Batteries for Light-Duty Vehicles. Report C 243. Stockholm: IVL Swedish Environmental Research Institute.

Sanyé-Mengual, Esther, et al. 2022. "Life Cycle Assessment Support to Environmental Ambitions of EU Policies and the Sustainable Development Goals." Integrated Environmental Assessment and Management 18 (5): 1221-1232. https://doi.org/10.1002/ieam.4586.

Weidema, Bo P., et al. 2013. The Ecoinvent Database: Overview and Methodology. Data Quality Guideline for the Ecoinvent Database Version 3. St. Gallen: Ecoinvent Centre. https://www.ecoinvent.org. Accessed 13 December 2026.

Wolfram, Paul, and Thomas Wiedmann. 2017. "Electrifying Australian Transport: Hybrid Life Cycle Analysis of a Transition to Electric Light-Duty Vehicles and Renewable Electricity." Applied Energy 206: 531-540. https://doi.org/10.1016/j.apenergy.2017.08.054.

Xia, Xiaoning, et al. 2022. "A Review of the Life Cycle Assessment of Electric Vehicles: Considering the Influence of Batteries." Science of the Total Environment 814: 152870. https://doi.org/10.1016/j.scitotenv.2021.152870.

Xu, Chengjian, et al. 2022. "Future Greenhouse Gas Emissions of Automotive Lithium-Ion Battery Cell Production." Resources, Conservation and Recycling 187: 106606. https://doi.org/10.1016/j.resconrec.2022.106606.

Zackrisson, Mats, et al. 2010. "Life Cycle Assessment of Lithium-Ion Batteries for Plug-In Hybrid Electric Vehicles: Critical Issues." Journal of Cleaner Production 18 (15): 1519-1529. https://doi.org/10.1016/j.jclepro.2010.06.004.

## Appendix A. The sixteen dated estimates

| Id | Study | Year | Low | High | Midpoint | Level | Chemistry | Region | Reported by |
|---|---|---|---|---|---|---|---|---|---|
| V01 | Majeau-Bettez et al. | 2011 | 200.0 | 250.0 | 225.0 | pack | unspecified | Europe | ICCT 2018, Table 1 |
| V02 | Nealer et al. | 2015 | 73.0 | 73.0 | 73.0 | pack | unspecified | United States | ICCT 2018, Table 1 |
| V03 | Ambrose and Kendall | 2016 | 194.0 | 494.0 | 344.0 | pack | unspecified | Global | ICCT 2018, Table 1 |
| V04 | Dunn et al. | 2016 | 30.0 | 50.0 | 40.0 | cell | unspecified | United States | ICCT 2018, Table 1 |
| V05 | Ellingsen et al. | 2016 | 157.0 | 157.0 | 157.0 | pack | NMC | Europe | ICCT 2018, Table 1 |
| V06 | Kim et al. | 2016 | 140.0 | 140.0 | 140.0 | pack | NMC | unspecified | ICCT 2018, Table 1 |
| V07 | Peters et al. | 2016 | 110.0 | 110.0 | 110.0 | pack | mixed | Europe | ICCT 2018, Table 1 |
| V08 | Hao et al. | 2017 | 96.0 | 127.0 | 111.5 | pack | NMC | China | ICCT 2018, Table 1 |
| V09 | Messagie | 2017 | 56.0 | 56.0 | 56.0 | pack | unspecified | Europe | ICCT 2018, Table 1 |
| V10 | Romare and Dahllof | 2017 | 150.0 | 200.0 | 175.0 | pack | NMC | unspecified | ICCT 2018, Table 1 |
| V11 | Wolfram and Wiedmann | 2017 | 106.0 | 106.0 | 106.0 | pack | unspecified | Australia | ICCT 2018, Table 1 |
| V12 | Emilsson and Dahllof | 2019 | 61.0 | 106.0 | 83.5 | pack | NMC | Europe | IVL 2019 |
| V13 | Xu et al. | 2022 | 41.0 | 89.0 | 65.0 | cell | NMC | Global | Xu et al. 2022 |
| V14 | Kim et al. | 2023 | 101.0 | 101.0 | 101.0 | pack | unspecified | unspecified | Kim et al. 2023 |
| V15 | Llamas-Orozco et al. | 2023 | 55.0 | 55.0 | 55.0 | pack | LFP | Global | Llamas-Orozco et al. 2023 |
| V16 | Manjong et al. | 2024 | 94.0 | 107.0 | 100.5 | cell | LFP and NMC | Global | Manjong et al. 2024 |

Note: values are kilograms of carbon dioxide equivalent per kilowatt hour of capacity at the cradle-to-gate boundary. NMC is nickel manganese cobalt; LFP is lithium iron phosphate. All sources were accessed on 13 December 2026; the URLs are recorded in the dataset.

## Appendix B. Reproduction and full robustness table

The analysis is reproduced from the repository root with one command:

```
.venv/bin/python tools/p02_model_v3.py
```

The command writes `regressions.csv`, `variance.csv`, `robustness.csv`, `spread.csv`, `payback.csv` and `summary.json` to `data/model/p02_v3/`, and the two figures to `figures/`. A second command, `.venv/bin/python tools/p02_checks_v3.py`, writes the cluster-robust interval, the permutation p value and the leave-one-out table to the same directory.

Table B1 reports the full robustness table, including the Europe-only specification that is omitted from Table 4.

Table B1. Full robustness table

| Specification | Records | Parameters | Coefficient | Robust standard error | p value | Change per year, per cent | R squared |
|---|---|---|---|---|---|---|---|
| Year only | 16 | 2 | -0.0649 | 0.0299 | 0.030 | -6.3 | 0.167 |
| Year and level | 16 | 3 | -0.0443 | 0.0400 | 0.273 | -4.3 | 0.253 |
| Year, level and region | 16 | 6 | -0.1245 | 0.0388 | 0.001 | -11.7 | 0.650 |
| Weighted by inverse range squared | 16 | 3 | -0.0452 | 0.0411 | 0.271 | -4.4 | 0.137 |
| Top-down outlier removed | 15 | 3 | -0.0358 | 0.0415 | 0.388 | -3.5 | 0.262 |
| Pack level only | 13 | 2 | -0.0881 | 0.0296 | 0.003 | -8.4 | 0.277 |
| From 2015 onward | 15 | 3 | -0.0216 | 0.0498 | 0.665 | -2.1 | 0.191 |
| 2024 record excluded | 15 | 3 | -0.0660 | 0.0323 | 0.041 | -6.4 | 0.383 |
| Theil-Sen | 16 | 2 | -0.0720 | not applicable | not applicable | -6.9 | not applicable |
| Median regression | 16 | 2 | -0.1079 | 0.0537 | 0.064 | -10.2 | not applicable |

Note: the standard errors for the weighted, outlier-removed, pack-only, post-2015 and 2024-excluded specifications are taken from the same HC1 estimator as the main table. The Theil-Sen interval is minus 0.1431 to 0.0355. The median regression interval is minus 0.2232 to 0.0073. A Europe-only specification is not reported because five records cannot support three parameters.
