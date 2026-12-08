# Ownership: families, states and strategic holders

## The register is the authority

This note describes the coding logic behind the dated ownership register that accompanies the paper. The register itself is the authority. The full file is `data/reference/oem_history.csv`, with 63 rows: 38 ownership events and 25 context or duplicate rows. The ownership subset is `data/reference/oem_history_ownership.csv` and the context subset is `data/reference/oem_history_context.csv`. Every number in the paper comes from those files or from the source named in the row.

The register is built at the level of the event, not the company-year. An event enters if it changes ultimate control or the identity of a holder with at least 5 percent of votes, or if it creates, nationalises, privatises, merges, bankrupts or dissolves a company whose ownership structure is part of the German industry record. Model launches, plant openings and closures, regulation and crises enter the context file and are not counted as ownership events.

## Six layers

The layer is the type of the ultimate holder, not the immediate vehicle. A family holding that controls through a pyramid is coded as family. A state-owned fund that invests through a subsidiary is coded as state.

| Layer | Definition | Typical control instrument |
|---|---|---|
| State | A national, regional or municipal government, or a fund that it controls | Common shares, blocking minority, direct control |
| Family | A family or its holding company, including a foundation | Common shares, dual class shares, pyramid |
| Strategic | An industrial company or a joint venture partner | Common shares, cross-shareholding, joint venture contract |
| Mixed | A joint venture or a company with more than one controlling holder | Joint venture contract, blocking minority |
| Institutional | An asset manager, pension fund, insurer or private equity fund | Common shares, usually without a control instrument |
| Foreign state | A sovereign fund or a state-linked investor from outside Germany | Common shares, sometimes a board seat |

The register has 4 state events, 3 family events, 20 strategic events, 8 mixed events, 2 institutional events and 1 foreign state event. The event types are 13 acquisitions, 7 divestments, 5 joint ventures, 3 minority stakes, 2 mergers, 2 bankruptcies and one each of founding, control transfer, nationalisation, privatisation, initial public offering and failed acquisition.

## Control instruments

The instrument is the mechanism that carries control, not the size of the cash flow stake. Five instruments appear in the register.

1. Common shares, where control follows the voting share.
2. A blocking minority, where a stake below 50 percent carries a veto over major decisions.
3. A dual class share structure, where one class carries more votes than the other.
4. A pyramid, where control runs through a chain of holding companies.
5. A joint venture contract, where control is allocated by agreement rather than by equity alone.

The distribution is uneven. Of the 4 state events, 1 uses a control instrument: the British military control of 1945. Of the 3 family events, 2 use a pyramid: the Porsche and Piech families control Volkswagen and Porsche AG through Porsche SE. Of the 8 mixed events, 5 use a control instrument: the 1960 blocking minority and four joint venture contracts. Of the 20 strategic events, 2 use a cross-shareholding. Of the 2 institutional events, none uses a control instrument.

## The Volkswagen concentration

At 31 December 2025, the voting rights at Volkswagen AG are held by Porsche SE (53.3 percent), Lower Saxony (20.0 percent), Qatar (17.0 percent) and the free float (9.7 percent). The Herfindahl index is 0.362398 and the effective number of owners is 2.76. The number is descriptive. It establishes that the marginal holder at Volkswagen is not a portfolio investor, and that a fall in the share price cannot by itself change control.

## Three channels into the model

Ownership enters the analysis through three measurable channels.

1. Investment horizon. A family or state holder with a blocking minority delays closure. The test is the time from first loss to plant closure, by ownership type, across the cases in the register.
2. Cost of capital. A register dominated by index funds has a lower dispersion of beliefs and a higher sensitivity to reported earnings. The test is the earnings announcement reaction by ownership concentration.
3. Political protection. A state stake converts a closure into an election issue. The test is the probability of closure in the two years before and after a regional election, controlling for plant age and capacity utilisation.

The paper uses the first and third channels as interpretation. It does not estimate them, because the register is a dating device, not a panel of plant-level outcomes.

## Boundaries

The register is a purposive sample, not a census. It covers the events that changed control in the companies that define the German industry record, and it includes international comparators where they involve a German firm or a direct rival. It does not cover every German company, every minority stake below 5 percent, or every family holding that never crossed a disclosure threshold. The coverage is biased toward large, visible events, which is acceptable for dating layers but not for counting all ownership changes in the economy.

Each row carries fourteen fields: target, year, event type, seller, buyer, country, layer, instrument, stake, value, source, source URL, access date and confidence flag. The year is the year of the event, not the year of the source. The value is the disclosed transaction value in millions of euro. The confidence flag is high, medium or low. A secondary source is used only when the primary source is not public, in which case the flag is medium or low.

The source access date for the register is 8 December 2026. The Volkswagen voting data are from the Volkswagen Group Annual Report 2025, shareholder structure, accessed 24 November 2026. The full source list, with URLs and access dates, is in the CSV.
