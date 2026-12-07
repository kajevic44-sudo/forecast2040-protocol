#!/usr/bin/env python3
"""Create and fill Zenodo deposits for P10 and P02.

The Zenodo legacy deposit API is used because it accepts the same metadata
shape as the existing programme record. The token is read from
/home/ubuntu/.zenodo_token and is never printed.

Examples:
    python3 tools/zenodo_deposit.py P10 --create --upload
    python3 tools/zenodo_deposit.py P10 --publish --deposition 123456
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
API = "https://zenodo.org/api/deposit/depositions"
TOKEN_PATH = Path.home() / ".zenodo_token"
STATE_PATH = ROOT / "dist" / "zenodo_depositions.json"

PAPERS = {
    "P10": {
        "title": (
            "Who owns the plant and when they arrived: ownership layers and the "
            "capital cycle in German industry, 1870 to 2020"
        ),
        "description": (
            "Ownership is usually described as a structure and rarely as a dated event. "
            "This paper builds a register of 63 dated ownership events in German industry "
            "between 1937 and 2026 and prices the capital cycle on 151 years of German data "
            "from 1870 to 2020. The annual change in bank credit to gross domestic product "
            "correlates with the real total equity return five years later at minus 0.303589 "
            "over 123 observations, with a HAC t statistic of minus 3.249054. The result does "
            "not survive the removal of the war years, where the correlation is plus 0.033237, "
            "and it is absent after 1950, where the correlation is 0.000255. The paper reports "
            "both halves of the result and treats the capital cycle as a pre-war phenomenon. "
            "Working paper, version 2.0, 7 December 2026. Code and data: "
            "https://github.com/kajevic44-sudo/forecast2040-protocol."
        ),
        "keywords": [
            "ownership",
            "corporate control",
            "capital cycle",
            "German industry",
            "economic history",
            "Volkswagen",
            "reproducibility",
        ],
        "files": [
            ROOT / "papers" / "build" / "P10_full.pdf",
            ROOT / "dist" / "P10_v2.0_support.zip",
        ],
    },
    "P02": {
        "title": (
            "The date travels with the number: vintage uncertainty in battery life cycle "
            "assessment and the carbon payback of electric vehicles"
        ),
        "description": (
            "Life cycle assessments of lithium-ion batteries are quoted for years after "
            "publication, and the value that a product planner carries is usually the midpoint "
            "of the range in the edition that happened to be open. This paper treats the estimate "
            "as a dated object and decomposes the uncertainty in the impact per kilowatt hour "
            "into a within-vintage and a between-vintage component. Four vintages with a common "
            "cradle-to-gate boundary are assembled: the 2017 and 2019 editions of the IVL study "
            "and the 2020 measurement and 2030 projection of Xu et al. (2022). A law of total "
            "variance decomposition with 200,000 Monte Carlo draws gives a mean of 87.75 kilograms "
            "of carbon dioxide equivalent per kilowatt hour, a within-vintage standard deviation "
            "of 12.95 and a between-vintage standard deviation of 54.26. The between share is "
            "94.6 percent under equal weights and remains between 83.7 and 97.2 percent across "
            "six variants. The 2017 to 2019 revision is a factor of 2.10 at the centre and 1.42 "
            "in the conservative pairing. For a 75 kilowatt hour pack the carbon payback on an EU "
            "average grid falls from 128,676 kilometres for the 2017 value to 61,397 for 2019 and "
            "47,794 for 2020. Working paper, version 2.0, 7 December 2026. Code and data: "
            "https://github.com/kajevic44-sudo/forecast2040-protocol."
        ),
        "keywords": [
            "life cycle assessment",
            "lithium-ion battery",
            "vintage uncertainty",
            "carbon payback",
            "battery regulation",
            "reproducibility",
        ],
        "files": [
            ROOT / "papers" / "build" / "P02_battery_lca_vintage_v2.pdf",
            ROOT / "dist" / "P02_v2.0_support.zip",
        ],
    },
}


def token() -> str:
    if not TOKEN_PATH.exists():
        sys.exit(f"Missing token file: {TOKEN_PATH}")
    return TOKEN_PATH.read_text().strip()


def headers() -> dict[str, str]:
    return {"Authorization": f"Bearer {token()}"}


def metadata(paper: str) -> dict:
    entry = PAPERS[paper]
    return {
        "metadata": {
            "title": entry["title"],
            "upload_type": "publication",
            "publication_type": "workingpaper",
            "publication_date": "2026-12-07",
            "description": entry["description"],
            "creators": [
                {
                    "name": "Kajevic, Armin",
                    "affiliation": "Independent researcher, Ingolstadt, Germany",
                    "orcid": "0009-0004-1241-8313",
                }
            ],
            "keywords": entry["keywords"],
            "license": "cc-by-4.0",
            "access_right": "open",
            "version": "2.0",
            "language": "eng",
            "related_identifiers": [
                {
                    "identifier": "10.5281/zenodo.24516636",
                    "relation": "isPartOf",
                    "scheme": "doi",
                },
                {
                    "identifier": "https://github.com/kajevic44-sudo/forecast2040-protocol",
                    "relation": "isSupplementedBy",
                    "scheme": "url",
                },
            ],
        }
    }


def load_state() -> dict:
    if STATE_PATH.exists():
        return json.loads(STATE_PATH.read_text())
    return {}


def save_state(state: dict) -> None:
    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    STATE_PATH.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n")


def create(paper: str) -> dict:
    response = requests.post(API, json=metadata(paper), headers=headers(), timeout=60)
    if response.status_code not in (200, 201):
        sys.exit(f"Create failed {response.status_code}: {response.text[:1000]}")
    return response.json()


def upload(bucket: str, path: Path) -> dict:
    url = f"{bucket.rstrip('/')}/{path.name}"
    with path.open("rb") as handle:
        response = requests.put(
            url,
            data=handle,
            headers={
                **headers(),
                "Content-Type": "application/octet-stream",
            },
            timeout=600,
        )
    if response.status_code not in (200, 201):
        sys.exit(f"Upload failed {response.status_code}: {response.text[:1000]}")
    return response.json()


def publish(deposition: int) -> dict:
    url = f"{API}/{deposition}/actions/publish"
    response = requests.post(url, headers=headers(), timeout=120)
    if response.status_code not in (200, 201, 202):
        sys.exit(f"Publish failed {response.status_code}: {response.text[:1000]}")
    return response.json()


def show(deposition: int) -> dict:
    response = requests.get(f"{API}/{deposition}", headers=headers(), timeout=60)
    response.raise_for_status()
    return response.json()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("paper", choices=sorted(PAPERS))
    parser.add_argument("--create", action="store_true")
    parser.add_argument("--upload", action="store_true")
    parser.add_argument("--publish", action="store_true")
    parser.add_argument("--deposition", type=int)
    args = parser.parse_args()

    state = load_state()
    record = state.setdefault(args.paper, {})

    if args.create:
        created = create(args.paper)
        record.update(
            {
                "deposition_id": created["id"],
                "doi": created.get("doi"),
                "doi_url": created.get("doi_url"),
                "html": created.get("links", {}).get("html"),
                "bucket": created.get("links", {}).get("bucket"),
                "files": [],
            }
        )
        save_state(state)
        print(f"Created {args.paper} deposition {created['id']}")

    deposition = args.deposition or record.get("deposition_id")
    if not deposition:
        sys.exit("No deposition id. Use --create or --deposition.")

    if args.upload:
        for path in PAPERS[args.paper]["files"]:
            if not path.exists():
                sys.exit(f"Missing file: {path}")
            uploaded = upload(record["bucket"], path)
            record.setdefault("files", []).append(
                {
                    "name": uploaded.get("filename"),
                    "size": uploaded.get("filesize"),
                    "checksum": uploaded.get("checksum"),
                }
            )
            save_state(state)
            print(f"Uploaded {path.name} ({uploaded.get('filesize')} bytes)")

    if args.publish:
        published = publish(deposition)
        record["doi"] = published.get("doi")
        record["doi_url"] = published.get("doi_url")
        record["state"] = published.get("state")
        save_state(state)
        print(f"Published {args.paper}: {published.get('doi')}")

    current = show(deposition)
    print(json.dumps(
        {
            "id": current.get("id"),
            "doi": current.get("doi"),
            "doi_url": current.get("doi_url"),
            "state": current.get("state"),
            "submitted": current.get("submitted"),
            "title": current.get("metadata", {}).get("title"),
            "files": [f.get("filename") for f in current.get("files", [])],
        },
        indent=2,
    ))


if __name__ == "__main__":
    main()
