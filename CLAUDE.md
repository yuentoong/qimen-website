# Qimen Metaphysics website

Business website for Chris Kan's Qimen Dunjia consultation practice. Plain static HTML, CSS and JavaScript with no build step. Hosted on GitHub Pages from the `main` branch at https://yuentoong.github.io/qimen-website/. Every push to `main` goes live in a minute or two.

**Keep this file up to date.** Whenever you change the website (prices, services, offers, pages, contact details, preferences, or anything listed under Pending), update the matching part of this file in the same commit, so the next session starts from the current state. Remove items from Pending once they are done.

This repository is **public**. Never commit account numbers, passwords, client data, or anything else private.

## Pages

| File | What it is |
|---|---|
| `index.html` | Home: hero with nine-palace board, services, about Qimen, how it works, about Chris, FAQ, booking form, footer |
| `chart.html` | Public Qimen chart tool (chart only, no interpretation) |
| `articles.html` | List of articles (cards, newest first) |
| `articles/*.html` | One file per article |
| `payment.html` | Payment page, **not live yet** (see Pending) |
| `assets/` | `logo.png`, `portrait.jpg`, favicons, `articles.css` (shared styles for all pages except index), `theme.js` (day/night switch), `qimen-engine.js` (chart engine) |

`index.html` carries its own inline CSS and JavaScript. The other pages share `assets/articles.css`. The header, footer, floating WhatsApp button and day/night switch are **copied into every page**, so a change to any of them must be made in every HTML file.

## Brand and design

- Colours: white paper `#ffffff`, ink `#141414`, jade `#0f5e59` (brand), seal red `#b3261e` (accents, offers). Each has a dark-mode version in the `light-dark()` CSS variables at the top of each page.
- Fonts (Google Fonts): Noto Serif for English headings, Noto Serif SC for Chinese characters, Figtree for body text. Headings use `"Noto Serif","Noto Serif SC"` in that order. Putting Noto Serif SC first makes apostrophes render too wide.
- Day/night switch: `assets/theme.js` with three choices (Auto, Day, Night), saved in localStorage.
- Check every change at phone width (about 390px) and laptop width (about 1280px). Most visitors are on phones.

## Business details used on the site

- WhatsApp: +65 8858 9988 (`wa.me/6588589988`). Used in the booking form, the contact list, the footer and the floating button.
- Email: `hello@qimenmetaphysics.com` is a placeholder. Keep it until the domain and mailbox exist.
- Social media: Facebook, Instagram and TikTok, all `@qimenmetaphysics`, linked in every footer.
- Prices are in **US dollars**.

## Services (edit the `SERVICES` array in `index.html`)

| Service | Shown | Price |
|---|---|---|
| Divination | 45 min consultation + detailed report | US$88, currently free (`free:true`) |
| Destiny reading | 45 min consultation + detailed report | US$98, currently free (`free:true`) |
| Date selection | Detailed report with recommended dates and hours | US$108 |
| Feng Shui | 1 hour online consultation (no home visits) | US$188 |

**Limited-time free offer.** `free:true` shows a "Free for a limited time" badge, the price struck through with "Free", and a line saying the free offer covers the detailed report only, not the consultation. To end the offer, remove `free:true` from those services and update the line above the service cards that mentions the free offer.

## Booking form (`index.html`, `#bookForm`)

The form does not store anything. It builds a message the client sends to Chris on WhatsApp, or copies. Fields: name, service, mobile (country-code picker that shows only "+65" when closed), email, format, birth details (date picker; hour, minute and AM/PM drop-downs; "birth time unknown" tickbox; city; country drop-down), question, and an unticked marketing opt-in. Mobile and email are collected for future marketing, so keep the opt-in and the matching FAQ privacy answer.

## Qimen chart (`chart.html`)

- Uses `assets/qimen-engine.js`, an unchanged copy of `engine.js` from Chris's private app (repository `yuentoong/qimen-app`). If the app's chart calculation changes, copy the new `engine.js` over this file.
- Never copy the app's `reading.js` or `reference.js` here. They hold Chris's interpretation rules and course notes, and this repository is public.
- The time zone is detected from the visitor's device, with a "Change" link to pick another place.
- Kept deliberately simple for the public: no element legend, no months or zodiac around the board, no Chinese-only switch, no interpretations.

## Articles

To add one, copy an existing file in `articles/`, change the title, meta description, date and body, then add a card for it at the top of the list in `articles.html`. Article pages link to shared files with `../`.

## Chris's preferences

- Keep the About section short. Mention SAF service since 2002, NTU engineering, ACLP, PPCDL instructor, and swimming coach and lifesaving instructor (Sport Singapore, AUSTSWIM, Singapore Life Saving Society).
- Do not name his current SAF appointment or unit. Do not list detailed Navy postings.
- Do not mention which Qimen method or school he uses.
- The public chart has no interpretations. Readings happen in consultations.
- Plain, clear wording. Do not invent testimonials, credentials or results.

## Pending

1. **Payment page.** Built on the `payment-page` branch, not on `main`. It is waiting for the real details: PayNow and Singapore bank account, Touch 'n Go and Malaysian bank account, and Wise email or Wisetag. Fill in the `PAY` block near the end of `payment.html`, then merge the branch into `main`. The branch also adds a "Payment" link to every footer.
2. **Domain.** When Chris buys one (likely `qimenmetaphysics.com`, ideally through Cloudflare Registrar):
   - Move hosting to Cloudflare Pages, building from this repository, and connect the domain.
   - Put his private Qimen app (`yuentoong/qimen-app`) on its own address, for example `app.qimenmetaphysics.com`, protected by Cloudflare Access so only he can log in.
   - Set up Cloudflare Email Routing to forward `hello@` to his Gmail, plus Gmail "Send mail as" with an SPF record that includes Google.
