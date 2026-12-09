import json
import os
import requests

BASE = "https://zenodo.org/api/deposit/depositions"
TOKEN = open("/home/ubuntu/.zenodo_token").read().strip()
HEAD = {"Authorization": "Bearer %s" % TOKEN}
PARENT = 24983803  # version 3.1 deposition, concept 10.5281/zenodo.24937832

FILES = [
    "dist/P10_v32.pdf",
    "dist/P10_v32.docx",
    "dist/P10_v3.2_support.zip",
]

DESCRIPTION = """
<p>This paper builds a dated register of ownership transitions in the German automotive industry between 1937 and 2026 and applies the capital cycle framework to it. The register records 40 ownership and control events and 25 contextual rows, 65 rows in total, for Volkswagen, its predecessor and its main peers. Each row carries a target, an event type, a seller, a buyer, a layer, an instrument, a stake, a stake type, a value, an announcement date, an agreement date, a completion date, a transaction status, a source and an access date.</p>
<p>Version 3.2 is a historical data audit. The register schema grows from 18 to 23 fields. Volkswagen 1937 is coded as a subsidiary founded by the German Labour Front rather than as ordinary state property. The 1945 and 1949 events are coded as a British trusteeship and its transfer to the Federal Government with administration by Lower Saxony, not as a purchase or a nationalisation. The 1960 flotation is coded as 60 percent private with two 20 percent state blocks and a statutory blocking minority. Porsche is coded at 42.6 percent of common shares plus cash-settled options for a further 31.5 percent, which is 74.1 percent of economic exposure and no votes from the options. Volkswagen's acquisition of Porsche AG is split into 49.9 percent on 7 December 2009 and the remaining 50.1 percent on 1 August 2012. Geely and Volvo move to the foreign private layer. Italdesign is coded with an undisclosed stake, and the IAV and Everllence transactions are coded as signed rather than completed at the census date. Two 2026 events are added: the sale of Bugatti Rimac and the sale of the 20.6 percent stake in Rimac Group.</p>
<p>The empirical section relates the annual change in the bank credit to GDP ratio to the German real equity return five years later. The primary estimate is a slope of -1.020070 with a HAC(5) standard error of 0.313959, z of -3.249054 and p of 0.001158 on 123 annual observations, with R squared of 0.092166 and a correlation of -0.303589. Every reported HAC lag length from 1 to 10 gives a p value below 0.05, while moving-block-bootstrap intervals contain zero at every block length from 5 to 20 calendar years. Excluding the war years leaves 108 pairs and a correlation of 0.033237. The paper states openly that the full-series association is concentrated in the wartime and macro disruption windows and treats the post-1950 estimate as uninformative rather than as evidence of absence.</p>
<p>Rolling windows of 40 calendar years give 103 estimates, of which 78.64 percent are negative, with a median of -0.198154. The Volkswagen Herfindahl index at 31 December 2025 is reported as a bound from 0.352989 to 0.362398, with 2.76 to 2.83 effective owners and a top-three voting share of 90.3 percent.</p>
<p>Code, data, the register, the changelog from version 3.1 to 3.2 and all outputs are included in the support archive, with a SHA256 hash for every file. Every number in the paper is reproducible from the archive.</p>
"""

META = {
    "metadata": {
        "title": "Ownership transitions in the German automotive industry, 1937 to 2026: a dated event register and an exploratory capital-cycle application",
        "upload_type": "publication",
        "publication_type": "preprint",
        "publication_date": "2026-12-09",
        "version": "3.2",
        "description": DESCRIPTION,
        "creators": [
            {
                "name": "Kajevic, Armin",
                "orcid": "0009-0004-1241-8313",
                "affiliation": "Independent researcher",
            }
        ],
        "keywords": [
            "ownership",
            "capital cycle",
            "German automotive industry",
            "Volkswagen",
            "event register",
            "economic history",
            "reproducibility",
        ],
        "license": "cc-by-4.0",
        "access_right": "open",
        "language": "eng",
        "related_identifiers": [
            {
                "identifier": "https://github.com/kajevic44-sudo/forecast2040-protocol",
                "relation": "isSupplementedBy",
                "scheme": "url",
            }
        ],
    }
}


def main():
    r = requests.post("%s/%d/actions/newversion" % (BASE, PARENT), headers=HEAD, timeout=120)
    r.raise_for_status()
    draft_url = r.json()["links"]["latest_draft"]
    dep = requests.get(draft_url, headers=HEAD, timeout=120).json()
    dep_id = dep["id"]
    bucket = dep["links"]["bucket"]
    print("draft", dep_id, bucket)

    for f in dep.get("files", []):
        d = requests.delete("%s/files/%s" % (draft_url, f["id"]), headers=HEAD, timeout=120)
        d.raise_for_status()

    for path in FILES:
        name = os.path.basename(path)
        with open(path, "rb") as fh:
            u = requests.put("%s/%s" % (bucket, name), data=fh, headers=HEAD, timeout=600)
        u.raise_for_status()
        print("uploaded", name, u.json().get("size"))

    p = requests.put(draft_url, json=META, headers=HEAD, timeout=120)
    p.raise_for_status()
    pub = requests.post("%s/actions/publish" % draft_url, headers=HEAD, timeout=300)
    pub.raise_for_status()
    rec = pub.json()
    out = {
        "concept_doi": rec.get("conceptdoi"),
        "deposition_id": rec["id"],
        "doi": rec.get("doi"),
        "doi_url": rec.get("doi_url"),
        "files": [
            {"name": f.get("filename") or f.get("key"), "size": f.get("size"), "checksum": f.get("checksum")}
            for f in rec.get("files", [])
        ],
        "html": rec.get("links", {}).get("html"),
        "state": rec.get("state"),
    }
    print(json.dumps(out, indent=1))

    state_path = "dist/zenodo_depositions.json"
    state = json.load(open(state_path))
    state["P10_v32"] = out
    json.dump(state, open(state_path, "w"), indent=1, sort_keys=True)


if __name__ == "__main__":
    main()