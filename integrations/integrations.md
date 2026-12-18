# Integrations and tools

Status key: **Live** (configured and verified in a session) · **Available** (tool exists in this assistant's environment, no Jaspa data yet) · **Proposed** · **Blocked**.

| Tool | Status (2026-12-18) | Use | Next step |
|---|---|---|---|
| GitHub (Business, Studio, Website-Build) | Business: reads work, **push refused** (Claude GitHub App lacks access to this repo) | Records, briefs | Founders: grant the Claude GitHub App access to Business-Assistant- |
| Gmail | Available (connected; no Jaspa mail found) | Enquiry triage, outreach drafts (drafts only, founders send) | Confirm which mailbox is Jaspa's |
| Google Drive | Available (no Jaspa files) | Private finance sheet, client folders | Create "Jaspa Business (private)" folder |
| Google Calendar | Available | Follow-up and deadline reminders, call prep | Founders approve use |
| Vercel | Website hosting (verified). Previews are behind Vercel Authentication (login wall) | Previews, env vars | Preview hosts now allowed in the cloud environment; still need a protection-bypass secret or a shareable link to audit |
| Cal.com | Proposed (free) | Booking link on site | Founders create account |
| Formspree | Proposed (free tier) | Site contact form | Founders create account |
| Google Search Console + GA4 / Vercel Analytics | Proposed | Site performance, keywords | After production domain is live |
| Google Business Profile | Proposed | Local SEO | Needs an address or service area |
| Meta Business Suite | Proposed | Instagram scheduling and insights | When Instagram account exists |
| Buffer / Metricool | Proposed (free tiers) | Scheduling across IG, LinkedIn, TikTok | Pick one after platforms approved; Studio also documents Postiz (self-hosted) |
| Stripe | Proposed | Deposit payment links | When first proposal is accepted |
| CRM | Not needed yet | CSVs in `sales/` are enough under ~100 active leads | Revisit at month 3 (HubSpot free or Attio) |
| Studio lead-gen `prospect.py` | Available (in Studio, tested on local sites only) | Lead audits and pitch drafts | First live run on verified leads |
| Studio business-ops `bizdocs.py` | Available (tested) | Quotes, proposals, invoices | Fill `agency.yaml` with real company details |
| Firecrawl (free tier) | Declined 2026-12-18 (founders verify in browser) | Fetch prospect pages for lead verification from cloud sessions | Founders approve; key saved as a network secret |
| Companies House API (free key) | Proposed | Verify limited-company status for PECR | Founders create free key; stored as a network secret, never in git |

Never mark a row Live until a session has used it successfully with Jaspa data.
