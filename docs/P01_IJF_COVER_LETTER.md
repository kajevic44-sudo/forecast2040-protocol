# Cover letter

International Journal of Forecasting
Editorial Office

11 December 2026

Dear Editors,

I submit for your consideration the manuscript "The benchmark is hard to beat on this panel: a time-stamped protocol with a machine-checked split for long-horizon car demand".

The paper asks a question that belongs to this journal rather than to the field of its application. When a forecast comparison produces a winner, is that winner a property of the models or of the sample on which the comparison was run? The paper answers it by fixing the entire protocol before the evaluation, sending the protocol file to an RFC 3161 timestamp authority so that the date does not depend on the author, and then repeating the exercise on seventeen European car markets rather than one.

The result is a negative one, stated plainly. The naive benchmark wins at every horizon, no candidate is significantly better after Holm correction, and three are significantly worse. A single-market comparison that had produced an 18.5 percent gain turns into a 5.3 percent loss on the panel. A Monte Carlo study shows why the conventional test is misleading in this setting: with a common annual shock, a test clustered only by country rejects a true null in 16 percent of samples, while two-way clustering by country and year holds size near 5 percent. Split conformal intervals, calibrated by horizon, restore coverage, and the resulting 2040 corridor is four times wider than the one the single-market version reported.

Three features may be of interest to your readers. The protocol is public and timestamped, so a reader can check that the selection rule preceded the results. The inference is two-way clustered, which is the correct correction for a panel of markets observed in the same years and is rarely applied in applied forecasting papers. And the information split is proved in Lean 4: the module shows that the forecast and the scale at an origin depend only on data up to that origin, so the evaluation cannot leak future information by construction.

For full disclosure: the manuscript was submitted to Technological Forecasting and Social Change in November 2026 and returned on 10 December without external review. The associate editor's assessment was that the contribution is statistical and procedural rather than about the diffusion of technology, and that the work would be better suited to a journal specialising in forecasting methodology. I have taken that as a statement about the correct outlet rather than about the quality of the work, and I have revised the introduction so that the paper states from the first page what it teaches about forecasting practice. No referee reports were produced at the previous journal.

Two deviations from the protocol were adopted after the first execution, the divergence rule and the ARIMA specification, and both are labelled post hoc in the manuscript rather than presented as pre-registered. The external timestamp covers the protocol file as frozen, not the analyses added afterwards, and the paper says so where the timestamp is described.

The manuscript is not under consideration elsewhere. A single-market version of the same protocol was circulated as a working paper in 2026; the present paper supersedes it, and the differences are described in Sections 6 and 8. Other papers from the same programme use different data and different methods and are disclosed in the submission system.

The replication package, the raw data, the code and the Lean module are public, and the manuscript is prepared for double anonymized review with author details confined to the title page.

Thank you for considering the work.

Yours sincerely,

Armin Kajevic
Independent researcher, Ingolstadt, Germany
armin.kajevic@outlook.de
ORCID 0009-0004-1241-8313
