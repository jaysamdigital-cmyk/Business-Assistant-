# Website and positioning audit (2026-12-18)

Source: `Website-Build` branch `claude/signal-site` (code), not the rendered page. Rendered checks (speed, mobile, Core Web Vitals) still to do once the preview host is reachable or from Studio `web-qa`.

## What works
- Clear four-service structure with concrete "What you get" lists.
- Strong, distinctive art direction (dark-to-signal concept, WebGL, motion) that demonstrates craft.
- Honest by design: example figures labelled, no fake testimonials. Keep this.
- Good technical base: sitemap, robots, OG image, structured data for services, reduced-motion mode.
- Free 30-minute call is the right low-friction CTA for a new agency.

## Commercial problems (ranked by impact on enquiries)
| # | Problem | Why it costs money | Fix | Where |
|---|---|---|---|---|
| 1 | Zero real work: three "coming soon" case studies | Buyers of creative services buy on proof. Placeholder slots signal "no clients yet" louder than having no section | Hide the section until one real piece exists; show a "Selected work" strip of self-initiated pieces, clearly labelled | `content/cases.ts`, `content/copy.ts proof` |
| 2 | Anonymous founders | "You always deal with us" is the main promise, but "us" has no names or faces | Names, photos, one-line bios, LinkedIn | `content/copy.ts about` |
| 3 | No working booking or form | Form is mailto (fails silently for people without a mail app); booking not configured | Set `NEXT_PUBLIC_BOOKING_URL` (free Cal.com); send form to a real endpoint (Formspree free, or Studio web-build Cloudflare function) | Vercel env, `app/contact/ContactForm.tsx` |
| 4 | Inbox unconfirmed | Risk of lost enquiries | Confirm hello@ works and is monitored | `content/copy.ts site.email` |
| 5 | Generic positioning: "small businesses", four services | Competes with thousands of UK agencies; no reason to choose Jaspa over a cheaper freelancer | Lead with one audience and one entry offer (see growth strategy) | Hero + services |
| 6 | No prices or starting points | Small business owners self-qualify on price; "free call" alone attracts tyre-kickers | "Projects from £X" per service once prices are approved | Services acts |
| 7 | Social links point to platform home pages | Looks unfinished | Real handles or remove | `site.socials` |
| 8 | Placeholder company details and policies | UK GDPR and trust; required before running ads or collecting form data | Real privacy and cookie text (Studio web-build has a generator) | `/privacy`, `/cookies` |
| 9 | Heavy WebGL/motion | Can hurt mobile speed and SEO on low-end phones | Run web-qa + Lighthouse on preview; keep LCP under 2.5 s | Website-Build |
| 10 | Single page + 2 subpages | Almost no indexable content for search | Service pages, location page, niche landing page (later) | Website-Build |

## Verified by claude-seo crawl of a local production build (2026-12-18)
- **High**: canonical tags, sitemap, robots.txt and og:image all use `https://jaspacreative.vercel.app` (the code fallback because `NEXT_PUBLIC_SITE_URL` is unset). That domain is not confirmed as Jaspa's. Fix: set `NEXT_PUBLIC_SITE_URL` in Vercel to the real production domain before launch.
- Medium: homepage title is 61 characters (may truncate); first content image is lazy-loaded (LCP risk).
- Low: 7 thin pages (about, contact, policies, placeholder cases). Placeholder cases are correctly `noindex`.
- Evidence: `skills-evaluation/tests/t4/`.

## SEO starting point (recommendations, not yet researched with keyword volume data)
Commercial-intent themes to validate with a keyword tool once one is connected:
- "[niche] branding agency UK", "Shopify agency for small brands", "small business branding package UK", "product video for Shopify", "3D product animation UK", "TikTok ads agency small business".
- Local: "[city] branding agency", "[city] web design" once the founders' city is confirmed and a Google Business Profile exists.
Do not chase broad terms like "digital marketing agency" in year one: dominated by established agencies and directories.
