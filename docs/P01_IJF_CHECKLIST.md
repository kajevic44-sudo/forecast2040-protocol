# P01 to the International Journal of Forecasting: what to do, in order

## Before anything

Decline the Elsevier transfer offer for TFS-D-26-12006. On the transfer page choose "Decline all". The paper must go to a forecasting journal, and the offer contains none.

## The files

The anonymised manuscript is papers/P01_IJF_manuscript.md, rendered as dist/submissions/P01_IJF_manuscript.pdf. It carries no name, no affiliation, no ORCID, no email and no repository link. The abstract is 139 words and there are six keywords.

The title page is docs/P01_IJF_TITLE_PAGE.md, rendered as dist/submissions/P01_IJF_TITLE_PAGE.pdf. It carries the author, the affiliation, the corresponding author, the declarations and the five suggested reviewers.

The cover letter is docs/P01_IJF_COVER_LETTER.md, rendered as dist/submissions/P01_IJF_COVER_LETTER.pdf. It is pasted into the comments box, not uploaded.

The highlights are in docs/P01_IJF_HIGHLIGHTS.md.

## The submission, step by step

Go to https://www.editorialmanager.com/IJF and sign in with Continue with Elsevier, the same account as TFS.

Choose Submit New Manuscript. Article type: Research Paper.

Paste the title. Paste the abstract from the manuscript, the 139 word version. Paste the six keywords.

Upload in this order: the anonymised manuscript as the main document, the title page as a separate file marked Title Page, and the highlights as Highlights.

Author details: Armin Kajevic, Independent researcher, Ingolstadt, Germany, armin.kajevic@outlook.de, ORCID 0009-0004-1241-8313. Do not add a second affiliation.

Suggested reviewers: the five names on the title page. The system asks for names, emails and fields. If an email is unknown, the field can be left empty and the editor will find the person.

Declarations: no competing interests, no funding, data and code available at the repository, generative AI used for language editing and limited technical assistance on code.

Comments to the editor: paste the cover letter.

Build the PDF preview and read it once. Confirm that the word Kajevic appears nowhere in the anonymised file, that the repository link appears nowhere, and that the abstract is the short one.

Submit. Write the manuscript number into docs/SUBMISSION_PROGRESS.md the same day.

## After submission

Update the sentence in the CV, in the research statement, in the professor email pack and in the dissertation from "prepared for submission" to "under review at the International Journal of Forecasting", with the new manuscript number. Rebuild the two PDFs of the professor pack and the dissertation render.

## Why this journal, in one paragraph for the record

The associate editor at TFS wrote that the work may be better suited to a journal specialising in forecasting methodology. The International Journal of Forecasting is that journal, it is published by the same house, it already published the M3 and M4 competitions that the paper engages with, and its readership treats pre-registration, two-way clustering and conformal intervals as ordinary instruments rather than as foreign ones.

## The rules this package was built against

Source: https://www.sciencedirect.com/journal/international-journal-of-forecasting/publish/guide-for-authors, read 11 December 2026.

Double anonymized review, so the manuscript carries no author details and the title page is a separate file. Abstract of 100 to 150 words, which is why the 380 word abstract of the TFS version was cut to 139. At least five keywords, and the journal publishes a preferred keyword list. Four to six suggested reviewers outside the author's institution. A complete data set or instructions for obtaining it, with code encouraged. A competing interests statement even when there is nothing to declare. Disclosure of papers published or under review that rest on similar methods or data, with an explanation of how they differ.

## What changed after the review of 13 December 2026

The first version of the anonymised manuscript still carried the repository address, which contains the account name, on the data availability page. It is now replaced by a statement that the package accompanies the submission and that its public location is withheld to preserve double anonymized review, with the editors holding the archive. A reader can still reproduce everything, because the package itself is uploaded as supplementary material rather than linked.

The title page now carries a short section on related papers and prior dissemination. It names the German-only working paper, the concept DOI, the TFS desk rejection and what the panel adds. That satisfies the journal's requirement to disclose papers built on similar methods or data, and it keeps the disclosure off the file that reviewers see.

The check to run before submitting is one command on the rendered PDF: pdftotext on the manuscript and search for the surname, the ORCID, the word Zenodo and the word GitHub. The only hit must be the IEA Global EV Outlook reference.
