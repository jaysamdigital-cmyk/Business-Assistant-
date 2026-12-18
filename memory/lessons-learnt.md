# Lessons learnt

- 2026-12-18 · The Vercel preview URL is not reachable from cloud sessions (network allowlist). Read site content from the Website-Build repo instead, or add the host to the environment's allowed hosts.
- 2026-12-18 · Web search tool is US-centric; for UK leads prefer direct sources (Companies House, Google Maps by hand, UK directories, r/smallbusinessuk) and verify each one by visiting the business's own site.
- 2026-12-18 · Both preview URLs (git-claude-signal-site and g1es8ujma deployments) redirect to Vercel's login (Deployment Protection / Vercel Authentication). Only signed-in Vercel team members can see the site; prospects and this assistant cannot. To let the assistant audit it: generate a "Protection Bypass for Automation" secret in Vercel (Project → Settings → Deployment Protection) and save it as a network secret, or share a time-limited shareable link. Never send prospects a protected preview link.
