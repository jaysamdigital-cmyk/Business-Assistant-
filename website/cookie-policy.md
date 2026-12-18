# Cookie policy (draft for the website)

Status: **Draft for founder review.** Checked against the code on 18 December 2026: neither the `main` (Orbit) nor the `claude/signal-site` version sets cookies of its own. Re-check before launch, and again whenever analytics, chat or ad pixels are added: Meta or Google ad pixels would need a consent banner.

The two "browser storage" rows apply to Signal only (it saves the motion toggle and an "intro seen" flag). Orbit stores nothing, so delete both rows if Orbit is chosen.

Before publishing:
- Main (Orbit) loads fonts from Google Fonts, which sends the visitor's IP address to Google. **Recommendation:** self-host the two font files so the policy can say no third parties are contacted on page load.
- The Vimeo player already uses `dnt=1` (checked), so the showreel does not set tracking cookies.

---

# Cookies

Last updated: {DATE}

We keep this simple. Our website does not use advertising or tracking cookies.

## What we use
| Name | Type | Purpose | How long |
|---|---|---|---|
| Motion preference | Browser storage (not a cookie) | Remembers if you switched animation off | Until you clear it |
| Intro seen | Browser storage (not a cookie) | Skips the opening animation on later visits | Until you clear it |
| {ANALYTICS} | No cookies | Counts visits anonymously | Not stored on your device |

## Third parties
- **Showreel (Vimeo).** The player only loads when you press "Watch the showreel". We load it in "do not track" mode. Vimeo's own policy applies: vimeo.com/cookie_policy.
- **Booking (Cal.com).** If you open our booking page, Cal.com may set cookies needed for it to work: cal.com/privacy.

## Managing cookies
You can block or delete cookies in your browser settings. The site works fully without them.

Questions: {CONFIRMED EMAIL}.
