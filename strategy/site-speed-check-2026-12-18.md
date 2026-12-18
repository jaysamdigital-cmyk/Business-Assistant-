# Website speed and quality check (18 December 2026)

**Verified.** Lighthouse 12, run in this session against local production builds (not the Vercel CDN, so real-world times will differ a little; the comparison between versions is what matters).

| Version | Branch | Device | Performance | Accessibility | Best practice | SEO | LCP | Blocking time |
|---|---|---|---|---|---|---|---|---|
| Signal (Next.js, WebGL) | `claude/signal-site` | Mobile | **54** | 96 | 100 | 100 | 3.8 s | 2,800 ms |
| Signal | `claude/signal-site` | Desktop | 88 | 94 | 100 | 100 | 0.9 s | 210 ms |
| Orbit (static HTML) | `main` | Mobile | **99** | 95 | 100 | 100 | 1.7 s | 90 ms |
| Orbit | `main` | Desktop | 99 | 95 | 100 | 100 | 0.7 s | 0 ms |

Targets from brief WB-001: mobile performance 80+, LCP under 2.5 s, accessibility 95+, SEO 95+.

## What it means
- **Signal fails on mobile.** The page takes about 10.7 s to become usable on a mid-range phone, with 11.4 s of main-thread work (mostly the WebGL hero and animation code). Most small-business owners will first see the site on a phone, often from an Instagram link. Meta and Google also reward fast landing pages.
- **Orbit (main) passes everything.** Its only issues are oversized images (about 870 KB of savings) and two small accessibility fixes.

## Recommendation
- If you pick **Orbit**: fix in an hour. Resize and convert images to WebP, add width and height to images, fix low-contrast text, fix heading order.
- If you pick **Signal**: before launch, load the WebGL hero only after first paint (show the poster image first), switch it off on low-power phones, split the animation code so it does not block the first screen, and fix the prohibited ARIA attribute. Then re-test. Expect 1 to 2 days of work.
- Either way, stop adding hero effects until the trust fixes (founders, form, booking, policies) are live.
