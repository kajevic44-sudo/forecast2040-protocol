# P10 and P02, decision memo, 5 December 2026

## P10, ownership layers and the capital cycle

State. The manuscript is rebuilt after the calendar year correction. It runs to 34 pages with six tables and two figures. The point estimates are unchanged: 123 pairs, correlation minus 0.303589, slope minus 1.020070. The inference moved once the HAC estimator and the block bootstrap were also put on calendar years rather than rows, because the credit ratio is missing for 1914 to 1926 and 1944 to 1949: the HAC t is minus 3.249054 with a p value of 0.001158, and the bootstrap interval is minus 0.397723 to 0.101080 with 86.32 percent of resamples below zero. The war exclusion now reads plus 0.033237 on 108 pairs and 0.004308 on 118 pairs, against the withdrawn minus 0.095086 that came from a row shift across the war gap.

Verdict. Not a journal submission now, and not because of the code. The paper's positive result exists only in the period 1914 to 1948, which is a period of hyperinflation, war finance and reconstruction, and the honest reading is that the capital cycle is not identifiable outside those shocks in this series. What remains is a negative replication with one country, 123 overlapping pairs and an effective sample of about 25. A referee at a finance journal will say that the capital cycle literature already knows the relation is unstable, and a referee at an economic history journal will ask for a second country.

What it is good for. Two things that a dissertation can carry and a journal cannot. First, the dated register of 63 ownership events in German industry between 1937 and 2026, which does not exist elsewhere in machine readable form. Second, the demonstration that the relation disappears exactly when control consolidates, which supports the dissertation's argument that ownership sets the horizon over which capacity is defended. Both belong in the ownership chapter.

The only route to a journal would be to extend the test to the United States, the United Kingdom and France from the same JST database, which turns one country into a four country panel and makes the disappearance a comparative finding rather than a local curiosity. That is a new paper of about three weeks, not a revision of this one. Decision: keep P10 as a dissertation chapter, revisit the four country extension only if a third submission is needed before the defence.

## P02, data vintage in battery life cycle assessment

State. 2,395 words, eight pages, six sources, no data file, no code, no formulas, no appendix, no robustness section. It is an argument, and a good one, but it is not a research paper. A desk editor at any of the target journals would return it without review on length and evidence alone.

The idea is worth the rebuild. The comparison of the 2017 and 2019 IVL editions, 150 to 200 against 61 to 106 kg CO2 equivalent per kWh, is a clean natural experiment on how fast an impact estimate moves, and no paper in the source set treats vintage as a state variable. That is a publishable contribution if it is quantified.

What a professional version needs.

1. A model, not a table. A vintage indexed distribution of impact per kWh, with a within vintage and a between vintage component, a Monte Carlo that samples both, and a decomposition of total variance into the two parts. The central quantity is the share of total uncertainty that a single vintage Monte Carlo omits, and it should be reported as a number with an interval.
2. A case. One pack, one chemistry, one factory and one reporting year, carried through the 2017, 2019 and 2024 vintages, with the payback of an electric vehicle against a petrol car computed on each vintage. The point is that the payback moves by months when the vintage moves, while the engineering does not change at all.
3. Formulas in the paper. The two component variance, the mixture distribution, the vintage adjustment factor, and the payback identity.
4. Sources. Between 35 and 45, including the JRC reports, IVL editions, Fraunhofer ISI, IEA, ICCT, Argonne GREET, ecoinvent documentation, the EU regulation and the academic LCA reviews. Every number with an access date.
5. Robustness. Uniform against triangular shapes, endpoint pairing, exclusion of the opaque 146 kg case, pack level against cell level, and a sensitivity to the grid carbon intensity.
6. Code and data. One Python script that reproduces every table, a CSV of the extracted source values, a README, and a GitHub link in the data availability statement.

Target. Journal of Cleaner Production as the primary, Environmental Research Letters as the stretch, Energy Policy as the fallback. All three publish vintage and uncertainty work, and all three will expect the Monte Carlo and the case.

Time. The model and the results are one working session. The manuscript at 6,500 words with 40 references is two more. It is the only paper in the programme that covers the battery leg, so it is worth doing properly rather than sending the note.

## Order of work

1. P02 model and results, with the numbers fixed in data/model.
2. P02 manuscript, references, appendix, build.
3. P02 internal review against the same checklist used for P01 and P05.
4. Submission, with the Zenodo version and the SSRN preprint if the target allows it.
5. P10 remains a chapter, and its numbers enter the dissertation ownership chapter.
