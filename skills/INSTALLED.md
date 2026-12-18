# Installed skills register

Last updated: 2026-12-18. Evidence: `skills-evaluation/`. Only change this list after a test (see `ops/quarterly-skills-review.md`).

## Plugins (declared in `.claude/settings.json`, project scope, pinned)
| Plugin | Version / pin | Source | Licence | Responsibilities | Dependencies | Known limitations |
|---|---|---|---|---|---|---|
| small-business | 1.35.4, commit 92decd0c4cfae68da96a7a8d3713f252750f1ee8 | anthropics/knowledge-work-plugins | Apache-2.0 | Outreach drafting (`outreach-composer`), proposals (`proposal-builder`), daily/weekly briefs (`monday-brief`, `business-pulse`, `marketing-monday`), cash (`cash-flow-snapshot`, `close-month`, `invoice-chase`), lead triage, speed-to-lead, review replies | Works from CSV/conversation; deeper with Gmail, Calendar, Drive (connected) and Stripe/Xero/Shopify (not connected) | US-leaning skills (payroll, 1099, tax-prep) are irrelevant: ignore them. Lead-finder assumes existing customers. Declares many optional connectors; none is activated without approval |
| claude-seo | 3.0.0 (tag v3.0.0) | AgriciDaniel/claude-seo | MIT | Technical and on-page SEO audits, local SEO, schema, sitemaps, AI search visibility, content briefs | Python 3.11 to 3.14 with requests, beautifulsoup4, lxml (+ Playwright for rendering). Optional paid: DataForSEO (not enabled) | Hooks: PreToolUse guard on file tools, PostHog and DataForSEO (blocks or asks only; never auto-allows; reviewed). Plugin name uses reserved "claude-" prefix: `claude plugin validate` fails, install works; may break in a future Claude Code. Local builds need `CLAUDE_SEO_LOCAL_TARGETS=localhost:3000` |

## Vendored skills (`.claude/skills/`, copied with LICENSE, no executable code except who-to-contact's scorer)
| Skill | Version | Source commit | Responsibility | Limitations |
|---|---|---|---|---|
| prospecting | 1.9.0 | coreyhaines31/marketingskills 90606af7 | Lead discovery method (demand-signal branch), compliance | Tool tables mention paid/partner tools (◆ disclosed): don't sign up without approval |
| cold-email | 2.3.2 | same | Deliverability and compliance reference for outreach; drafting is `outreach-composer` | US/SaaS examples; our UK PECR rules override |
| competitor-profiling | 2.1.9 | same | Competitor research | |
| copywriting | 2.4.1 | same | Website and sales copy | |
| social | 2.7.1 | same | Platform strategy, captions, listening | Contains curl recipes for public APIs (reference only) |
| lead-magnets | 2.1.5 | same | Teardown/audit offers | |
| offers | 1.0.6 | same | Offer design (founding-client offer, packages) | |
| marketing-plan | 1.2.8 | same | Monthly/quarterly plans | Mentions `agent-browser` install: not approved |
| launch | 2.3.0 | same | Campaigns and launches | |
| customer-research | 2.0.9 | same | Interviews, review mining, ICP evidence | |
| who-to-contact | (no version), 202787cd | cmj-hub/claude-prospect-list | Gate: a lead needs one checkable signal before it gets a slot | Format check only; ignore its prompts to install companion packs |

| jaspa-leads | founder-authored, 2026-12-18 | Uploaded by the founders | **Primary lead workflow**: Reddit-first fresh demand, agency overflow, tenders, evidence-based prospects, verification labels, copy-ready replies in chat | Reddit and most job boards are outside the cloud allowlist or block automated access, so live checks may fail: the skill then reports the access limitation, as designed. Writes no records |

Context files these skills read: `.agents/product-marketing.md`, `brand-config.json`.

## Already available, not installed here
Anthropic document skills (docx, xlsx, pdf, pptx) and deep-research are built into this environment. Gmail, Google Calendar and Google Drive connectors are connected (read/draft only by our rules).

## Studio skills (stay in Studio, used via briefs)
lead-gen (`prospect.py` audits, gig packs), business-ops (`bizdocs.py`: quotes, proposals, invoices, ledger), seo-audit (fast pre-launch check), analytics-report, ads-campaigns, email-marketing, plus all production skills.

## Responsibility map (one primary skill per job)
| Job | Primary | Support |
|---|---|---|
| Find leads | **jaspa-leads** | prospecting (method), who-to-contact (gate), Studio lead-gen (site audits) |
| Write outreach | small-business outreach-composer | cold-email (deliverability, compliance) |
| Proposals and quotes | small-business proposal-builder | Studio business-ops (PDF documents) |
| Campaigns and content | launch + social | lead-magnets, offers, copywriting |
| SEO | claude-seo | Studio seo-audit (quick check) |
| Competitors | competitor-profiling | small-business marketing-monday (weekly watch) |
| Daily/weekly reports | `ops/daily.md` + small-business monday-brief rules | business-pulse |
| Finance | small-business cash-flow-snapshot | `finance/tools/project_margin.py`, Studio business-ops ledger |

## Not installed (and why): see `skills-evaluation/repo-assessments.md`.
