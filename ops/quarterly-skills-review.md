# Quarterly skills review

Next review: **2027-03-18**, then every three months. Triggered early if a skill fails in use twice, or a founder asks.

1. **Check installed versions**: for each row in `skills/INSTALLED.md`, look at the source repo's commits and changelog since the pinned version. Read the diff of any SKILL.md and every changed script before updating the pin.
2. **Re-run the seven tests** in `skills-evaluation/test-results.md` on current Jaspa data (real leads and site by then). Same task for each competing skill.
3. **Discover**: search the claude.ai plugin directory (sales, marketing, SEO, small business, finance), Anthropic's knowledge-work-plugins, and repos noted for revisit: TheCraigHewitt/skills (new home of sales-skills), Marketing Prompt Hub Skills, last30days (local machine), firecrawl (if a key is approved).
4. **Security pass** for anything new: licence; scripts reviewed; hooks (must not auto-allow); network calls; telemetry (opt out); install steps that download binaries.
5. **Decide**: install only if it beats the current primary by 5+ points or fills a gap. Remove anything unused for a quarter.
6. **Record**: update `skills/INSTALLED.md`, add a dated section to `skills-evaluation/test-results.md`, note in `memory/decisions-log.md`.
