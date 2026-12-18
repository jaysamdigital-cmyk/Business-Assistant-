# Sales system

## Pipeline stages (`pipeline.csv` → `stage`)
New lead → Qualified → Contacted → Responded → Discovery call → Proposal sent → Negotiation → Won / Lost / Future.
Every row that is not Won/Lost must have `next_action` and `next_action_date`. Win/loss reasons are mandatory when closing.

## Lead rules (`leads.csv`)
- `contact_method` must be published by the business itself; `contact_source_url` is the page it was taken from.
- `legal_entity_check`: Companies House number if a limited company (UK cold email allowed under legitimate interests); "sole trader: consent needed" otherwise (do not cold email).
- Deduplicate by website domain before adding.
- Score out of 10: fit with niche (0 to 3) + visible need (0 to 3) + ability to pay (0 to 2) + reachability (0 to 2).
- Check `suppression.csv` before drafting.

## Verification
Founders verify every lead in a browser before it is Qualified: `lead-verification.md`.

## Cadence
Day 0 personalised email · day 4 short follow-up adding one new useful point · day 11 close-the-loop · then stop.

Files: `outreach-templates.md`, `discovery-call.md`, `objections.md`, `warm-network.md`.
