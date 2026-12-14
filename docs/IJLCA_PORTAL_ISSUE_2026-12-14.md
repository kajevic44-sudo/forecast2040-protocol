# IJLCA Editorial Manager, attachment defect, 14 December 2026

## What happens

The submission JLCA-S-26-01377 (P02, version 3.4, Original Paper) reaches the Attach Files step. The manuscript file P02_IJLCA_v34.docx uploads and appears in the file list with its size and date. The item type for that row stays at the placeholder value, and every attempt to set it is lost:

1. Choosing Manuscript in the row dropdown fileType_239389 and clicking Update File Order shows Manuscript in the dropdown until the page is left, then the row reverts to Choose.
2. The bulk control (Change Item Type of all .docx files to Manuscript, Change Now) behaves the same way.
3. Re-entering the draft through Incomplete Submissions always shows every row back at Choose.
4. Pressing Proceed moves to General Information, where the progress bar reports Attach Files as missing, which means the validation does not see a Manuscript item.

The same behaviour appears in the earlier draft JLCA-S-26-01372, which was started manually on 13 December, and in five further drafts created while testing. The defect is therefore not specific to one draft or to one browser session.

## Why it blocks submission

The journal requires one file of item type Manuscript before a PDF can be built. Without a saved item type the wizard cannot build the PDF, and the submission cannot be completed from the author side.

## What is ready

- Manuscript, double spaced, line numbered, with title page: dist/submissions/P02_IJLCA_v34.docx
- Rendered PDF for reference: dist/P02_IJLCA_v34.pdf
- Supplementary archive: dist/P02_v3.4_support.zip (data, code, two figures, README)
- Cover letter: dist/submissions/P02_IJLCA_cover_letter.pdf
- Fields prepared: title, 328 word structured abstract, six keywords, author details, ORCID 0009-0004-1241-8313, data availability with Zenodo DOI 10.5281/zenodo.25169449

## Message to the editorial office

Subject: Editorial Manager, item type cannot be saved at the Attach Files step, submission JLCA-S-26-01377

Dear Editorial Office,

I am preparing the submission of an Original Paper, manuscript number JLCA-S-26-01377, and I cannot complete the Attach Files step in Editorial Manager.

The manuscript file uploads correctly and appears in the file list. However, the item type for the file cannot be saved. When I choose Manuscript in the row dropdown and press Update File Order, the selection is shown for a moment and then reverts to Choose. The bulk option Change Item Type of all .docx files to Manuscript behaves in the same way. When I press Proceed, the progress bar reports Attach Files as missing, and the system will not build the PDF because no file is registered as the Manuscript item.

The behaviour is identical in a second draft that I started from the Author Main Menu, and it persists after signing out and back in, in two browsers. I have not been able to find a workaround from the author side.

Could you either correct the item type on the attached file in the draft, or advise how to proceed. If the portal cannot accept the file, I would be grateful if the manuscript could be received by email and entered by the editorial office.

The files are ready: the manuscript in Word with the title page, the supplementary archive with data and code, and the cover letter.

Thank you for your help.

Kind regards,

Armin Kajevic
Independent researcher, Ingolstadt, Germany
armin.kajevic@outlook.de
ORCID 0009-0004-1241-8313
