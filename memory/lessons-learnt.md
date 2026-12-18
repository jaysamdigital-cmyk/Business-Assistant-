# Lessons learnt

- 2026-12-18 · The Vercel preview URL is not reachable from cloud sessions (network allowlist). Read site content from the Website-Build repo instead, or add the host to the environment's allowed hosts.
- 2026-12-18 · Web search tool is US-centric; for UK leads prefer direct sources (Companies House, Google Maps by hand, UK directories, r/smallbusinessuk) and verify each one by visiting the business's own site.
- 2026-12-18 · Both preview URLs (git-claude-signal-site and g1es8ujma deployments) redirect to Vercel's login (Deployment Protection / Vercel Authentication). Only signed-in Vercel team members can see the site; prospects and this assistant cannot. To let the assistant audit it: generate a "Protection Bypass for Automation" secret in Vercel (Project → Settings → Deployment Protection) and save it as a network secret, or share a time-limited shareable link. Never send prospects a protected preview link.
- 2026-12-18 · Lead discovery works via web search; lead verification does not from the cloud: Find a Tender, Glassdoor and Business of Fashion block automated requests (site-side 403). Do not try to get around bot protection. Verification is a founder browser task (about 20 minutes for 5 leads) unless a fetch API (Firecrawl free tier) is approved.
- 2026-12-18 · The Studio seo-audit masked a wrong canonical domain because of its --site-url rewrite; claude-seo caught it. Use claude-seo for anything that matters.
- 2026-12-18 · Crowdfunding roundups (TechRound weekly) are a clean source of dated, public demand signals for product brands.
- 2026-12-18 · Cold email: no attachments on first touch; offer the audit instead.
- 2026-12-18 · Four site designs on four branches split the effort. Signal (newest, most polish) scores 54 on mobile speed; Orbit scores 99. Pick one before more design work.
