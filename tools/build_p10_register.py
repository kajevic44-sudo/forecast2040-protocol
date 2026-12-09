#!/usr/bin/env python3
"""Build the cleaned P10 ownership register, version 3.2.

The source file data/reference/oem_history.csv is replaced by a version with
English descriptions and explicit coding columns. The script writes three
files:

  data/reference/oem_history.csv            all 65 rows
  data/reference/oem_history_ownership.csv  40 ownership and control events
  data/reference/oem_history_context.csv    25 context or duplicate rows

It also writes docs/P10_REGISTER_TABLE.md, the Markdown table of the 40
ownership and control events used in Appendix B of the paper.

Version 3.2 adds five fields: announcement_date, agreement_date,
completion_date, transaction_status and stake_type. The date fields are kept
separate because a signed transaction is not a completed one. The stake type
field separates an ownership stake from a statutory control right, and it
distinguishes a holding of common shares from economic exposure acquired
through cash-settled options.

Corrections relative to version 3.1:
  1937 Volkswagen  founded by the German Labour Front, not by the state
  1945 Volkswagen  British trusteeship, not a 100 percent share purchase
  1949 Volkswagen  trusteeship to the Federal Government, administration by
                   Lower Saxony; ownership left open
  1960 Volkswagen  60 percent private, 20 percent Federal Republic, 20 percent
                   Lower Saxony; statutory blocking minority recorded separately
  2008 Porsche     42.6 percent of common shares plus options for 31.5 percent,
                   or 74.1 percent economic exposure
  2009 Porsche AG  49.9 percent acquired on 7 December 2009
  2012 Porsche AG  remaining 50.1 percent acquired on 1 August 2012
  2010 Volvo       Geely is foreign private industrial capital, not state linked
  2025 to 2026     announcement, agreement and completion dates and status
                   recorded separately for Italdesign, IAV, Everllence,
                   Bugatti Rimac and the Rimac Group stake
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
    "stake_type",
    "value_eur_m",
    "announcement_date",
    "agreement_date",
    "completion_date",
    "transaction_status",
    "source",
    "source_url",
    "access_date",
    "confidence",
    "notes",
]

ACCESS = "2026-12-09"
VW_HISTORY = "https://www.volkswagen-group.com/en/history-15914"
VW_CHRONICLE_1937 = "https://www.volkswagen-group.com/en/volkswagen-chronicle-17351/1937-to-1945-founding-of-the-company-and-integration-into-the-war-economy-17354"
VW_CHRONICLE_1945 = "https://www.volkswagen-group.com/en/volkswagen-chronicle-17351/1945-to-1949-the-work-of-the-british-17355"
VW_CHRONICLE_1950 = "https://www.volkswagen-group.com/en/volkswagen-chronicle-17351/1950-to-1960-internationalisation-and-mass-production-in-the-era-of-germanys-economic-miracle-17356"
VW_LAW_MEMO = "https://europa.eu/rapid/press-release_MEMO-11-826_en.htm"
VW_SHARE_50 = "https://www.vwpress.co.uk/releases/1468"
AUDI_HISTORY = "https://www.audi.com/en/company/history.html"
LAMBO_HISTORY = "https://www.lamborghini.com/en-en/history"
VW_CHINA = "https://www.volkswagen-group.com/en/company/china-15572"
PORSCHE_SE = "https://www.porsche-se.com/en/company/history/"
PORSCHE_2008 = "https://www.porsche-se.com/en/media/press-releases/detail/porsche-heads-for-domination-agreement-1"
PORSCHE_2009 = "https://www.porsche-se.com/en/media/press-releases/detail/porsche-to-increase-sales-with-the-panamera-1"
PORSCHE_2012 = "https://www.porsche-se.com/en/media/press-releases/detail/porsche-se-and-volkswagen-ag-create-integrated-automotive-group-1"
PORSCHE_HISTORY = "https://www.volkswagen-group.com/en/the-history-of-the-brands-17668/the-history-of-porsche-17688"
VOLVO_2010 = "https://www.volvocars.com/intl/media/press-releases/8538DA2146FD0F60/"
MERCEDES_HISTORY = "https://www.mercedes-benz.com/en/company/history/"
STELLANTIS_HISTORY = "https://www.stellantis.com/en/company/history"
HYUNDAI_HISTORY = "https://www.hyundai.com/worldwide/en/company/history"
NISSAN_RELEASES = "https://global.nissannews.com/en/releases/"
JST = "https://www.macrohistory.net/database/"
KBA = "https://www.kba.de/EN/Home/home_node.html"
ACEA = "https://www.acea.auto/"
EPA = "https://www.epa.gov/"
AUDI_ITALDESIGN = "https://www.audi.com/en/media-releases/audi-group-forms-strategic-partnership-ust-acquires-majority-stake-in-italdesign-16938"
UST_ITALDESIGN = "https://www.ust.com/en/who-we-are/ust-newsroom/ust-and-italdesign-unite-design-engineering-and-ai-to-shape-the-future-of-mobility"
VW_IAV = "https://www.volkswagen-group.com/en/press-releases/volkswagen-group-and-accenture-to-form-ai-driven-engineering-joint-venture-20905"
EVERLLENCE_BAIN = "https://www.everllence.com/company/press-releases/details/2026/06/25/volkswagen-group-enters-into-exclusive-arrangement-with-bain-capital-for-sale-of-majority-stake-in-everllence"
VW_DEC_2026 = "https://www.volkswagen-group.com/en/press-releases/volkswagen-group-accelerates-implementation-of-future-plan-and-raises-forecast-for-2026-20906"
PORSCHE_RIMAC_SELL = "https://newsroom.porsche.com/en/2026/company/porsche-bugatti-rimac-stakes-42221.html"
PORSCHE_RIMAC_DONE = "https://newsroom.porsche.com/en/2026/company/porsche-completes-sale-of-bugatti-rimac-43231.html"


def rec(
    rid: int,
    year: int,
    target: str,
    event: str,
    event_type: str,
    ownership_event: int,
    seller: str = "",
    buyer: str = "",
    country: str = "",
    layer: str = "none",
    instrument: str = "none",
    stake_pct: object = "",
    stake_type: str = "",
    value_eur_m: object = "",
    announcement_date: str = "",
    agreement_date: str = "",
    completion_date: str = "",
    transaction_status: str = "completed",
    source: str = "",
    source_url: str = "",
    confidence: str = "high",
    notes: str = "",
) -> dict:
    return {
        "id": rid,
        "year": year,
        "target": target,
        "event": event,
        "event_type": event_type,
        "ownership_event": ownership_event,
        "seller": seller,
        "buyer": buyer,
        "country": country,
        "layer": layer,
        "instrument": instrument,
        "stake_pct": stake_pct,
        "stake_type": stake_type,
        "value_eur_m": value_eur_m,
        "announcement_date": announcement_date,
        "agreement_date": agreement_date,
        "completion_date": completion_date,
        "transaction_status": transaction_status,
        "source": source,
        "source_url": source_url,
        "access_date": ACCESS,
        "confidence": confidence,
        "notes": notes,
    }


RECORDS = [
    rec(1, 1937, "Volkswagen", "German Labour Front founds Volkswagenwerk as a subsidiary", "founding_subsidiary", 1, "", "Deutsche Arbeitsfront", "DE", "party", "common_share", 100, "common_shares", "", "", "", "1937-05-28", "completed", "Volkswagen Group, History; Volkswagen Chronicle, 1937 to 1945", VW_CHRONICLE_1937, "high", "Founded in Berlin on 28 May 1937 as Gesellschaft zur Vorbereitung des Deutschen Volkswagens mbH with capital of 480,000 Reichsmarks, of which the DAF asset management company held 380,000. Renamed Volkswagenwerk GmbH on 16 September 1938. The German Labour Front was a party organisation, not the German state."),
    rec(2, 1945, "Volkswagen", "British military government takes over Volkswagenwerk in trusteeship", "trusteeship", 1, "Deutsche Arbeitsfront", "British Military Government", "DE/GB", "state", "trusteeship", "", "administrative_control", "", "", "", "1945-06", "completed", "Volkswagen Chronicle, 1945 to 1949", VW_CHRONICLE_1945, "high", "Confiscated under Control Council Law No. 52 and administered in trusteeship from June 1945. No shares were purchased and no price was paid."),
    rec(3, 1949, "Volkswagen", "Trusteeship passes to the Federal Government and administration to Lower Saxony", "trusteeship_transfer", 1, "British Military Government", "Federal Government (trustee), administration by Lower Saxony", "DE/GB", "state", "trusteeship", "", "administrative_control", "", "", "", "1949-10-08", "completed", "Volkswagen Chronicle, 1945 to 1949", VW_CHRONICLE_1945, "high", "Protocol signed by Colonel Charles Radclyffe on 8 October 1949 under Ordinance 202. Ownership was left open until privatisation, so no shares changed hands."),
    rec(4, 1960, "Volkswagen", "Flotation: 60 percent private, 20 percent Federal Republic, 20 percent Lower Saxony", "privatisation", 1, "Federal Republic and Lower Saxony", "Public shareholders", "DE", "mixed", "statutory_blocking_minority", 40, "state_blocks", "", "", "", "1960-08-22", "completed", "Volkswagen Chronicle, 1950 to 1960; European Commission, MEMO/11/826", VW_CHRONICLE_1950, "high", "60 percent sold as people's shares. Federal Republic 20 percent and Lower Saxony 20 percent. The Volkswagen Law of 21 July 1960 set the threshold for major resolutions at more than four-fifths of the votes, giving each 20 percent block a statutory veto (MEMO/11/826). First trading 7 April 1961."),
    rec(5, 1965, "Auto Union", "Volkswagen buys 50.3 percent of Auto Union from Daimler-Benz", "acquisition", 1, "Daimler-Benz", "Volkswagen", "DE", "strategic", "common_share", 50.3, "common_shares", "", "", "", "1965", "completed", "Volkswagen Group, history of Audi", AUDI_HISTORY, "high", "First step toward Audi."),
    rec(6, 1966, "Auto Union", "Volkswagen buys the remaining Auto Union shares", "acquisition", 1, "Daimler-Benz", "Volkswagen", "DE", "strategic", "common_share", 100, "common_shares", "", "", "", "1966", "completed", "Volkswagen Group, history of Audi", AUDI_HISTORY, "high", ""),
    rec(7, 1969, "Audi NSU", "Auto Union and NSU merge into Audi NSU Auto Union", "merger", 1, "Auto Union and NSU", "Audi NSU Auto Union", "DE", "strategic", "common_share", 100, "common_shares", "", "", "", "1969", "completed", "Volkswagen Group, history of Audi", AUDI_HISTORY, "high", ""),
    rec(8, 1972, "Audi", "Audi 80 launched", "model_launch", 0, "", "", "DE", "none", "none", "", "", "", "", "", "", "not_applicable", "Audi, history", AUDI_HISTORY, "high", "Context event."),
    rec(9, 1973, "Auto industry", "First oil shock", "crisis", 0, "", "", "GLOBAL", "none", "none", "", "", "", "", "", "", "not_applicable", "JST Macrohistory Database; oil price history", JST, "high", "Context event."),
    rec(10, 1980, "Audi", "Quattro launched", "model_launch", 0, "", "", "DE", "none", "none", "", "", "", "", "", "", "not_applicable", "Audi, history", AUDI_HISTORY, "high", "Context event."),
    rec(11, 1984, "SAIC Volkswagen", "First Chinese joint venture in Shanghai", "joint_venture", 1, "", "SAIC and Volkswagen", "CN", "mixed", "jv_contract", 50, "jv_equity", "", "", "", "1984", "completed", "Volkswagen Group China, history", VW_CHINA, "high", "50/50 joint venture."),
    rec(12, 1985, "Audi", "Audi AG established as a separate brand", "restructuring", 0, "", "", "DE", "none", "none", "", "", "", "", "", "", "not_applicable", "Audi, history", AUDI_HISTORY, "high", "Context event."),
    rec(13, 1987, "Lamborghini", "Chrysler buys Lamborghini", "acquisition", 1, "Nuova Automobili Lamborghini", "Chrysler", "IT", "strategic", "common_share", 100, "common_shares", "", "", "", "1987", "completed", "Lamborghini, history", LAMBO_HISTORY, "high", ""),
    rec(14, 1991, "FAW-Volkswagen", "Second Chinese joint venture in Changchun", "joint_venture", 1, "", "FAW and Volkswagen", "CN", "mixed", "jv_contract", 50, "jv_equity", "", "", "", "1991", "completed", "Volkswagen Group China, history", VW_CHINA, "high", "50/50 joint venture."),
    rec(15, 1994, "China", "Automotive industry policy: 50/50 rule for foreign assemblers", "regulation", 0, "", "", "CN", "none", "none", "", "", "", "", "", "", "not_applicable", "China automotive industry policy 1994", "https://www.gov.cn/", "high", "Context event."),
    rec(16, 1994, "Lamborghini", "Megatech buys Lamborghini from Chrysler", "acquisition", 1, "Chrysler", "Megatech", "IT", "strategic", "common_share", 100, "common_shares", "", "", "", "1994", "completed", "Lamborghini, history", LAMBO_HISTORY, "high", ""),
    rec(17, 1998, "Lamborghini", "Audi buys Lamborghini from Megatech", "acquisition", 1, "Megatech", "Audi", "IT", "strategic", "common_share", 100, "common_shares", "", "", "", "1998", "completed", "Lamborghini, history", LAMBO_HISTORY, "high", ""),
    rec(18, 1998, "Bentley", "Volkswagen buys Bentley from Vickers", "acquisition", 1, "Vickers", "Volkswagen", "GB", "strategic", "common_share", 100, "common_shares", "", "", "", "1998", "completed", "Volkswagen Group, history", VW_HISTORY, "high", "BMW retained the Rolls-Royce name."),
    rec(19, 1998, "Kia", "Hyundai buys a controlling stake in Kia after bankruptcy", "acquisition", 1, "Kia creditors", "Hyundai", "KR", "strategic", "common_share", 51, "common_shares", "", "", "", "1998", "completed", "Hyundai, history", HYUNDAI_HISTORY, "high", ""),
    rec(20, 1999, "Renault Nissan", "Renault-Nissan alliance; Renault takes 43.4 percent of Nissan", "joint_venture", 1, "", "Renault and Nissan", "FR/JP", "strategic", "cross_shareholding", 43.4, "cross_shareholding", "", "", "", "1999", "completed", "Nissan, press release, 1999", NISSAN_RELEASES, "high", ""),
    rec(21, 2002, "Volkswagen", "Transparent factory opened in Dresden", "plant_open", 0, "", "", "DE", "none", "none", "", "", "", "", "", "", "not_applicable", "Volkswagen Group, history", VW_HISTORY, "high", "Context event."),
    rec(22, 2005, "Porsche", "Porsche begins acquiring Volkswagen, reaches 18.65 percent", "minority_stake", 1, "Market", "Porsche", "DE", "family", "common_share", 18.65, "common_shares", "", "", "", "2005", "completed", "Porsche SE, history", PORSCHE_SE, "high", ""),
    rec(23, 2007, "DaimlerChrysler", "DaimlerChrysler broken up; Chrysler sold to Cerberus", "divestment", 1, "DaimlerChrysler", "Cerberus", "US", "institutional", "common_share", 80.1, "common_shares", "", "", "", "2007", "completed", "Daimler, history", MERCEDES_HISTORY, "high", ""),
    rec(24, 2008, "Porsche", "Porsche reaches 42.6 percent of Volkswagen common shares plus options for 31.5 percent", "acquisition", 1, "Market", "Porsche", "DE", "family", "pyramid", 42.6, "common_shares_plus_cash_settled_options", "", "2008-10-26", "", "2008-10-26", "completed", "Porsche SE, press release, 26 October 2008", PORSCHE_2008, "high", "Porsche SE held 42.6 percent of the Volkswagen ordinary shares and cash-settled options on a further 31.5 percent, a total economic exposure of 74.1 percent. The options carried no votes."),
    rec(25, 2008, "Global industry", "Financial crisis and state aid", "crisis", 0, "", "", "GLOBAL", "none", "none", "", "", "", "", "", "", "not_applicable", "JST Macrohistory Database", JST, "high", "Context event."),
    rec(26, 2009, "General Motors", "GM bankruptcy; the US Treasury holds 60.8 percent", "bankruptcy", 1, "GM shareholders", "US Treasury", "US", "state", "common_share", 60.8, "common_shares", "", "", "", "2009", "completed", "US Treasury; GM, history", "https://www.gm.com/heritage", "high", ""),
    rec(27, 2009, "Chrysler", "Chrysler bankruptcy; Fiat takes 20 percent", "bankruptcy", 1, "Chrysler", "Fiat and US Treasury", "US", "mixed", "common_share", 20, "common_shares", "", "", "", "2009", "completed", "US Treasury; Chrysler, history", STELLANTIS_HISTORY, "high", ""),
    rec(28, 2009, "Opel", "Magna and Sberbank agree to buy Opel; GM backs out", "acquisition_attempt", 1, "General Motors", "Magna and Sberbank", "DE", "strategic", "common_share", 55, "common_shares", "", "", "", "", "failed", "German press, 2009", "https://www.spiegel.de/", "medium", "Not completed; included as a failed ownership event. The agreement was announced in September 2009 and General Motors withdrew in November 2009."),
    rec(29, 2009, "Germany", "Scrappage premium of 2,500 euro per vehicle", "regulation", 0, "", "", "DE", "none", "none", "", "", "", "", "", "", "not_applicable", "KBA, scrappage programme", KBA, "high", "Context event."),
    rec(30, 2009, "Porsche AG", "Volkswagen acquires 49.9 percent of Porsche AG", "acquisition", 1, "Porsche SE", "Volkswagen", "DE", "strategic", "common_share", 49.9, "common_shares", 3900, "2009-08-13", "2009-08-13", "2009-12-07", "completed", "Porsche SE, press release, December 2009; Volkswagen Group, history of Porsche", PORSCHE_2009, "high", "Agreement in principle of 13 August 2009. The 49.9 percent stake was acquired by capital increase on 7 December 2009 for about EUR 3.9 billion."),
    rec(31, 2010, "Volvo", "Geely buys Volvo Cars from Ford", "acquisition", 1, "Ford", "Zhejiang Geely Holding Group", "CN/SE", "foreign_private", "common_share", 100, "common_shares", "", "2010-03-28", "2010-03-28", "2010-08-02", "completed", "Volvo Cars, press release, 2 August 2010", VOLVO_2010, "high", "Zhejiang Geely Holding Group is a privately held Chinese group, not a state-linked investor. Purchase price USD 1.8 billion."),
    rec(32, 2010, "NUMMI", "NUMMI plant closed", "plant_close", 0, "", "", "US", "none", "none", "", "", "", "", "", "", "not_applicable", "Toyota, press release, 2010", "https://global.toyota/en/", "high", "Context event."),
    rec(33, 2014, "Fiat Chrysler", "Fiat buys the remaining Chrysler shares; FCA formed", "acquisition", 1, "US Treasury and UAW trust", "Fiat", "IT/US", "strategic", "common_share", 100, "common_shares", "", "", "", "2014", "completed", "Stellantis, history", STELLANTIS_HISTORY, "high", ""),
    rec(34, 2015, "Volkswagen", "Diesel emissions scandal", "crisis", 0, "", "", "DE/US", "none", "none", "", "", "", "", "", "", "not_applicable", "EPA, notice of violation, 2015", EPA, "high", "Context event."),
    rec(35, 2015, "Suzuki", "Suzuki ends its alliance with Volkswagen", "divestment", 1, "Volkswagen", "Suzuki", "JP", "strategic", "cross_shareholding", 19.9, "cross_shareholding", "", "", "", "2015", "completed", "Suzuki, press release, 2015", "https://www.globalsuzuki.com/corporate/history/", "high", ""),
    rec(36, 2017, "Opel", "PSA buys Opel and Vauxhall from GM", "acquisition", 1, "General Motors", "PSA", "DE/FR", "strategic", "common_share", 100, "common_shares", "", "", "", "2017", "completed", "PSA, press release, 2017", STELLANTIS_HISTORY, "high", ""),
    rec(37, 2018, "Lamborghini", "Urus launched", "model_launch", 0, "", "", "IT", "none", "none", "", "", "", "", "", "", "not_applicable", "Lamborghini, history", LAMBO_HISTORY, "high", "Context event."),
    rec(38, 2018, "Renault Nissan", "Ghosn arrest; alliance crisis", "crisis", 0, "", "", "FR/JP", "none", "none", "", "", "", "", "", "", "not_applicable", "Reuters, 2018", "https://www.reuters.com/", "high", "Context event."),
    rec(39, 2019, "Volkswagen", "Zwickau plant converted to electric vehicles", "plant_open", 0, "", "", "DE", "none", "none", "", "", "", "", "", "", "not_applicable", "Volkswagen Group, press release, 2019", VW_HISTORY, "high", "Context event."),
    rec(40, 2020, "Global industry", "COVID-19 pandemic and plant shutdowns", "crisis", 0, "", "", "GLOBAL", "none", "none", "", "", "", "", "", "", "not_applicable", "ACEA, 2020", ACEA, "high", "Context event."),
    rec(41, 2020, "Cariad", "Cariad founded as Volkswagen's software unit", "restructuring", 0, "", "", "DE", "none", "none", "", "", "", "", "", "", "not_applicable", "Volkswagen Group, press release, 2020", VW_HISTORY, "high", "Context event."),
    rec(42, 2021, "Stellantis", "PSA and FCA merge into Stellantis", "merger", 1, "PSA and FCA", "Stellantis", "FR/IT/US", "mixed", "common_share", 100, "common_shares", "", "", "", "2021", "completed", "Stellantis, press release, 2021", STELLANTIS_HISTORY, "high", ""),
    rec(43, 2021, "Nissan", "Nissan closes its Barcelona plant", "plant_close", 0, "", "", "ES", "none", "none", "", "", "", "", "", "", "not_applicable", "Nissan, press release, 2021", NISSAN_RELEASES, "high", "Context event."),
    rec(44, 2022, "Porsche", "Porsche AG IPO; 12.5 percent free float", "ipo", 1, "Porsche SE", "Public shareholders", "DE", "family", "pyramid", 12.5, "free_float", "", "", "", "2022", "completed", "Porsche, press release, 2022", "https://newsroom.porsche.com/en/2022/company/porsche-ag-initial-public-offering-p911-frankfurt-stock-exchange-29830.html", "high", "Porsche SE retained 75 percent plus one ordinary share and controls the company through the holding."),
    rec(45, 2022, "Global industry", "Supply chain and energy crisis", "crisis", 0, "", "", "GLOBAL", "none", "none", "", "", "", "", "", "", "not_applicable", "ACEA, 2022", ACEA, "high", "Context event."),
    rec(46, 2023, "Renault Nissan", "Renault reduces its Nissan stake from 43.4 to 15 percent", "divestment", 1, "Renault", "Nissan and a French trust", "FR/JP", "strategic", "common_share", 15, "common_shares", "", "", "", "2023", "completed", "Nissan, press release, 26 July 2023", "https://global.nissannews.com/en/releases/230726-00-e", "high", ""),
    rec(47, 2023, "XPeng", "Volkswagen buys 4.99 percent of XPeng for about USD 700 million", "minority_stake", 1, "XPeng", "Volkswagen", "CN", "strategic", "common_share", 4.99, "common_shares", 640, "", "", "2023", "completed", "Volkswagen Group, press release, 26 July 2023", "https://www.volkswagen-group.com/en/press-releases/more-e-models-for-fast-growing-e-mobility-market-in-china-vw-brand-and-audi-agree-strategic-cooperations-with-local-automakers-17497", "high", "USD 700 million converted at about 0.914 EUR/USD."),
    rec(48, 2023, "BYD", "BYD announces a plant in Szeged, Hungary", "plant_open", 0, "", "", "HU", "none", "none", "", "", "", "", "", "", "not_applicable", "BYD, press release, 2023", "https://www.bydglobal.com/", "high", "Context event."),
    rec(49, 2023, "CATL", "CATL announces a 100 GWh plant in Debrecen", "plant_open", 0, "", "", "HU", "none", "none", "", "", "", "", "", "", "not_applicable", "CATL, press release, 2023", "https://www.catl.com/en/", "high", "Context event."),
    rec(50, 2024, "European Union", "Tariffs on Chinese electric vehicles", "regulation", 0, "", "", "EU", "none", "none", "", "", "", "", "", "", "not_applicable", "European Commission, 2024", "https://ec.europa.eu/commission/presscorner/", "high", "Context event."),
    rec(51, 2024, "Ebro", "Chery and Ebro form a joint venture in Barcelona; Ebro 60, Chery 40", "joint_venture", 1, "", "Ebro and Chery", "ES", "mixed", "jv_contract", 40, "jv_equity", 150, "", "", "2024", "completed", "Invest in Spain, 2026", "https://www.investinspain.org/en/noticias-main/2026/ebro", "high", "Production started at the former Nissan plant."),
    rec(52, 2024, "Leapmotor", "Stellantis begins Leapmotor production in Tychy", "joint_venture", 1, "", "Stellantis and Leapmotor", "PL", "mixed", "jv_contract", 20, "jv_equity", "", "", "", "2024", "completed", "Reuters, 17 June 2024", "https://www.reuters.com/business/autos-transportation/chinas-leapmotor-started-ev-production-stellantis-polish-plant-jefferies-says-2024-06-17/", "high", "Stellantis holds about 20 percent of Leapmotor and 51 percent of Leapmotor International."),
    rec(53, 2024, "Volkswagen", "Volkswagen announces German plant closures", "plant_close", 0, "", "", "DE", "none", "none", "", "", "", "", "", "", "not_applicable", "Volkswagen Group, press release, 2024", VW_HISTORY, "high", "Context event."),
    rec(54, 2025, "Audi", "Audi closes its Brussels plant", "plant_close", 0, "", "", "BE", "none", "none", "", "", "", "", "", "", "not_applicable", "Audi, press release, 2025", AUDI_HISTORY, "high", "Context event."),
    rec(55, 2025, "Volkswagen", "Volkswagen ends production in Dresden", "plant_close", 0, "", "", "DE", "none", "none", "", "", "", "", "", "", "not_applicable", "Volkswagen Group, press release, 2025", VW_HISTORY, "high", "Context event."),
    rec(56, 2026, "BYD", "BYD starts production in Szeged", "plant_open", 0, "", "", "HU", "none", "none", "", "", "", "", "", "", "not_applicable", "Reuters, 9 June 2026", "https://www.reuters.com/", "medium", "Context event."),
    rec(57, 2025, "Italdesign", "Audi and UST sign an agreement for UST to acquire a majority of Italdesign", "divestment", 1, "Audi and Lamborghini", "UST", "IT", "strategic", "common_share", "", "undisclosed", "", "2025-12-10", "2025-12-10", "2026-08-31", "completed", "Audi Group, media release, 10 December 2025; UST, press release, 7 September 2026", AUDI_ITALDESIGN, "high", "Stake size and price not disclosed. Lamborghini retained a significant minority stake. Completion was announced on 7 September 2026 after closing on 31 August 2026."),
    rec(58, 2026, "IAV", "Accenture agrees to buy 70 percent of IAV; Volkswagen retains 30", "divestment", 1, "Volkswagen", "Accenture", "DE", "strategic", "common_share", 70, "common_shares", "", "2026-11-30", "2026-11-30", "", "signed", "Volkswagen Group, press release, 30 November 2026", VW_IAV, "high", "Subject to customary closing conditions and regulatory approval. Not completed at 9 December 2026."),
    rec(59, 2026, "Everllence", "Volkswagen agrees to sell 51 percent of Everllence to Bain Capital", "divestment", 1, "Volkswagen", "Bain Capital", "DE", "institutional", "common_share", 51, "common_shares", 7400, "2026-06-24", "2026-06-24", "", "signed", "Everllence, press release, 25 June 2026; Volkswagen Group, press release, 8 December 2026", EVERLLENCE_BAIN, "high", "Proceeds of about EUR 7.4 billion. Volkswagen retains 49 percent. On 8 December 2026 Volkswagen still expected closing before the end of 2026, so the deal is coded as signed, not completed."),
    rec(60, 2026, "Bugatti Rimac", "Porsche agrees to sell its 45 percent stake in Bugatti Rimac", "divestment", 1, "Porsche", "Rimac Group and a consortium led by HOF Capital", "DE/HR", "strategic", "common_share", 45, "common_shares", "", "2026-04-24", "2026-04-24", "2026-09-09", "completed", "Porsche, press release, 24 April 2026; Porsche, press release, 9 September 2026", PORSCHE_RIMAC_SELL, "high", "Rimac Group remains the 55 percent majority holder of Bugatti Rimac. Combined proceeds for the two Porsche stakes were about EUR 1 billion."),
    rec(61, 2023, "XPeng", "Valuation detail for the XPeng minority stake", "minority_stake", 0, "XPeng", "Volkswagen", "CN", "strategic", "common_share", 4.99, "common_shares", 640, "", "", "2023", "completed", "CNBC, 26 July 2023", "https://www.cnbc.com/2023/07/26/volkswagen-xpeng-to-develop-two-new-evs-for-china.html", "high", "Duplicate of event 47; retained for the USD valuation."),
    rec(62, 2023, "Leapmotor", "Stellantis invests EUR 1.5 billion for about 20 percent of Leapmotor", "minority_stake", 1, "Leapmotor", "Stellantis", "CN", "strategic", "common_share", 20, "common_shares", 1500, "", "", "2023", "completed", "Stellantis, press release, 26 October 2023", "https://www.stellantis.com/en/news/press-releases/2023/october/stellantis-to-become-a-strategic-shareholder-of-leapmotor-with-1-5-billion-investment-and-bolster-leapmotor-s-global-electric-vehicle-business", "high", ""),
    rec(63, 2020, "Volkswagen Anhui", "Volkswagen raises its JAC joint venture stake to 75 percent", "acquisition", 1, "JAC Motors", "Volkswagen", "CN", "mixed", "common_share", 75, "common_shares", 1000, "", "", "2020", "completed", "Volkswagen Group, press release, 2020", "https://www.volkswagen-group.com/en/press-releases/volkswagen-intensifies-e-mobility-activities-in-china-16684", "high", "JAC retains 25 percent."),
    rec(64, 2012, "Porsche AG", "Volkswagen acquires the remaining 50.1 percent of Porsche AG", "acquisition", 1, "Porsche SE", "Volkswagen", "DE", "strategic", "common_share", 50.1, "remaining_shares", "", "2012-07-04", "", "2012-08-01", "completed", "Porsche SE, press release, 4 July 2012; Volkswagen Group, history of Porsche", PORSCHE_2012, "high", "Completion on 1 August 2012 made Porsche AG a wholly owned subsidiary. Porsche SE received about EUR 4.46 billion and one Volkswagen ordinary share."),
    rec(65, 2026, "Rimac Group", "Porsche agrees to sell its 20.6 percent stake in Rimac Group", "divestment", 1, "Porsche", "Consortium led by HOF Capital", "DE/HR", "institutional", "common_share", 20.6, "common_shares", "", "2026-04-24", "2026-04-24", "2026-09-09", "completed", "Porsche, press release, 24 April 2026; Porsche, press release, 9 September 2026", PORSCHE_RIMAC_SELL, "high", "Separate record for the Rimac Group stake. Porsche fully exited both Bugatti Rimac and Rimac Group on 9 September 2026."),
]


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    backup = OUT / "oem_history_v1.csv"
    current = OUT / "oem_history.csv"
    if current.exists() and not backup.exists():
        backup.write_bytes(current.read_bytes())

    rows = [dict(row) for row in RECORDS]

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
        1: "Party founding as a subsidiary",
        2: "British trusteeship",
        3: "Trusteeship to the Federal Government",
        4: "Flotation and Volkswagen Law",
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
        24: "Porsche reaches 42.6 percent plus options",
        26: "GM bankruptcy, US Treasury 60.8 percent",
        27: "Chrysler bankruptcy, Fiat 20 percent",
        28: "Magna and Sberbank attempt to buy Opel",
        30: "VW buys 49.9 percent of Porsche AG",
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
        64: "VW buys the remaining 50.1 percent of Porsche AG",
        65: "Porsche sells its Rimac Group stake",
    }
    lines = [
        '<table class="register">',
        '<colgroup>',
        '<col style="width: 6%" />',
        '<col style="width: 15%" />',
        '<col style="width: 29%" />',
        '<col style="width: 10%" />',
        '<col style="width: 16%" />',
        '<col style="width: 8%" />',
        '<col style="width: 10%" />',
        '<col style="width: 6%" />',
        '</colgroup>',
        '<thead>',
        '<tr><th>Year</th><th>Target</th><th>Event</th><th>Layer</th><th>Instrument</th><th>Stake</th><th>Stake type</th><th>Status</th></tr>',
        '</thead>',
        '<tbody>',
    ]
    layer_label = {
        "foreign_state": "foreign state",
        "foreign_private": "foreign private",
        "party": "party",
    }
    instrument_label = {
        "common_share": "common share",
        "cross_shareholding": "cross shareholding",
        "blocking_minority": "blocking minority",
        "statutory_blocking_minority": "statutory blocking minority",
        "jv_contract": "joint venture contract",
        "trusteeship": "trusteeship",
    }
    stake_label = {
        "common_shares": "common shares",
        "common_shares_plus_cash_settled_options": "shares plus cash-settled options",
        "state_blocks": "state blocks (20 + 20)",
        "remaining_shares": "remaining shares",
        "free_float": "free float",
        "administrative_control": "administrative control",
        "jv_equity": "joint venture equity",
        "cross_shareholding": "cross shareholding",
        "undisclosed": "not disclosed",
    }
    for r in sorted(own, key=lambda x: (x["year"], x["id"])):
        stake = f"{r['stake_pct']}%" if r["stake_pct"] != "" else ""
        lines.append(
            "<tr><td>{year}</td><td>{target}</td><td>{event}</td><td>{layer}</td><td>{instrument}</td><td>{stake}</td><td>{stake_type}</td><td>{status}</td></tr>".format(
                year=r["year"],
                target=r["target"],
                event=short.get(r["id"], r["event"]),
                layer=layer_label.get(r["layer"], r["layer"]),
                instrument=instrument_label.get(r["instrument"], r["instrument"]),
                stake=stake,
                stake_type=stake_label.get(r["stake_type"], r["stake_type"]),
                status=r["transaction_status"],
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
    print("instrument counts:", dict(Counter(r["instrument"] for r in own)))
    print("status counts:", dict(Counter(r["transaction_status"] for r in own)))


if __name__ == "__main__":
    main()