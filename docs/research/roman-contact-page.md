# Roman contact page: spektrumbau.sk/roman

*Archived 10 Dec 2026. Sources: mockups in [`files/mockups/`](../../../files/mockups/), QR research [vcard-vs-url-qr.md](../../../files/vcard-vs-url-qr.md).*

## Concept

A short personal contact page for Roman Ondruška, opened from the QR code on his business card.

- **Background:** faint **blueprint-line** background (thin grid + architectural floor-plan lines).
- **Typography:** the site typeface; SPEKTRUM BAU logo at the top.
- **Portrait:** a large, **uncropped** portrait of Roman. The current mockup uses a placeholder labelled "Foto Roman (doplniť)"; a real photo of Roman is needed (no AI-generated face).
- **Name and role:** "Roman Ondruška", "Konateľ · SPEKTRUM BAU s. r. o."
- **Prominent "Uložiť kontakt" (Save contact) button** at the top, linking to the `.vcf`.
- **Contact rows:** phone **Zavolať +421 948 781 494** (`tel:+421948781494`), **WhatsApp** (`https://wa.me/421948781494`), **E-mail info@spektrumbau.sk**, **Web spektrumbau.sk** (main-site link).
- **Small QR** encoding the URL, captioned "spektrumbau.sk/roman · Naskenujte a uložte si kontakt."

## Files

- [roman-contact-mockup.png](../../../files/mockups/roman-contact-mockup.png): presentation mockup
- [roman-contact-screen.png](../../../files/mockups/roman-contact-screen.png): mobile screen
- [roman.html](../../../files/mockups/roman.html): HTML source of the page mockup
- [roman.vcf](../../../files/mockups/roman.vcf): vCard 3.0 (name, company, title, phone, email, work address, 2 URLs), CRLF line endings
- [qr-roman.png](../../../files/mockups/qr-roman.png): QR for the card; decodes to `https://spektrumbau.sk/roman` (checked with zbarimg)
- [logo-spektrum-bau.png](../../../files/mockups/logo-spektrum-bau.png): logo used in the mockup
- [vcard-vs-url-qr-density-25mm.png](../../../files/vcard-vs-url-qr-density-25mm.png): side-by-side density comparison at 25 mm

## vCard QR vs URL QR

**Verdict: print a URL QR that opens spektrumbau.sk/roman, with a big "Uložiť kontakt" button at the top of the page. Label the code "Naskenujte a uložte si kontakt".**

Why (from [vcard-vs-url-qr.md](../../../files/vcard-vs-url-qr.md)):

1. **Density at card size.** Roman's full vCard (324 bytes) makes a **version 13** code, 69 × 69 modules = **0.32 mm per module** at 25 mm (incl. quiet zone), below the usual print floor of about 0.4 mm. The URL `https://spektrumbau.sk/roman` (28 bytes) makes a **version 3** code, 29 × 29 = **0.68 mm per module** at 25 mm. (GS1 minimum module size 0.396 mm, target 0.495 mm, written for retail scanners; a guide only.)
2. **Android handling varies, and Android dominates in Slovakia** (74.5 % of Slovak mobile traffic, StatCounter via The Uptime Report, Oct 2026). Some Android scanners show raw `BEGIN:VCARD` text.
3. **Editability and analytics.** A printed vCard QR can't be changed if Roman's number, email or address changes, and gives no scan data. The URL page can be edited after printing and supports analytics.

**Cost of the URL route:** needs a mobile connection and one extra tap; on Android the `.vcf` is often downloaded rather than opened in Contacts.

**No hard comparative numbers exist:** no independent study compares scan-to-save rates of a vCard QR vs a URL-page QR. Vendor rules of thumb: business-card QR scan rate 3–8 % of cards handed out; contact save 20–45 % after opening. None splits the two formats.

| Factor | vCard QR | URL QR → /roman |
|---|---|---|
| Taps to a saved contact | scan + confirm (if recognised) | scan + open link + "Uložiť kontakt" + confirm (+ open download on Android) |
| Needs internet | No | Yes |
| Code density at card size | High (v13) | Low (v3) |
| Can be changed after printing | No | Yes |
| Analytics | None | Yes |
| Photo, projects, reviews on landing | No | Yes |
| Call / WhatsApp directly | Only after saving | Yes |

### Recommendations for Roman's card
- URL QR on the back, **at least 20–25 mm** incl. quiet zone, black on white, matte, ≥ 4 mm from the trimmed edge. Keep the URL short; no UTM parameters in the printed code.
- Also print Roman's name, phone and website on the card (many people photograph the card instead of scanning).
- Landing page: portrait, name, "SPEKTRUM BAU", **"Uložiť kontakt"** as the first, largest button above the fold, then call, WhatsApp, main site/projects.
- Serve the `.vcf` from the server with `Content-Type: text/vcard; charset=utf-8`, not a JavaScript blob (in-app browsers can fail on blobs). Optional Android hint: "Ak sa kontakt nestiahne, otvorte súbor z upozornení."
- Analytics: count /roman visits and clicks on save/call/WhatsApp; a save click is only a proxy for a saved contact.
- **Test before printing:** printed proof scanned with iPhone Camera, a Samsung camera and Google Lens, on Wi-Fi and mobile data; check the .vcf save flow on iOS Safari and Android Chrome, including diacritics ("Ondruška", "Konateľ").

Not recommended: auto-download of the vCard on page load; two codes on one card. NFC + QR on one card only if Roman wants premium NFC cards.

## Client timing
Business-card preview this week, printed by next Wednesday.
