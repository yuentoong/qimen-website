# Qimen Metaphysics website

Business website for Chris Kan's Qimen Dunjia consultation practice. Plain static HTML, CSS and JavaScript with no build step. Hosted on GitHub Pages from the `main` branch at https://yuentoong.github.io/qimen-website/. Every push to `main` goes live in a minute or two.

**Keep this file up to date.** Whenever you change the website (prices, services, offers, pages, contact details, preferences, or anything listed under Pending), update the matching part of this file in the same commit, so the next session starts from the current state. Remove items from Pending once they are done.

This repository is **public**. Never commit account numbers, passwords, client data, or anything else private.

## Pages

| File | What it is |
|---|---|
| `index.html` | Home: hero with nine-palace board (doors and stars in their home palaces; palace 8, the Life Door 生门, is shaded on purpose to stand for profit), services, about Qimen, how it works, about Chris, FAQ, booking form, footer |
| `chart.html` | Public Qimen chart tool (chart only, no interpretation) |
| `articles.html` | List of articles (cards, newest first) |
| `articles/*.html` | One file per article |
| `payment.html` | Payment page, **not live yet** (see Pending) |
| `scheduled/` | Articles waiting to be published on a schedule (see Articles) |
| `app/index.html` | Redirect only: `/app` sends Chris to his private Qimen app at `qimen-app.yuentoong.workers.dev`, which is locked with Cloudflare Access (only members of his Cloudflare account can sign in). Not linked from any page and marked noindex. When the app moves to his own domain, update the address here |
| `assets/` | `logo.png`, `portrait.jpg`, `seal-240.png` (Chris's red seal with a transparent background, used in the centre palace (5) of the home page board and as a sign-off under the About text), favicons, `articles.css` (shared styles for all pages except index), `theme.js` (day/night switch), `qimen-engine.js` (chart engine) |

`index.html` carries its own inline CSS and JavaScript. The other pages share `assets/articles.css`. The header, footer, floating WhatsApp button and day/night switch are **copied into every page**, so a change to any of them must be made in every HTML file.

## Brand and design

- Colours: white paper `#ffffff`, ink `#141414`, jade `#0f5e59` (brand), seal red `#b3261e` (accents, offers). Each has a dark-mode version in the `light-dark()` CSS variables at the top of each page.
- Fonts (Google Fonts): Noto Serif for English headings, Noto Serif SC for Chinese characters, Figtree for body text. Headings use `"Noto Serif","Noto Serif SC"` in that order. Putting Noto Serif SC first makes apostrophes render too wide.
- Day/night switch: `assets/theme.js` with three choices (Auto, Day, Night), saved in localStorage. **The default is Night (dark mode)** for anyone who has not chosen yet. Check every change in dark mode first.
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

## Booking form and checkout (`index.html`, `#bookForm`)

The form does not store anything. It builds a message the client sends to Chris on WhatsApp. Fields: name, service, mobile (country-code picker that shows only "+65" when closed), email, format, birth details (date picker; hour, minute and AM/PM drop-downs; "birth time unknown" tickbox; city; country drop-down), question, and an unticked marketing opt-in. Mobile and email are collected for future marketing, so keep the opt-in and the matching FAQ privacy answer.

**Free services** (`free:true`) and "Not sure yet" go straight to the WhatsApp message (button: "Prepare my request"). **Paid services** (button: "Continue to payment") open a checkout step below the form: pay at booking, no card payments.
- Prices are in USD. The page fetches the day's rates in the visitor's browser (Frankfurter `api.frankfurter.dev`, falling back to `open.er-api.com`) and converts to SGD and MYR, **rounded up** to the next whole dollar (`Math.ceil`). If both rate services fail, it says so and asks the client to pay in USD by Wise or message Chris.
- **PayNow / SGQR (Singapore):** `assets/paynow.js` builds a PayNow QR payload (EMVCo/SGQR format, CRC-16/CCITT-FALSE) to mobile +65 8858 9988 with the exact SGD amount (not editable) and the reference "QM <client name>"; `assets/qrcode.js` (qrcode-generator 1.4.4, MIT) draws it. Chris must register +65 8858 9988 for PayNow with his bank before this goes live, then test with a small payment.
- **Touch 'n Go (Malaysia):** shows the MYR amount and Chris's TnG QR image. `assets/tng-qr-sample.svg` is a **SAMPLE placeholder** (it encodes only the text "SAMPLE ONLY..." and is stamped SAMPLE). When Chris sends his real TnG QR, save it in `assets/`, point `PAY.tngQr` to it and set `PAY.tngSample` to false (the `PAY` block in `index.html`).
- **Wise (other countries):** USD amount and Wisetag @yuenk78; clients without Wise are asked to message Chris for local bank details.
- "I've paid, send my booking" opens WhatsApp with the booking, the method, the amount and the rate used; the client attaches a payment screenshot. The site cannot confirm payments; Chris checks his notifications.

## Qimen chart (`chart.html`)

- Uses `assets/qimen-engine.js`, an unchanged copy of `engine.js` from Chris's private app (repository `yuentoong/qimen-app`). If the app's chart calculation changes, copy the new `engine.js` over this file.
- Never copy the app's `reading.js` or `reference.js` here. They hold Chris's interpretation rules and course notes, and this repository is public.
- The time zone is detected from the visitor's device, with a "Change" link to pick another place.
- Kept deliberately simple for the public: no element legend, no months or zodiac around the board, no Chinese-only switch, no interpretations.

## Articles

To add one now, copy an existing file in `articles/`, change the title, meta description, date and body, then add a card for it at the top of the list in `articles.html`. Article pages link to shared files with `../`.

**Scheduled articles.** Articles waiting to go live sit in `scheduled/`, with their publish times and card details in `scheduled/schedule.json`. The GitHub Actions workflow `.github/workflows/publish-articles.yml` runs every day from about 10:07 Singapore time (02:07 UTC), retrying every half hour until 16:37, because GitHub often starts scheduled jobs late or skips them (the first run on 17 Dec 2026 did not start, so that article was published by hand). It runs `scripts/publish_scheduled.py`, which moves each due article into `articles/`, adds its card to the top of `articles.html`, removes it from `schedule.json`, then commits, pushes and asks GitHub Pages to rebuild. To schedule another article, put its finished page in `scheduled/` (same `../` links as `articles/`) and add an entry to `schedule.json`. To publish early, run the workflow by hand from the Actions tab or run the script with a later time. Files in `scheduled/` can be opened by anyone who knows the address, so treat them as public.

Current weekly series (Thursdays, 10:00 Singapore time), a beginner's guide to the chart: Yin and Yang and the Winter Solstice (17 Dec 2026), the five elements (24 Dec), the nine palaces (31 Dec), the 丁未 Fire Goat year 2027 (7 Jan 2027), the eight doors (14 Jan), the nine stars (21 Jan), the eight gods (28 Jan), Li Chun (4 Feb, the day the 丁未 year begins at 9:46 am), the 24 solar terms (11 Feb), Emptiness and the Horse (18 Feb). Dates in the articles (Winter Solstice 22 Dec 2026 4:50 am, Li Chun 4 Feb 2027 9:46 am, Chinese New Year 6 Feb 2027, Rain Water 19 Feb 2027 5:33 am) come from the chart engine.

## Chris's preferences

- Keep the About section short. Mention SAF service since 2002, NTU engineering, ACLP, PPCDL instructor, and swimming coach and lifesaving instructor (Sport Singapore, AUSTSWIM, Singapore Life Saving Society).
- Do not name his current SAF appointment or unit. Do not list detailed Navy postings.
- Do not mention which Qimen method or school he uses.
- The public chart has no interpretations. Readings happen in consultations.
- Plain, clear wording. Do not invent testimonials, credentials or results.

## Pending

1. **Checkout.** Built on the `checkout` branch, not on `main` (see "Booking form and checkout"). Waiting for Chris to register +65 8858 9988 for PayNow and to send his real Touch 'n Go QR. Then: replace the sample TnG QR, test a small PayNow payment, merge `checkout` into `main`. The older `payment-page` branch (a separate payment page) is superseded and can be deleted.
2. **Domain.** When Chris buys one (likely `qimenmetaphysics.com`, ideally through Cloudflare Registrar):
   - Move hosting to Cloudflare Pages, building from this repository, and connect the domain.
   - Put his private Qimen app (`yuentoong/qimen-app`) on its own address, for example `app.qimenmetaphysics.com`, protected by Cloudflare Access so only he can log in.
   - Set up Cloudflare Email Routing to forward `hello@` to his Gmail, plus Gmail "Send mail as" with an SPF record that includes Google.
