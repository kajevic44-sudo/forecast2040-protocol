#!/usr/bin/env python3
"""Build the cleaned P10 ownership register.

The source file data/reference/oem_history.csv is replaced by a version with
English descriptions and explicit coding columns. The script writes three
files:

  data/reference/oem_history.csv            all 63 rows
  data/reference/oem_history_ownership.csv  38 ownership events
  data/reference/oem_history_context.csv    25 context or duplicate rows

It also writes docs/P10_REGISTER_TABLE.md, a Markdown table of the 38
ownership events for the paper appendix.
"""

from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "reference"
DOCS = ROOT / "docs"

FIELDS = [
    "id",
    "year",
    "target",
    "event",
    "event_type",
    "ownership_event",
    "seller",
    "buyer",
    "country",
    "layer",
    "instrument",
    "stake_pct",
    "value_eur_m",
    "source",
    "source_url",
    "access_date",
    "confidence",
    "notes",
]

ACCESS = "2026-12-08"
VW_HISTORY = "https://www.volkswagen-group.com/en/company/history-15562"
AUDI_HISTORY = "https://www.audi.com/en/company/history.html"
LAMBO_HISTORY = "https://www.lamborghini.com/en-en/history"
VW_CHINA = "https://www.volkswagen-group.com/en/company/china-15572"
PORSCHE_SE = "https://www.porsche-se.com/en/company/history/"
MERCEDES_HISTORY = "https://www.mercedes-benz.com/en/company/history/"
STELLANTIS_HISTORY = "https://www.stellantis.com/en/company/history"
HYUNDAI_HISTORY = "https://www.hyundai.com/worldwide/en/company/history"
NISSAN_RELEASES = "https://global.nissannews.com/en/releases/"
JST = "https://www.macrohistory.net/database/"
KBA = "https://www.kba.de/EN/Home/home_node.html"
ACEA = "https://www.acea.auto/"
EPA = "https://www.epa.gov/"

