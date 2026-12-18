# Lead verification (founders, in a normal browser)

Decision 2026-12-18: founders verify leads by hand; no paid fetch API. The assistant finds signals and prepares this list; a lead only moves to **Qualified** after these checks.

For each lead in `leads.csv` with status "Signal found":
1. **Open the source link.** Is the signal still true and current (role still open, raise still live, tender deadline not passed)? If not: status `Lost`, reason "signal expired".
2. **Find the business's own website.** Put it in `website`.
3. **Copy a contact route the business published** (contact page email, named founder email on their own site, enquiry form). Put it in `contact_method` and the page URL in `contact_source_url`. Never guess an address.
4. **Companies House** (find-and-update.company-information.service.gov.uk): search the legal name (often different from the brand; check the site footer or terms page). Limited company/LLP → note the company number in `legal_entity_check`. Sole trader or no record → "consent needed: do not cold email" (use a warm route or leave it).
5. **Decision maker** (optional): a name published on their own site or press. No LinkedIn scraping.
6. Set status `Qualified` and tell the assistant: it then finalises the outreach draft for your approval.

About 4 minutes per lead. Batch them: verify on Monday, send Tuesday.

## Current batch (2026-12-18)
| Lead | What to check first |
|---|---|
| L-0001 Oatsu | Website and contact page; legal company name in the site footer; whether the Crowdcube raise is still live |
| L-0002 Kostüme | Whether the raise has closed; website contact |
| L-0003 OMNES | Job listing still open (closes 29 Dec); how they want applications or contact |
| L-0004 Glassworks | Listing still open; company website |
| L-0005 Rutland County Council | Notice 095616-2026 deadline on Find a Tender; if closed, mark Lost and note "heritage tenders" as a future source |
