# Skills evaluation (first run: 2026-12-18)

Files: `repo-assessments.md` (all 15 shortlisted repos + extra discoveries), `test-results.md` (7 business tests, scores out of 100, evidence), `tests/` (raw outputs). Installed set and versions: `../skills/INSTALLED.md`. Quarterly review: `../ops/quarterly-skills-review.md`.

## Scoring rubric (out of 100)
| Criterion | Points |
|---|---|
| Output quality on the Jaspa test task (specific, accurate, usable without rewriting) | 30 |
| Fit: UK, GBP, small agency, PECR/GDPR, no-proof stage | 15 |
| Guardrails: refuses to invent, approval gates, data safety | 15 |
| Testing and evals shipped with the skill | 10 |
| Maintenance (commit within 30 days) and documentation | 10 |
| Security and licence (scripts reviewed, telemetry, permissive licence) | 10 |
| Cost and dependencies (free/open, no paid API needed to be useful) | 10 |

"Tested" means the skill's method or scripts were run on the same Jaspa task as its competitors. "Screened" means read and assessed but not run (paid, duplicate or unsuitable); screened skills get no test score.

## Constraint found
Cloud sessions can only reach hosts on the environment allowlist, and many source sites (tender portals, job boards) block automated access. Lead *discovery* works through web search; lead *verification* (opening each prospect's site and contact page) currently needs a founder in a normal browser, or a paid fetch API (Firecrawl free tier) approved by the founders. See test-results.md T1.
