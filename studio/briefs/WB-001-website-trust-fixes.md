# WB-001: Website trust fixes before launch

- **Target repo**: Website-Build, branch `claude/signal-site` (confirm this is the chosen design)
- **Requested**: 2026-12-18 · **Deadline**: 2026-12-23 (preview), production after founder approval
- **Business objective**: make the site convert visitors into booked calls; remove signals of an unfinished business.
- **Blocked on founders for**: names, bios, photos, real email, Cal.com link, social handles, company details, approved prices.

## Copy into a Website-Build session

Work on branch `claude/signal-site`. Make these changes, then run Studio `web-qa` and `seo-audit` checks and report scores. Do not deploy to production.

1. `content/cases.ts` / `content/copy.ts proof`: while every case is `placeholder: true`, hide the "The work" section and its nav link (`/#work`), and exclude placeholder case pages from routing. Add a short "Selected work" strip only once a real, labelled piece exists.
2. `content/copy.ts about.founders`: replace with founder names, roles, bios {FOUNDERS TO SUPPLY}; add photos at `public/media/founders/`; add LinkedIn links.
3. `content/copy.ts site.email`: set to {CONFIRMED INBOX}; remove the TODO.
4. Booking: set Vercel env `NEXT_PUBLIC_BOOKING_URL` = {CAL.COM LINK} (founders do this in Vercel).
5. `app/contact/ContactForm.tsx`: replace the mailto submit with a real POST (Formspree free tier, endpoint from env `NEXT_PUBLIC_FORM_ENDPOINT`), with a success state, honeypot and consent line. Keep the email link as a fallback.
6. `content/copy.ts site.socials`: real handles, or remove the Follow block until they exist.
7. `site.company`: legal name, company number, registered address (if a limited company) {FOUNDERS TO SUPPLY}.
8. `/privacy` and `/cookies`: real policy text (Studio `web-build` privacy kit) naming the actual processors (Vercel, Formspree, Cal.com, analytics).
9. Services: add a "from £" line per service once prices in Business repo `strategy/pricing.md` are approved.
10. Analytics: add cookieless analytics (Vercel Web Analytics or Plausible) so enquiries can be measured.
11. Performance: Lighthouse mobile on the preview; target LCP < 2.5 s, CLS < 0.1. Lazy-load the WebGL hero after first paint with the poster image.

12. **Canonical domain (High, from claude-seo)**: set Vercel env `NEXT_PUBLIC_SITE_URL` = {PRODUCTION DOMAIN}. Today canonical, sitemap, robots and og:image all fall back to `https://jaspacreative.vercel.app`. Also shorten the homepage title to 60 characters or fewer, and make the first above-the-fold image eager (not lazy).

## Success criteria
Real founders visible; test enquiry received in the inbox; test booking received; no "placeholder" or "coming soon" visible; Lighthouse mobile performance ≥ 80, SEO ≥ 95, accessibility ≥ 95.
