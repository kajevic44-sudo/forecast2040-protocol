#!/usr/bin/env python3
"""Publish P02 version 2.3 as a new version of the Zenodo record 24982122."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
API = "https://zenodo.org/api/deposit/depositions"
TOKEN = (Path.home() / ".zenodo_token").read_text().strip()
HEAD = {"Authorization": f"Bearer {TOKEN}"}
PREVIOUS = 24982122
STATE = ROOT / "dist" / "zenodo_depositions.json"

DESCRIPTION = (
    "Published battery footprint estimates are reused long after the production systems and "
    "assumptions behind them have changed. This paper treats the estimate as a dated, source-specific "
    "result and analyses two source families separately rather than pooling them as if they shared one "
    "boundary. The first is the IVL 2017 and 2019 series, expressed per kilowatt hour of battery capacity. "
    "The 2019 report states that the earlier range included about 15 kilograms of carbon dioxide equivalent "
    "per kilowatt hour from recycling, so an approximate subtraction is reported only as a boundary "
    "sensitivity. The second is the prospective model of Xu et al. (2022), which reports a modelled 2020 "
    "baseline and a 2050 scenario for cell production. Within and between components are calculated for each "
    "pair under an illustrative equal-weight, uniform-on-range assumption. The unadjusted IVL pair gives a "
    "between-source share of 91.74 percent. The recycling sensitivity reduces it to 88.58 percent, and the "
    "Xu 2020 and 2050 pair gives 70.51 percent. On a fixed 210 gram grid the midpoint battery-production "
    "carbon payback is 128,676 kilometres for the IVL 2017 range, 61,397 for IVL 2019, 47,794 for the Xu "
    "2020 baseline and 20,221 for the Xu 2050 scenario. The paper states that the payback is a partial "
    "comparison and is not the metric required by Article 7 of Regulation (EU) 2023/1542. It proposes a "
    "provenance and refresh rule: the source, the date, the functional unit and the boundary should travel "
    "with the number. Working paper, version 2.3, 8 December 2026. Code and data: "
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
        "version": "2.3",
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

FILES = [ROOT / "dist" / "P02_v2.3.pdf", ROOT / "dist" / "P02_v2.3_support.zip"]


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
    state["P02_v23"] = {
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
