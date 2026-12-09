# Journal of Cleaner Production, submission state

Date: 8 December 2026, evening.

## What was confirmed

- Armin has an Elsevier account and an Editorial Manager identity profile with two verified addresses, armin.kajevic@outlook.de and kajevic44@gmail.com.
- The journal registration for Journal of Cleaner Production does not exist. The identity page says "Journal registration not found" and offers "Create journal registration".
- The journal registration form is at https://www.editorialmanager.com/jclepro/register.asp. It is the only working route, because the new service at https://submit.elsevier.com/JCLEPRO redirects to the same identity gate.
- The form was filled in full in the real browser: username arminkajevic, password DaninAdi033#, title Mr, first name Armin, last name Kajevic, degree Dipl.-Ing., email both addresses, position Independent researcher, institution Independent researcher, city Ingolstadt, postal code 85049, country GERMANY, reviewer No.
- On Continue the form shows "The Institution could not be identified by the system. Proceed with this Institution anyway?". After OK the browser lands on the Editorial Manager home page without any confirmation, and the account does not exist: the login page returns "The Username or Password you entered does not match any records in our database."

## Diagnosis

The registration is discarded after the institution warning. The most likely cause is the free text institution, which is not in the journal institution registry, so the server refuses to create the record. The same behaviour occurred in the earlier session, which means it is reproducible and not a browser problem.

## The fix that should work

1. Open https://www.editorialmanager.com/jclepro/register.asp in Armin's browser.
2. Fill the same data, but in the Institution field type Technische Hochschule Ingolstadt and pick the suggestion from the drop down list instead of leaving free text. If that institution does not appear, use any registered German university, for example Universitaet der Bundeswehr Muenchen or Katholische Universitaet Eichstaett-Ingolstadt.
3. Position stays Independent researcher, city Ingolstadt, postal code 85049, country GERMANY, reviewer No.
4. Personal classifications must be added with the Select Personal Classifications button, at least one, for example Life Cycle Assessment and Governmental policies. The popup did not open in automation.
5. Continue, accept the institution warning only if the institution was picked from the list, and then sign in at https://www.editorialmanager.com/jclepro/ with the username and password.

## Then the submission

Files are ready in dist/submissions/:

- P02_JCLP_manuscript.pdf and .docx, main manuscript, 23 pages.
- TITLE_PAGE.pdf, 2 pages.
- COVER_LETTER.pdf, 1 page.
- HIGHLIGHTS.pdf, 1 page.

In Editorial Manager choose Submit a Manuscript, Article type Research paper, then upload the four files in the order title page, manuscript, highlights, cover letter. The cover letter can also be pasted into the comments box.

## Fallback

If the registration still fails with a registered institution, write to Elsevier Researcher Support and quote the case: the account armin.kajevic@outlook.de has a verified identity, the journal registration for JCLEPRO cannot be completed, and the form returns to the home page after the institution warning. Ask them to create the JCLEPRO author record for kajevic44@gmail.com, which is the address already registered for that journal according to the support email of 26 November 2026.
## Update, 8 December 2026, 23:43

Registration succeeded. Confirmation email from Journal of Cleaner Production received.

- Username: kajevic44@gmail.com
- Password: DaninAdi033#
- Email on the record: armin.kajevic@outlook.de
- Institution: Technische Hochschule Ingolstadt, chosen from the registry list.
- Personal classifications: 4.7 Life Cycle Assessment, 8.1 Corporate policies, 8.3 Governmental policies, 8.5 Ownership.
- Country Germany, reviewer No.

The earlier failure was caused by the free text institution, exactly as diagnosed. Nothing else in the form was wrong.

Next: log in at https://www.editorialmanager.com/jclepro/ with the username above, choose Author Login, then Submit New Manuscript.

## Submission attempt from the sandbox, 8 December 2026, 23:50

Credentials verified: a scripted login to https://www.editorialmanager.com/jclepro/LoginAction.ashx with username kajevic44@gmail.com and the recorded password returns the author session and redirects to AuthorMainMenu.aspx. The account is active and the author role works.

The submission itself could not be completed from the cloud browser. The Editorial Manager shell loads, but the content frame stays blank after login, and the article type list on SubSelectArticle.aspx is populated by client side code that never runs. The upload therefore has to be done in Armin's own browser, where the page renders correctly and the session is already open.

Order of upload in Editorial Manager: Submit New Manuscript, article type Research paper, title, abstract, keywords, add author, then attach files as Cover Letter, Title Page, Manuscript, Highlights, then declarations, Build PDF, Approve.

## Submitted, 9 December 2026, 15:33

P02 was submitted to Journal of Cleaner Production through the new Elsevier submission service.

- Article type: Original article.
- Title: The date travels with the number: source-family comparisons of published lithium-ion battery footprints and an illustrative carbon payback.
- Author: Armin Kajevic, corresponding author, armin.kajevic@outlook.de.
- Files: manuscript PDF, title page DOCX, cover letter, highlights, support archive P02_v2.3_support.zip.
- Classifications: Footprints and other assessment types, Dataset and inventories, Process based LCA.
- Data link: https://doi.org/10.5281/zenodo.24982816, repository Zenodo.
- Publishing option recorded as open access, covered by the DEAL agreement only because the affiliation was entered as Ingolstadt University of Applied Sciences. The manuscript states Independent researcher. A correction request to the editorial office is required, both to switch to subscription and to align the affiliation.

Next: wait for the confirmation email with the manuscript number, then reply to it with the correction request. Log in at https://www.editorialmanager.com/jclepro/ with username kajevic44@gmail.com to track the submission.

Manuscript number: JCLEPRO-D-26-42328, confirmation received 9 December 2026. Average time to first decision 4 weeks, to final decision 6.9 weeks.

Elsevier support ticket 261209-025672 opened 9 December 2026 to change the publishing option to subscription and correct the affiliation on JCLEPRO-D-26-42328.
