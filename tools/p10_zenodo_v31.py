import json
import os
import requests

BASE = "https://zenodo.org/api/deposit/depositions"
TOKEN = open("/home/ubuntu/.zenodo_token").read().strip()
HEAD = {"Authorization": "Bearer %s" % TOKEN}
PARENT = 24976665  # version 3.0 deposition, concept 10.5281/zenodo.24937832

FILES = [
    "dist/P10_v3.1.pdf",
    "dist/P10_v3.1.docx",
    "dist/P10_v3.1_support.zip",
]

DESCRIPTION = """
<p>This paper builds a dated register of ownership transitions in the German automotive industry between 1937 and 2026 and applies the capital cycle framework to it. The register records 38 ownership events and 25 contextual rows for Volkswagen, its predecessor and its main peers, each with a date, a source and a classification into state, family, strategic, mixed, institutional and foreign state-linked owners. A concentration ladder reports the bounds of the Herfindahl index and the effective number of owners for the Volkswagen group in 2026.</p>
<p>The empirical section relates a long-run ownership concentration series to the share of the German equity market held by the largest listed companies. The primary estimate is a slope of -1.020070 with a HAC(5) standard error of 0.313959, z of -3.249054 and p of 0.001158 on 123 annual observations, with R squared of 0.092166. The association is not robust to the removal of the war years: with 1914 to 1918 and 1939 to 1945 excluded, n is 108, the correlation is 0.033237 and the slope is 0.241602 with p 0.701068. The paper states this openly and treats the full-series result as an artefact of two world wars rather than as a structural law.</p>
<p>Inference is reported with HAC standard errors at 1, 3, 5 and 10 lags and with a block bootstrap over block lengths of 5, 10, 15 and 20 years, 5,000 replications, seed 20261208. Rolling windows of 40 calendar years give 103 estimates, of which 78.64 percent are negative, with a median of -0.198154.</p>
<p>Version 3.1 withdraws the n_eff = n/5 correction, the Fisher interval and the power calculation used in version 3.0, because they assumed an effective sample size the data cannot support. They are replaced by the lag and block-length sensitivity reported in Appendix A2.</p>
<p>Code, data, the register and all outputs are included in the support archive and in the public repository. Every number in the paper is reproducible from the archive.</p>
"""

META = {
    "metadata": {
        "title": "Ownership transitions in the German automotive industry, 1937 to 2026: a dated event register and an exploratory capital-cycle application",
        "upload_type": "publication",
        "publication_type": "preprint",
        "publication_date": "2026-12-08",
        "version": "3.1",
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
    state["P10_v31"] = out
    json.dump(state, open(state_path, "w"), indent=1, sort_keys=True)


if __name__ == "__main__":
    main()