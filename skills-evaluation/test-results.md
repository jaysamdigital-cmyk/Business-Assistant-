# Test results: seven Jaspa business tests (2026-12-18)

Scores use the rubric in `README.md`. Evidence files are in `tests/`. Winner per responsibility in bold.

## T1 Lead generation: find genuine, current, contactable prospects with demand evidence
| Skill | Score | Evidence |
|---|---|---|
| **marketingskills `prospecting`** (demand-signal branch) | **84** | Its demand-signal branch matched Jaspa's stage (no customers, need first ones); compliance list (no scraping, source URL + date, public channels only) matches our rules. Led to crowdfunding and hiring signals that produced 5 real prospects. Has evals. −: SaaS-leaning examples, disclosed vendor promotions |
| **`who-to-contact`** (gate) | **74** | Scorer ran: accepted 5 signal rows, refused the persona-only control row (exit "not a list score"). Stdlib, no network, tests. −: checks format, not truth; one object per run; prompts to install companion packs |
| small-business `lead-finder` | 72 | Strong method and "contact unknown is still a row" rule, but builds the ideal customer from existing customers (Jaspa has none) and is Apollo-first |
| Studio `lead-gen` (existing) | 70 | Good homepage audit + PECR compliance, but could not be run on live prospects here (network) |
| sales-skills `lead-research` | 66 | Good trigger-event framework; stale repo; enterprise account mapping |
| apify, firecrawl, last30days | screened | Need paid keys or extra binaries; firecrawl is the best fix for verification limits |
| aiagentwithdhruv `gmaps-leads`/`scrape-leads` | screened, rejected | Bulk scraping via paid services |
**Outcome**: 5 genuine prospects with checkable signals (Oatsu, Kostüme, OMNES, Glassworks, Rutland County Council); **0 contact-verified**, because the source sites block automated access. Honest pass on discovery, fail on "contactable" until verification access exists.

## T2 Sales: personalised outreach from each prospect's real circumstances
| Skill | Score | Evidence |
|---|---|---|
| **small-business `outreach-composer`** | **86** | Slop test (banned openers, "could this go to another company?"), learn-the-voice step, approval gate before any send, logging. Produced the only draft sendable without rewriting |
| marketingskills `cold-email` (kept as deliverability + compliance reference) | 83 | Current (v2.3.2), evals, plain-text, no open tracking, stop-on-reply. Its no-attachments rule changed our template |
| sales-skills `cold-email` | 68 | Good craft; pushes lookalike domains and warm-up tooling, and case-study proof Jaspa lacks; SaaS/USD frame |

## T3 Marketing: seven-day campaign for qualified enquiries
| Skill | Score | Evidence |
|---|---|---|
| **marketingskills `launch` + `social` + `lead-magnets` + `offers`** | **82** | Tied each day to one offer (free product page teardown) and one measurable CTA; platform-specific formats; listening rubric |
| small-business `social-content-engine` | 72 | Excellent guardrails (stage, never publish; generation budget), but built around Canva/Shopify connectors and an existing catalogue |
| Anthropic `marketing` plugin `campaign-plan` | screened | Overlaps; connector-heavy |

## T4 SEO: commercial and technical improvements (run against a local production build of `claude/signal-site`)
| Skill | Score | Evidence |
|---|---|---|
| **claude-seo** v3.0.0 | **90** | Crawler + page checks ran (8 pages). Found: **High: canonical, sitemap, robots and og:image all point to `https://jaspacreative.vercel.app`** (domain not confirmed as Jaspa's: set `NEXT_PUBLIC_SITE_URL`); title 61 chars; first content image lazy-loaded (LCP risk); 7 thin pages. Local-target opt-in needed (`CLAUDE_SEO_LOCAL_TARGETS`), good SSRF safety |
| Studio `seo-audit` (existing) | 66 | Ran on the same build: "Health 92/100, 0 high". **Missed the canonical problem** (its `--site-url` rewrite masks it). Still fine as a fast pre-launch check |
| marketingskills `seo-audit`, small-business `seo-ai-visibility` | screened | Instruction-only duplicates; `seo-ai-visibility` comes with the plugin anyway |
| semrush | screened | Paid subscription required |
Note: placeholder case pages already carry `noindex` (checked in rendered HTML).

## T5 Competitor research and differentiation
| Skill | Score | Evidence |
|---|---|---|
| **marketingskills `competitor-profiling`** | **80** | Structured profiles; produced 7 priced competitors and a clear gap (3D + video + Shopify page bundle for small brands) |
| sales-skills `competitive-intel` | 64 | Battlecard focus for SaaS sales teams |
| small-business `marketing-monday` (step 3) | 70 | Good weekly "what competitors did" habit; use it for monitoring, not initial research |

## T6 Business management: prioritised daily report
| Skill | Score | Evidence |
|---|---|---|
| **`ops/daily.md` + small-business `monday-brief`/`business-pulse` rules** | **80** | Report produced from repo data; "absent is not zero" made it state unknown revenue/inbox as unknown, not zero. Plugin's connector pulls will add value once Gmail/Stripe/ledger are connected |
| Anthropic `sales` `daily-briefing` | screened | CRM-dependent |

## T7 Financial: sample project profitability (FICTIONAL data, clearly labelled)
| Skill | Score | Evidence |
|---|---|---|
| **small-business `cash-flow-snapshot` / `close-month`** (for cash) | **72** | GBP and UK year-end aware, approval gates; needs a ledger or CSV; no per-project view |
| **Jaspa `finance/tools/project_margin.py`** (built from this test) | n/a (own tool) | Effective day rate, overrun vs estimate, missing data flagged, GBP |
| alirezarezvani `financial-analyst` | 58 | Ran `budget_variance_analyzer.py`: correct maths, but **reports in $**, default materiality $50,000, and labelled a zero revenue variance "unfavourable" (minor bug). Enterprise orientation |
| Studio `business-ops` ledger | 70 | Invoices and paid/overdue tracking; complements, not profitability |
**Commercial insight from the fictional run**: at the draft founding-client discount, a Brand Launch with a 33% time overrun earns £170/day against a £350 target. Founding offers must cap scope and revision rounds, not just cut price.