# id, year, target, event, event_type, ownership_event, seller, buyer,
# country, layer, instrument, stake_pct, value_eur_m, source, source_url,
# confidence, notes
RECORDS = [
    (1, 1937, "Volkswagen", "German state founds Volkswagen in Wolfsburg", "founding", 1, "", "German state", "DE", "state", "common_share", 100, "", "Volkswagen Group, history", VW_HISTORY, "high", "Founded under the National Socialist state; ownership transferred after 1945."),
    (2, 1945, "Volkswagen", "British military government takes control of the Wolfsburg plant", "control_transfer", 1, "German state", "British military government", "DE", "state", "control", 100, "", "Volkswagen Group, history", VW_HISTORY, "high", "Production for reparations."),
    (3, 1949, "Volkswagen", "Plant transferred to Lower Saxony and the federal state", "nationalisation", 1, "British military government", "Lower Saxony and federal state", "DE", "state", "common_share", 100, "", "Volkswagen Group, history", VW_HISTORY, "high", "Foundation of the postwar ownership structure."),
    (4, 1960, "Volkswagen", "IPO and Volkswagen Law; the state retains a blocking minority", "privatisation", 1, "German state", "Public shareholders and Lower Saxony", "DE", "mixed", "blocking_minority", 60, "", "Volkswagen Group, history; Volkswagen Law 1960", VW_HISTORY, "high", "Lower Saxony retained 20 percent of votes; the law entrenched the blocking minority."),
    (5, 1965, "Auto Union", "Volkswagen buys 50.3 percent of Auto Union from Daimler-Benz", "acquisition", 1, "Daimler-Benz", "Volkswagen", "DE", "strategic", "common_share", 50.3, "", "Volkswagen Group, history of Audi", AUDI_HISTORY, "high", "First step toward Audi."),
    (6, 1966, "Auto Union", "Volkswagen buys the remaining Auto Union shares", "acquisition", 1, "Daimler-Benz", "Volkswagen", "DE", "strategic", "common_share", 100, "", "Volkswagen Group, history of Audi", AUDI_HISTORY, "high", ""),
    (7, 1969, "Audi NSU", "Auto Union and NSU merge into Audi NSU Auto Union", "merger", 1, "Auto Union and NSU", "Audi NSU Auto Union", "DE", "strategic", "common_share", 100, "", "Volkswagen Group, history of Audi", AUDI_HISTORY, "high", ""),
    (8, 1972, "Audi", "Audi 80 launched", "model_launch", 0, "", "", "DE", "none", "none", "", "", "Audi, history", AUDI_HISTORY, "high", "Context event."),
    (9, 1973, "Auto industry", "First oil shock", "crisis", 0, "", "", "GLOBAL", "none", "none", "", "", "JST Macrohistory Database; oil price history", JST, "high", "Context event."),
    (10, 1980, "Audi", "Quattro launched", "model_launch", 0, "", "", "DE", "none", "none", "", "", "Audi, history", AUDI_HISTORY, "high", "Context event."),
    (11, 1984, "SAIC Volkswagen", "First Chinese joint venture in Shanghai", "joint_venture", 1, "", "SAIC and Volkswagen", "CN", "mixed", "jv_contract", 50, "", "Volkswagen Group China, history", VW_CHINA, "high", "50/50 joint venture."),
    (12, 1985, "Audi", "Audi AG established as a separate brand", "restructuring", 0, "", "", "DE", "none", "none", "", "", "Audi, history", AUDI_HISTORY, "high", "Context event."),
    (13, 1987, "Lamborghini", "Chrysler buys Lamborghini", "acquisition", 1, "Nuova Automobili Lamborghini", "Chrysler", "IT", "strategic", "common_share", 100, "", "Lamborghini, history", LAMBO_HISTORY, "high", ""),
    (14, 1991, "FAW-Volkswagen", "Second Chinese joint venture in Changchun", "joint_venture", 1, "", "FAW and Volkswagen", "CN", "mixed", "jv_contract", 50, "", "Volkswagen Group China, history", VW_CHINA, "high", "50/50 joint venture."),
    (15, 1994, "China", "Automotive industry policy: 50/50 rule for foreign assemblers", "regulation", 0, "", "", "CN", "none", "none", "", "", "China automotive industry policy 1994", "https://www.gov.cn/", "high", "Context event."),
    (16, 1994, "Lamborghini", "Megatech buys Lamborghini from Chrysler", "acquisition", 1, "Chrysler", "Megatech", "IT", "strategic", "common_share", 100, "", "Lamborghini, history", LAMBO_HISTORY, "high", ""),
    (17, 1998, "Lamborghini", "Audi buys Lamborghini from Megatech", "acquisition", 1, "Megatech", "Audi", "IT", "strategic", "common_share", 100, "", "Lamborghini, history", LAMBO_HISTORY, "high", ""),
    (18, 1998, "Bentley", "Volkswagen buys Bentley from Vickers", "acquisition", 1, "Vickers", "Volkswagen", "GB", "strategic", "common_share", 100, "", "Volkswagen Group, history", VW_HISTORY, "high", "BMW retained the Rolls-Royce name."),
    (19, 1998, "Kia", "Hyundai buys a controlling stake in Kia after bankruptcy", "acquisition", 1, "Kia creditors", "Hyundai", "KR", "strategic", "common_share", 51, "", "Hyundai, history", HYUNDAI_HISTORY, "high", ""),
    (20, 1999, "Renault Nissan", "Renault-Nissan alliance; Renault takes 43.4 percent of Nissan", "joint_venture", 1, "", "Renault and Nissan", "FR/JP", "strategic", "cross_shareholding", 43.4, "", "Nissan, press release, 1999", NISSAN_RELEASES, "high", ""),
    (21, 2002, "Volkswagen", "Transparent factory opened in Dresden", "plant_open", 0, "", "", "DE", "none", "none", "", "", "Volkswagen Group, history", VW_HISTORY, "high", "Context event."),
    (22, 2005, "Porsche", "Porsche begins acquiring Volkswagen, reaches 18.65 percent", "minority_stake", 1, "Market", "Porsche", "DE", "family", "common_share", 18.65, "", "Porsche SE, history", PORSCHE_SE, "high", ""),
    (23, 2007, "DaimlerChrysler", "DaimlerChrysler broken up; Chrysler sold to Cerberus", "divestment", 1, "DaimlerChrysler", "Cerberus", "US", "institutional", "common_share", 80.1, "", "Daimler, history", MERCEDES_HISTORY, "high", ""),
    (24, 2008, "Porsche", "Porsche raises its Volkswagen stake to 74 percent", "acquisition", 1, "Market", "Porsche", "DE", "family", "pyramid", 74, "", "Porsche SE, history", PORSCHE_SE, "high", "Porsche SE, controlled by the Porsche and Piech families, holds the Volkswagen stake; options and cash-settled instruments contributed."),
    (25, 2008, "Global industry", "Financial crisis and state aid", "crisis", 0, "", "", "GLOBAL", "none", "none", "", "", "JST Macrohistory Database", JST, "high", "Context event."),
    (26, 2009, "General Motors", "GM bankruptcy; the US Treasury holds 60.8 percent", "bankruptcy", 1, "GM shareholders", "US Treasury", "US", "state", "common_share", 60.8, "", "US Treasury; GM, history", "https://www.gm.com/heritage", "high", ""),
    (27, 2009, "Chrysler", "Chrysler bankruptcy; Fiat takes 20 percent", "bankruptcy", 1, "Chrysler", "Fiat and US Treasury", "US", "mixed", "common_share", 20, "", "US Treasury; Chrysler, history", STELLANTIS_HISTORY, "high", ""),
    (28, 2009, "Opel", "Magna and Sberbank agree to buy Opel; GM backs out", "acquisition_attempt", 1, "General Motors", "Magna and Sberbank", "DE", "strategic", "common_share", 55, "", "German press, 2009", "https://www.spiegel.de/", "medium", "Not completed; included as a failed ownership event."),
    (29, 2009, "Germany", "Scrappage premium of 2,500 euro per vehicle", "regulation", 0, "", "", "DE", "none", "none", "", "", "KBA, scrappage programme", KBA, "high", "Context event."),
    (30, 2009, "Porsche", "Volkswagen agrees to integrate Porsche AG", "acquisition", 1, "Porsche SE", "Volkswagen", "DE", "strategic", "common_share", 100, "", "Volkswagen Group, press release, 2009", VW_HISTORY, "high", "Completed in 2012."),
    (31, 2010, "Volvo", "Geely buys Volvo Cars from Ford", "acquisition", 1, "Ford", "Geely", "CN/SE", "foreign_state", "common_share", 100, "", "Volvo Cars, press release, 2010", "https://www.media.volvocars.com/global/en-gb/media/pressreleases", "high", "Geely is private but state-linked; coded as foreign_state with a note."),
    (32, 2010, "NUMMI", "NUMMI plant closed", "plant_close", 0, "", "", "US", "none", "none", "", "", "Toyota, press release, 2010", "https://global.toyota/en/", "high", "Context event."),
    (33, 2014, "Fiat Chrysler", "Fiat buys the remaining Chrysler shares; FCA formed", "acquisition", 1, "US Treasury and UAW trust", "Fiat", "IT/US", "strategic", "common_share", 100, "", "Stellantis, history", STELLANTIS_HISTORY, "high", ""),
    (34, 2015, "Volkswagen", "Diesel emissions scandal", "crisis", 0, "", "", "DE/US", "none", "none", "", "", "EPA, notice of violation, 2015", EPA, "high", "Context event."),
    (35, 2015, "Suzuki", "Suzuki ends its alliance with Volkswagen", "divestment", 1, "Volkswagen", "Suzuki", "JP", "strategic", "cross_shareholding", 19.9, "", "Suzuki, press release, 2015", "https://www.globalsuzuki.com/corporate/history/", "high", ""),
    (36, 2017, "Opel", "PSA buys Opel and Vauxhall from GM", "acquisition", 1, "General Motors", "PSA", "DE/FR", "strategic", "common_share", 100, "", "PSA, press release, 2017", STELLANTIS_HISTORY, "high", ""),
    (37, 2018, "Lamborghini", "Urus launched", "model_launch", 0, "", "", "IT", "none", "none", "", "", "Lamborghini, history", LAMBO_HISTORY, "high", "Context event."),
    (38, 2018, "Renault Nissan", "Ghosn arrest; alliance crisis", "crisis", 0, "", "", "FR/JP", "none", "none", "", "", "Reuters, 2018", "https://www.reuters.com/", "high", "Context event."),
    (39, 2019, "Volkswagen", "Zwickau plant converted to electric vehicles", "plant_open", 0, "", "", "DE", "none", "none", "", "", "Volkswagen Group, press release, 2019", VW_HISTORY, "high", "Context event."),
    (40, 2020, "Global industry", "COVID-19 pandemic and plant shutdowns", "crisis", 0, "", "", "GLOBAL", "none", "none", "", "", "ACEA, 2020", ACEA, "high", "Context event."),
    (41, 2020, "Cariad", "Cariad founded as Volkswagen's software unit", "restructuring", 0, "", "", "DE", "none", "none", "", "", "Volkswagen Group, press release, 2020", VW_HISTORY, "high", "Context event."),
    (42, 2021, "Stellantis", "PSA and FCA merge into Stellantis", "merger", 1, "PSA and FCA", "Stellantis", "FR/IT/US", "mixed", "common_share", 100, "", "Stellantis, press release, 2021", STELLANTIS_HISTORY, "high", ""),
    (43, 2021, "Nissan", "Nissan closes its Barcelona plant", "plant_close", 0, "", "", "ES", "none", "none", "", "", "Nissan, press release, 2021", NISSAN_RELEASES, "high", "Context event."),
    (44, 2022, "Porsche", "Porsche AG IPO; 12.5 percent free float", "ipo", 1, "Porsche SE", "Public shareholders", "DE", "family", "pyramid", 12.5, "", "Porsche, press release, 2022", "https://newsroom.porsche.com/en/2022/company/porsche-ag-initial-public-offering-p911-frankfurt-stock-exchange-29830.html", "high", "Porsche SE retained 75 percent plus one ordinary share and controls the company through the holding."),
    (45, 2022, "Global industry", "Supply chain and energy crisis", "crisis", 0, "", "", "GLOBAL", "none", "none", "", "", "ACEA, 2022", ACEA, "high", "Context event."),
    (46, 2023, "Renault Nissan", "Renault reduces its Nissan stake from 43.4 to 15 percent", "divestment", 1, "Renault", "Nissan and a French trust", "FR/JP", "strategic", "common_share", 15, "", "Nissan, press release, 26 July 2023", "https://global.nissannews.com/en/releases/230726-00-e", "high", ""),
    (47, 2023, "XPeng", "Volkswagen buys 4.99 percent of XPeng for about USD 700 million", "minority_stake", 1, "XPeng", "Volkswagen", "CN", "strategic", "common_share", 4.99, 640, "Volkswagen Group, press release, 26 July 2023", "https://www.volkswagen-group.com/en/press-releases/more-e-models-for-fast-growing-e-mobility-market-in-china-vw-brand-and-audi-agree-strategic-cooperations-with-local-automakers-17497", "high", "USD 700 million converted at about 0.914 EUR/USD."),
    (48, 2023, "BYD", "BYD announces a plant in Szeged, Hungary", "plant_open", 0, "", "", "HU", "none", "none", "", "", "BYD, press release, 2023", "https://www.bydglobal.com/", "high", "Context event."),
    (49, 2023, "CATL", "CATL announces a 100 GWh plant in Debrecen", "plant_open", 0, "", "", "HU", "none", "none", "", "", "CATL, press release, 2023", "https://www.catl.com/en/", "high", "Context event."),
    (50, 2024, "European Union", "Tariffs on Chinese electric vehicles", "regulation", 0, "", "", "EU", "none", "none", "", "", "European Commission, 2024", "https://ec.europa.eu/commission/presscorner/", "high", "Context event."),
    (51, 2024, "Ebro", "Chery and Ebro form a joint venture in Barcelona; Ebro 60, Chery 40", "joint_venture", 1, "", "Ebro and Chery", "ES", "mixed", "jv_contract", 40, 150, "Invest in Spain, 2026", "https://www.investinspain.org/en/noticias-main/2026/ebro", "high", "Production started at the former Nissan plant."),
    (52, 2024, "Leapmotor", "Stellantis begins Leapmotor production in Tychy", "joint_venture", 1, "", "Stellantis and Leapmotor", "PL", "mixed", "jv_contract", 20, "", "Reuters, 17 June 2024", "https://www.reuters.com/business/autos-transportation/chinas-leapmotor-started-ev-production-stellantis-polish-plant-jefferies-says-2024-06-17/", "high", "Stellantis holds about 20 percent of Leapmotor and 51 percent of Leapmotor International."),
    (53, 2024, "Volkswagen", "Volkswagen announces German plant closures", "plant_close", 0, "", "", "DE", "none", "none", "", "", "Volkswagen Group, press release, 2024", VW_HISTORY, "high", "Context event."),
    (54, 2025, "Audi", "Audi closes its Brussels plant", "plant_close", 0, "", "", "BE", "none", "none", "", "", "Audi, press release, 2025", AUDI_HISTORY, "high", "Context event."),
    (55, 2025, "Volkswagen", "Volkswagen ends production in Dresden", "plant_close", 0, "", "", "DE", "none", "none", "", "", "Volkswagen Group, press release, 2025", VW_HISTORY, "high", "Context event."),
    (56, 2026, "BYD", "BYD starts production in Szeged", "plant_open", 0, "", "", "HU", "none", "none", "", "", "Reuters, 9 June 2026", "https://www.reuters.com/", "medium", "Context event."),
    (57, 2025, "Italdesign", "Audi and UST agree on a UST majority stake; Lamborghini retains a stake", "divestment", 1, "Audi and Lamborghini", "UST", "IT", "strategic", "common_share", 90, "", "PR Newswire, 11 December 2025", "https://www.prnewswire.com/de/pressemitteilungen/audi-group-and-ust-form-strategic-partnership-ust-acquires-majority-stake-in-italdesign-302638334.html", "high", "Closed 31 August 2026."),
    (58, 2026, "IAV", "Accenture agrees to buy 70 percent of IAV; Volkswagen retains 30", "divestment", 1, "Volkswagen", "Accenture", "DE", "strategic", "common_share", 70, "", "Accenture, press release, 30 November 2026", "https://newsroom.accenture.com/news/2026/volkswagen-group-and-accenture-to-form-ai-driven-engineering-joint-venture", "high", "Announced 30 November 2026."),
    (59, 2026, "Everllence", "Volkswagen sells 51 percent of Everllence to Bain Capital", "divestment", 1, "Volkswagen", "Bain Capital", "DE", "institutional", "common_share", 51, 7400, "Volkswagen Group, press release, 24 June 2026", "https://www.volkswagen-group.com/en/press-releases/key-step-towards-streamlining-investment-portfolio-volkswagen-group-enters-into-exclusive-arrangement-with-bain-capital-for-sale-of-majority-stake-in-everllence-20491", "high", "About EUR 7.4 billion for 51 percent."),
    (60, 2026, "Bugatti Rimac", "Porsche completes the sale of its Bugatti Rimac and Rimac Group stakes", "divestment", 1, "Porsche", "Rimac and a consortium", "DE/HR", "strategic", "common_share", 45, 1000, "Porsche, press release, 9 September 2026", "https://newsroom.porsche.com/en/2026/company/porsche-completes-sale-of-bugatti-rimac-43231.html", "high", "Proceeds of about EUR 1 billion."),
    (61, 2023, "XPeng", "Valuation detail for the XPeng minority stake", "minority_stake", 0, "XPeng", "Volkswagen", "CN", "strategic", "common_share", 4.99, 640, "CNBC, 26 July 2023", "https://www.cnbc.com/2023/07/26/volkswagen-xpeng-to-develop-two-new-evs-for-china.html", "high", "Duplicate of event 47; retained for the USD valuation."),
    (62, 2023, "Leapmotor", "Stellantis invests EUR 1.5 billion for about 20 percent of Leapmotor", "minority_stake", 1, "Leapmotor", "Stellantis", "CN", "strategic", "common_share", 20, 1500, "Stellantis, press release, 26 October 2023", "https://www.stellantis.com/en/news/press-releases/2023/october/stellantis-to-become-a-strategic-shareholder-of-leapmotor-with-1-5-billion-investment-and-bolster-leapmotor-s-global-electric-vehicle-business", "high", ""),
    (63, 2020, "Volkswagen Anhui", "Volkswagen raises its JAC joint venture stake to 75 percent", "acquisition", 1, "JAC Motors", "Volkswagen", "CN", "mixed", "common_share", 75, 1000, "Volkswagen Group, press release, 2020", "https://www.volkswagen-group.com/en/press-releases/volkswagen-intensifies-e-mobility-activities-in-china-16684", "high", "JAC retains 25 percent."),
]


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    backup = OUT / "oem_history_v1.csv"
    current = OUT / "oem_history.csv"
    if current.exists() and not backup.exists():
        backup.write_bytes(current.read_bytes())

    rows = []
    for rec in RECORDS:
        row = dict(zip(FIELDS, rec))
        row["access_date"] = ACCESS
        rows.append(row)

    with current.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)

    own = [r for r in rows if r["ownership_event"] == 1]
    ctx = [r for r in rows if r["ownership_event"] == 0]
    for name, subset in (
        ("oem_history_ownership.csv", own),
        ("oem_history_context.csv", ctx),
    ):
        with (OUT / name).open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(subset)

    short = {
        1: "State founding",
        2: "British military control",
        3: "Transfer to Lower Saxony and the federal state",
        4: "IPO and Volkswagen Law",
        5: "VW buys 50.3 percent of Auto Union",
        6: "VW buys the remaining Auto Union",
        7: "Auto Union and NSU merge",
        11: "SAIC Volkswagen joint venture",
        13: "Chrysler buys Lamborghini",
        14: "FAW Volkswagen joint venture",
        16: "Megatech buys Lamborghini",
        17: "Audi buys Lamborghini",
        18: "VW buys Bentley",
        19: "Hyundai buys Kia",
        20: "Renault-Nissan alliance",
        22: "Porsche begins buying VW",
        23: "DaimlerChrysler breakup",
        24: "Porsche raises its VW stake to 74 percent",
        26: "GM bankruptcy, US Treasury 60.8 percent",
        27: "Chrysler bankruptcy, Fiat 20 percent",
        28: "Magna and Sberbank attempt to buy Opel",
        30: "VW integrates Porsche AG",
        31: "Geely buys Volvo",
        33: "Fiat buys the remaining Chrysler",
        35: "Suzuki ends its VW alliance",
        36: "PSA buys Opel and Vauxhall",
        42: "PSA and FCA merge into Stellantis",
        44: "Porsche AG IPO",
        46: "Renault cuts its Nissan stake to 15 percent",
        47: "VW buys 4.99 percent of XPeng",
        51: "Ebro and Chery joint venture",
        52: "Stellantis begins Leapmotor production in Tychy",
        57: "UST buys a majority of Italdesign",
        58: "Accenture buys 70 percent of IAV",
        59: "Bain buys 51 percent of Everllence",
        60: "Porsche sells its Bugatti Rimac stake",
        62: "Stellantis buys 20 percent of Leapmotor",
        63: "VW raises its JAC stake to 75 percent",
    }
    lines = [
        '<table class="register">',
        '<colgroup>',
        '<col style="width: 7%" />',
        '<col style="width: 18%" />',
        '<col style="width: 33%" />',
        '<col style="width: 13%" />',
        '<col style="width: 19%" />',
        '<col style="width: 10%" />',
        '</colgroup>',
        '<thead>',
        '<tr><th>Year</th><th>Target</th><th>Event</th><th>Layer</th><th>Instrument</th><th>Stake</th></tr>',
        '</thead>',
        '<tbody>',
    ]
    layer_label = {"foreign_state": "foreign state"}
    instrument_label = {
        "common_share": "common share",
        "cross_shareholding": "cross shareholding",
        "blocking_minority": "blocking minority",
        "jv_contract": "joint venture contract",
    }
    for r in sorted(own, key=lambda x: (x["year"], x["id"])):
        stake = f"{r['stake_pct']}%" if r["stake_pct"] != "" else ""
        lines.append(
            "<tr><td>{year}</td><td>{target}</td><td>{event}</td><td>{layer}</td><td>{instrument}</td><td>{stake}</td></tr>".format(
                year=r["year"],
                target=r["target"],
                event=short.get(r["id"], r["event"]),
                layer=layer_label.get(r["layer"], r["layer"]),
                instrument=instrument_label.get(r["instrument"], r["instrument"]),
                stake=stake,
            )
        )
    lines.append("</tbody>")
    lines.append("</table>")
    (DOCS / "P10_REGISTER_TABLE.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"all rows: {len(rows)}")
    print(f"ownership events: {len(own)}")
    print(f"context rows: {len(ctx)}")
    from collections import Counter

    print("layer counts:", dict(Counter(r["layer"] for r in own)))
    print("event type counts:", dict(Counter(r["event_type"] for r in own)))


if __name__ == "__main__":
    main()
