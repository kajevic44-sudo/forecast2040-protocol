# Two actions that need the author's own browser, 14 December 2026

Everything else is ready. These two steps cannot be completed from an automated browser: the journal registration is rejected by the portal's bot protection, and SSRN answers automated requests with a Cloudflare challenge. Both take a few minutes in a normal browser.

## 1. IJLCA account at Editorial Manager

Open https://www.editorialmanager.com/jlca/ and click Register.

Enter exactly these values:

- User name: arminkajevic
- Password: the usual one used for the Elsevier accounts
- Title: Mr
- Given name: Armin
- Family name: Kajevic
- Degree: MSc
- E-mail: armin.kajevic@outlook.de
- Position: Independent Researcher
- Institution: type Technische Hochschule Ingolstadt and pick the first suggestion (Ringgold 64382)
- City: Ingolstadt
- Postal code: 85049
- Country: Germany
- Available as a reviewer: No
- Personal classifications: select Data availability and data quality, Uncertainties in LCA, Carbon footprinting, Policies and support in relation to LCA, then click Add and Submit
- Personal keywords: life cycle assessment, lithium-ion battery, carbon footprint, uncertainty

After Submit, the portal sends a verification e-mail to armin.kajevic@outlook.de. Open it and click the link. Then the account is active.

When that is done, the submission itself needs no further work from the author: the manuscript, the title page and the cover letter are in dist/submissions, the title, the 328-word structured abstract and the six keywords are fixed, and the submission can be completed in one session.

## 2. SSRN revision to P05 version 2.8

Sign in at https://hq.ssrn.com/ and open My Papers in the left menu. The earlier address hq.ssrn.com/MyPapers.cfm returns 404 because SSRN has moved the page.

The paper is at https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7769139.

Open the paper entry and choose Submit a Revision. Upload the file P05_v28.pdf, which is also available for download at

https://files.manuscdn.com/user_upload_by_module/session_file/310519663270292736/cwFSeHvJhMPgUPyu.pdf

Then paste the title, the 270-word abstract and the keywords from docs/SSRN_UPDATE_PACK.md, set the version note to version 2.8 dated 14 December 2026, and give the DOI 10.5281/zenodo.25169260 in the acknowledgements or the version note field.

If the paper still shows as under review by SSRN staff, the revision button appears only after the paper is posted. In that case the revision waits, and the version DOI already resolves at Zenodo.

## What is already done

P02 version 3.4 is on Zenodo under DOI 10.5281/zenodo.25169449 and the files for the journal are built. P05 version 2.8 is on Zenodo under DOI 10.5281/zenodo.25169260, in GitHub release v1.3.27, and the SSRN pack is written. P01 and P10 are untouched while they are under review.
