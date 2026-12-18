# Test 1: lead generation (2026-12-18)

Method: marketingskills `prospecting` (demand-signal branch) for discovery, `who-to-contact` scorer as the signal gate, Companies House for legal-entity checks. Searches: job boards, crowdfunding roundups, UK tender portals.

## Result
5 real organisations with a public, checkable demand signal. **0 have a verified contact method yet**, so none is sendable. The limit was web access, not the skills: most source pages (Find a Tender, Business of Fashion, Glassdoor) refuse automated requests or are outside the cloud network allowlist, and bypassing bot protection is not allowed.

| Prospect | Signal (checkable) | Source verified? | Contact verified? | who-to-contact slot | Fit |
|---|---|---|---|---|---|
| Oatsu (overnight oat pots, UK) | Crowdfunding on Crowdcube (TechRound roundup w/c 30 Nov 2026); "Ocado's number one breakfast pot brand", revenue +92% YoY Jan to Sep 2026 | Yes: TechRound page fetched and read | No. Companies House name search for "oatsu" returned no match: trading name may differ | call this week | Strong: food product brand, growing, raising money, needs content for investors and retail |
| Kostüme (performance sportswear, UK) | Crowdfunding on Crowdcube, same roundup; 41% of target with 7 days left on 12 Dec (third-party site) | Partly: roundup yes, % figure no | No; no matching Companies House record found | hold (raise may have closed) | Medium |
| OMNES (London womenswear) | Freelance content creator role (Reels, TikToks, product features), closing 29 Dec 2026 | No: from a search summary of a job aggregator | No | call this week (if role still open) | Strong for content retainer; they may want a freelancer, not an agency |
| Glassworks (London fashion) | Freelance social content creator/videographer role | No: search summary | No | hold | Medium |
| Rutland County Council (Rutland County Museum) | SME-reserved tender: brand identity and website, contract 1 Dec 2026 to 31 Mar 2027 | No: Find a Tender blocks automated access | Portal response only | hold: contract dates suggest the deadline may have passed | Medium; public-sector tenders need a credentials pack |
| (control) "Decision maker / ICP fit" | Persona label | n/a | n/a | **Refused by scorer** (correct) | n/a |

Sources: techround.co.uk/startups/6-startups-crowdfunding-w-c-30-11-2026/ (fetched 2026-12-18); search results pointing to glassdoor.co.uk, businessoffashion.com, find-tender.service.gov.uk notice 095616-2026.

## To make them sendable (founders, in a normal browser, about 20 minutes)
1. Open each source, confirm it is still live, copy the published contact route.
2. Look up the trading company on Companies House (limited company = cold email allowed under PECR legitimate interests).
3. Add to `sales/leads.csv` as Qualified only after both checks.
