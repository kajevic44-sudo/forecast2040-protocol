# Portals and source checks, 14 December 2026

## IJLCA submission portal

The journal does not use SNAPP for submission. The Springer journal page carries the button "Submit your manuscript" pointing to Editorial Manager:

https://www.editorialmanager.com/jlca/

The SNAPP address https://submission.springernature.com/new-submission/11367/3 returns Not Found, so it must not be used.

Editorial Manager pages: default.aspx, login.ashx, PreRegistration.aspx, submit_manuscript.asp.

## SSRN

The direct address https://hq.ssrn.com/MyPapers.cfm returns 404. Sign in at https://hq.ssrn.com/ and use the My Papers item in the left navigation of the user home page. The paper page is https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7769139.

SSRN is retiring Research Paper Series collections during 2026, which is why some legacy paths no longer resolve.

## ICCT table 1, checked 14 December 2026

Source: https://theicct.org/wp-content/uploads/2021/06/EV-life-cycle-GHG_ICCT-Briefing_09022018_vF.pdf

The table reports Ambrose and Kendall 2016 as 194 to 494 kilograms of carbon dioxide equivalent per kilowatt hour, and Dunn et al. 2016 as 30 to 50. The dataset values of 344 and 40 are the midpoints of those ranges. The Ambrose and Kendall abstract confirms the range 194 to 494.

## Journal requirements, checked 14 December 2026

Source: https://link.springer.com/journal/11367/submission-guidelines

Structured abstract maximum 400 words: Purpose 75, Methods 125, Results and discussion 125, Conclusions 75. Six to eight keywords. Original research guideline 12 layout pages, explicitly not strict. References author and year in parentheses, list alphabetized. Manuscript in Word.

## IJLCA Editorial Manager, working notes

Account: arminkajevic, created 14 December 2026, ORCID not yet linked in the profile. The login form sits in a frame named login (login.asp). The author menu is in the frame named content. The whole application runs in a frameset, so every action has to target the content frame.

Draft submission number JLCA-S-26-01372, begun 13 December 2026, status Incomplete. Resume from Incomplete Submissions, then the link whose href contains submit_revision.asp.

Article type page: select ddlArticleType (Original Paper has value 2), then the button id proceedButton, which posts back through __doPostBack.

Attach files page: the item type selector ddSubmissionItemType is inside a container with display none until a file is chosen. Item types are Manuscript (6), Figure (7), Table (8), Supplementary Material (1000000002), Authorship change form (1000000005), LaTeX supporting files (1000000007) and Link(s) to supporting data (1000000009). The visible Browse button is btnChooseFiles and it calls fileInput.click(), so the upload has to be driven with a file chooser event. The confirm button is btnSubmit, Attach This File. The journal has no separate Title Page item type, so the manuscript DOCX, which already carries the title page, is the single manuscript file.
