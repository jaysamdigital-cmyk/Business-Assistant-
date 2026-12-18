# Repository assessments (2026-12-18)

Cloned at depth 1 and read locally. Script counts are .py/.js/.ts/.sh files. "Last commit" is the newest commit on the default branch at clone time.

| Repo | Licence | Last commit | Skills | Scripts / hooks | Key finding | Decision |
|---|---|---|---|---|---|---|
| anthropics/knowledge-work-plugins | Apache-2.0 | 2026-12-18 (92decd0) | 256 across plugins | 26 / plugin hooks only in partner plugins | Official. `small-business` plugin (v1.35.4, 44 skills) is UK/GBP-aware, every external action gated, "absent is not zero" and untrusted-content rules. `sales`, `finance`, `marketing` plugins are CRM/enterprise-oriented | **Install `small-business` plugin** (project scope, pinned) |
| anthropics/skills | Per-skill (Apache-2.0; docx/pptx/xlsx/pdf source-available) | 2026-12-04 | 20 | 80 / 0 | docx, xlsx, pdf, pptx already available as built-in Anthropic skills in this environment | No install (already available) |
| coreyhaines31/marketingskills | MIT | 2026-12-17 (90606af) | 53 | 291 (71 vendor CLIs, optional) / 0 | Best-in-class marketing and prospecting instructions, versioned, per-skill evals, strong compliance (no scraping, source URL + date). Contains disclosed partner promotions (◆) and maintainer-built tools | **Vendor 10 instruction-only skills** (no scripts) |
| TheCraigHewitt/sales-skills | MIT | 2026-03-24 | 21 | 1 / 0 | Good sales craft, but **repo moved** (now TheCraigHewitt/skills) so this copy is unmaintained; B2B SaaS and USD framing; recommends lookalike domains + warm-up tools | Not installed (duplicate, stale). Revisit new repo at quarterly review |
| AgriciDaniel/claude-seo | MIT | 2026-12-16 (tag v3.0.0) | 38 | 330 / 3 hooks | Deepest SEO tool; tests, PRIVACY.md (no telemetry), SSRF-safe URL policy. Hooks only block or ask (never auto-allow), reviewed. Plugin name fails current `claude plugin validate` (reserved "claude-" prefix) but installs | **Install plugin** pinned to v3.0.0 |
| mvanhorn/last30days-skill | MIT | 2026-12-18 | 1 | 677 / 1 | Social listening across Reddit, X, YouTube etc. First-run setup installs extra CLIs; several sources need paid keys (ScrapeCreators, treg). Heavy for our need | Not installed; candidate for founders' own machine for Reddit demand discovery |
| apify/agent-skills | Apache-2.0 (README; no LICENSE file) | 2026-12-03 | 8 | 13 / 0 | Needs Apify account + token (paid, free monthly credit); Google Maps/LinkedIn actors raise terms-of-service risk; sends telemetry user-agent | Not installed |
| firecrawl/skills | ISC | 2026-12-18 | 289 (mostly docs) | 0 / 0 | Instructions for Firecrawl API (paid, free tier). Would solve per-host network limits for lead verification | Not installed; **proposed** if founders approve a free-tier key |
| cmj-hub/claude-prospect-list | MIT | 2026-10-26 (202787c) | 1 | 4 / 0 | `who-to-contact`: refuses title-only lists, requires a checkable signal; stdlib scorer, no network; tests included. Upsells companion packs | **Vendor** (we ignore companion-pack prompts) |
| aiagentwithdhruv/skills | MIT | 2026-07-14 | 40 | 78 / 0 | Personal automation (Instantly, Skool, Mac control, Upwork auto-apply, Apify lead scraping). Bulk scraping and auto-applying conflict with our rules | Rejected |
| alirezarezvani/claude-skills | MIT | 2026-12-03 | 502 | 963 / 63 | Huge, publishes trigger-reliability results (VERIFIED.md). Finance scripts are stdlib but USD-hard-coded and enterprise-oriented; tested in T7 | Not installed (size, duplication) |
| AgriciDaniel/claude-ads | MIT | 2026-12-13 | 34 | 146 / 19 | Comprehensive ads audits; Jaspa runs no ads yet and Studio already has `ads-campaigns` | Deferred to Studio when ads start |
| semrush/skills | Apache-2.0 | 2026-10-20 | 8 | 0 / 0 | Good workflows but require a paid Semrush subscription + MCP | Not installed |
| googleworkspace/cli | Apache-2.0 | 2026-12-15 | 95 | 7 / 0 | Community CLI now superseded by Google's official `gwscli`; Gmail, Drive and Calendar connectors already connected here | Not installed |
| ComposioHQ/awesome-claude-skills | Mixed / none at root | 2026-07-24 | 864 (list) | 65 / 0 | A directory, partly routing to Composio's paid platform. Used for discovery only | Not installed |

## Discovered beyond the shortlist (claude.ai plugin directory search, 2026-12-18)
| Plugin | Publisher | Note |
|---|---|---|
| Small Business (Anthropic) | Anthropic, directory-reviewed | Same as above; founders can also enable it in claude.ai for chat use |
| Marketing (Anthropic) | Anthropic | Overlaps marketingskills; CRM/Ahrefs/Similarweb connectors. Not needed now |
| Marketing Prompt Hub Skills | Community | 24 skills with guardrails (claims-guard, slop-guard, honest-review-rules). Worth a look at quarterly review |
| Windsor.ai, Hyper Marketing, dataslayer | Partner/community | Paid data platforms; revisit when ads and analytics exist |
| Poptin/Automations.app email and Webflow packs | Partner | Include vendor promotion; not relevant (no Webflow, no list yet) |
