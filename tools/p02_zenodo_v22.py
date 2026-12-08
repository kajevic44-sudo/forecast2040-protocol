#!/usr/bin/env python3
"""Publish P02 version 2.2 as a new version of the Zenodo record 24958540."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
API = "https://zenodo.org/api/deposit/depositions"
TOKEN = (Path.home() / ".zenodo_token").read_text().strip()
HEAD = {"Authorization": f"Bearer {TOKEN}"}
PREVIOUS = 24958540
STATE = ROOT / "dist" / "zenodo_depositions.json"

DESCRIPTION = (
    "Life cycle assessments of lithium-ion batteries are quoted for years after publication, "
    "and the value that a product planner carries is usually the midpoint of the range in the "
    "edition that happened to be open. This paper treats the estimate as a dated object and asks "
    "how much of the uncertainty in the cradle-to-gate carbon footprint per kilowatt hour lies "
    "between editions rather than within one. Three measured editions with a harmonised boundary "
    "are assembled: the 2017 and 2019 editions of the IVL study and the 2020 measurement of "
    "Xu et al. (2022). The 2050 projection of the same study is reported separately as a scenario "
    "and is not treated as a measurement. A law of total variance decomposition with 200,000 Monte "
    "Carlo draws separates the within-edition and between-edition components. For the three "
    "measured editions the midpoint is 107.83 kilograms of carbon dioxide equivalent per kilowatt "
    "hour, with a within-edition standard deviation of 13.77 and a between-edition standard "
    "deviation of 48.09; the between share is 92.42 percent, and 91.74 percent on the two-IVL pair. "
    "Adding the 2050 scenario gives 94.61 percent and a midpoint of 87.75. The 2017 to 2019 revision "
    "moves the central value by a factor of 2.10 and the conservative endpoint pairing by 1.42, "
    "which is larger than the effect of a 10 percent recycling credit and larger than the width of "
    "either published range. The paper states the boundary difference between the two IVL editions, "
    "which include recycling-related emissions in 2017 but not in 2019. For a 75 kilowatt hour pack "
    "the battery-production carbon payback on an EU average grid falls from 128,676 kilometres for "
    "the 2017 value to 61,397 for 2019 and 47,794 for 2020. The paper connects the result to the "
    "carbon footprint declaration and the battery passport of Regulation (EU) 2023/1542 and "
    "proposes a refresh rule. Working paper, version 2.2, 8 December 2026. Code and data: "
    "https://github.com/kajevic44-sudo/forecast2040-protocol."
)

METADATA = {
    "metadata": {
        "title": (
            "The date travels with the number: vintage uncertainty in battery life cycle "
            "assessment and the carbon payback of electric vehicles"
        ),
        "upload_type": "publication",
        "publication_type": "workingpaper",
        "publication_date": "2026-12-08",
        "description": DESCRIPTION,
        "creators": [
            {
                "name": "Kajevic, Armin",
                "affiliation": "Independent researcher, Ingolstadt, Germany",
                "orcid": "0009-0004-1241-8313",
            }
        ],
        "keywords": [
            "life cycle assessment",
            "lithium-ion battery",
            "vintage uncertainty",
            "carbon payback",
            "battery regulation",
            "reproducibility",
        ],
        "license": "cc-by-4.0",
        "access_right": "open",
        "version": "2.2",
        "language": "eng",
        "related_identifiers": [
            {"identifier": "10.5281/zenodo.24937943", "relation": "isVersionOf", "scheme": "doi"},
            {
                "identifier": "https://github.com/kajevic44-sudo/forecast2040-protocol",
                "relation": "isSupplementedBy",
                "scheme": "url",
            },
        ],
    }
}

FILES = [ROOT / "dist" / "P02_v2.2.pdf", ROOT / "dist" / "P02_v2.2_support.zip"]


def main() -> None:
    new = requests.post(
        f"{API}/{PREVIOUS}/actions/newversion", headers=HEAD, timeout=120
    )
    if new.status_code not in (200, 201, 202):
        sys.exit(f"newversion failed {new.status_code}: {new.text[:800]}")
    draft_url = new.json()["links"]["latest_draft"]
    draft = requests.get(draft_url, headers=HEAD, timeout=60).json()
    dep_id = draft["id"]
    print("draft", dep_id, draft["links"].get("html"))

    for f in draft.get("files", []):
        r = requests.delete(f["links"]["self"], headers=HEAD, timeout=60)
        print("deleted", f.get("filename"), r.status_code)

    bucket = draft["links"]["bucket"]
    for path in FILES:
        with path.open("rb") as fh:
            r = requests.put(
                f"{bucket}/{path.name}",
                data=fh,
                headers={**HEAD, "Content-Type": "application/octet-stream"},
                timeout=900,
            )
        print("upload", path.name, r.status_code, r.json().get("filesize") if r.ok else r.text[:300])
        if not r.ok:
            sys.exit(1)

    r = requests.put(f"{API}/{dep_id}", json=METADATA, headers=HEAD, timeout=120)
    print("metadata", r.status_code)
    if not r.ok:
        sys.exit(r.text[:800])

    r = requests.post(f"{API}/{dep_id}/actions/publish", headers=HEAD, timeout=180)
    print("publish", r.status_code)
    if not r.ok:
        sys.exit(r.text[:800])
    pub = r.json()
    print("doi", pub.get("doi"), pub.get("doi_url"), pub.get("conceptdoi"))

    state = json.loads(STATE.read_text()) if STATE.exists() else {}
    state["P02_v22"] = {
        "concept_doi": "10.5281/zenodo.24937943",
        "deposition_id": dep_id,
        "doi": pub.get("doi"),
        "doi_url": pub.get("doi_url"),
        "html": pub.get("links", {}).get("html"),
        "files": [
            {"name": f.get("filename"), "size": f.get("filesize"), "checksum": f.get("checksum")}
            for f in pub.get("files", [])
        ],
        "state": pub.get("state"),
    }
    STATE.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
