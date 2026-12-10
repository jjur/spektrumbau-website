# vCard QR vs URL QR on Roman's business card: research notes

*Prepared 10 Dec 2026 for SPEKTRUM BAU. Question: should the QR code on Roman Ondruška's card hold his contact details directly (a vCard QR), or link to his personal page spektrumbau.sk/roman, which has an "Uložiť kontakt" (.vcf) button plus call, WhatsApp and website links?*

## Verdict

**Print a URL QR that opens spektrumbau.sk/roman, with a big "Uložiť kontakt" button at the top of the page. Label the code "Naskenujte a uložte si kontakt".** A vCard QR saves one tap when everything works, but on a business card it brings three practical problems:

1. **It is too dense for card size.** Roman's existing contact file, \`mockups/roman.vcf\` (324 bytes), makes a **version 13** code with 69×69 modules. Printed 25 mm wide including the quiet zone, that is **0.32 mm per module**. The usual print floor is about 0.4 mm. The URL \`https://spektrumbau.sk/roman\` (28 bytes) makes a **version 3** code with 29×29 modules, or **0.68 mm per module** at 25 mm.
2. **Android handling varies, and Android dominates in Slovakia.** About three quarters of Slovak mobile traffic is Android (74.5%, StatCounter, Oct 2026). Whether an Android scanner turns a vCard QR into "Add contact" depends on the camera or scanner app. Some apps show the raw \`BEGIN:VCARD\` text instead.
3. **It can't be changed after printing, and it can't be measured.** If Roman's number, email or address changes, every printed vCard code is wrong. A static vCard code also gives no scan data.

**The cost of the URL route:** the page needs a mobile connection, and saving takes one extra tap. On Android the .vcf is also often *downloaded* rather than opened straight in Contacts, so the user has to open it from the download notification. The vCard QR avoids that extra step on phones that recognise it.

**Hard comparative numbers don't exist.** I found no independent study that compares scan-to-save rates for a vCard QR and a URL-page QR. All the save-rate figures I found come from vendors, usually without a method.

---

## 1. Key numbers

| Figure | What it measures | Source | Independent or vendor? |
| --- | --- | --- | --- |
| **Slovakia: Android 74.5%, iPhone 25.48%** (Oct 2026; iPhone 12-month average 28.0%) | Share of mobile page views by OS | [The Uptime Report, iPhone market share by country](https://theuptimereport.com/iphone-market-share-by-country/), based on StatCounter | Independent measurement (StatCounter) |
| **Roman's vCard QR: v13, 69×69 modules, 0.32 mm/module at 25 mm** (EC M, incl. quiet zone). **URL QR: v3, 29×29, 0.68 mm/module at 25 mm** | Measured on the box from the actual files | Own calculation with the segno QR library; side-by-side image: \`files/vcard-vs-url-qr-density-25mm.png\` | Own measurement |
| **GS1 minimum module size 0.396 mm, target 0.495 mm**, for QR codes read at retail checkout. 4-module quiet zone | Print/scan floor | [GS1 Ireland helpdesk](https://resources.gs1ie.org/helpdesk/how-big-should-a-qr-code-powered-by-gs1-be) | Standards body (written for retail checkout scanners, so only a guide for phone cameras) |
| At least **1.6–2 cm for a short URL, 2.5–3 cm for a vCard**; "0.4 mm module floor for coated card stock" | Recommended print sizes on an 85×55 mm card | [UseQR, QR code size for a business card](https://useqr.app/docs/print/qr-code-size-for-a-business-card) | Vendor (QR generator) |
| Full vCard: 300–400 characters, **version 13 or higher, about 70 modules**; at 2 cm about 0.28 mm per module, "below the 0.4 mm print floor". Short link: version 2–3 | Density comparison | [Qordway, QR codes for business cards](https://qordway.com/qr-codes/use-cases/business-cards/) | Vendor |
| **Business-card QR scan rate 3–8%** of impressions | Scans per card handed out | [Lenkli, QR scan-rate benchmarks by placement](https://lenkli.com/blog/statistics/qr-code-scan-rate-benchmarks-by-placement) | Vendor; an aggregate of other vendor reports (QR Tiger, Flowcode), with no primary study |
| **Contact card save (vCard): 25–45%** of scans, "high when shared in person; lower via print" | Post-scan conversion | [Linkbreakers, QR conversion benchmarks](https://linkbreakers.com/help/article/qr-code-conversion-rate-benchmarks) | Vendor; "aggregated data", sources not named |
| **20–40% tap-to-contact-save** is a "reasonable benchmark" for in-person networking (NFC) | Save rate per tap | [Radius NFC](https://radiusnfc.com/learn/what-is-good-tap-to-save-conversion-rate) | Vendor, no data given |
| **10–25% average, 25–50% good, >50% excellent** contact-save rate | Saves per card view | [vBizCard](https://vbizcard.my/guides/digital-card-analytics-kpis.php) | Vendor, no data given |
| HiHello 2024: "53% of card recipients took action to save or interact with your cards" | Views that led to any action | [HiHello 2024 Recap](https://www.hihello.com/blog/hihello-2024-recap-reflecting-on-a-year-of-innovation-impact-and-connection) | Vendor marketing; "save or interact" mixes saves with other taps |
| HiHello 2025: 8,532,813 contacts saved and 19,137,589 card views; "over 54% of viewers took action". | Platform totals | [HiHello 2025 Recap](https://www.hihello.com/blog/hihello-2025-recap) | Vendor marketing. My own division, 8.53 M ÷ 19.14 M ≈ **45% saves per view**, is approximate: saves and views are different events |
| Blinq: "Contacts save rate when you share ~98%" vs Popl "Standard web-link flow" | Save rate | [Blinq vs Popl comparison](https://blinq.me/comparison/blinq-vs-popl) | **Competitor marketing claim**, no method. Don't rely on it |
| **36%** of cards in the survey had a QR code; **58%** of consumers had received contact info via a QR code or digital card | Adoption and exposure | [PrintRuler business card statistics](https://printruler.com/data/business-card-statistics/), citing VistaPrint 2025 (n=800) and Adobe Express 2025 (n=1,000) surveys, US samples | Survey-based, US only |
| TrailCard (Japan): of 698 card openings through NFC, QR or Apple Wallet, **NFC 86.2%, QR 12.2%, Wallet 0.4%** | How people opened a digital card | [TrailCard data page](https://trailcard.app/data) | Vendor, small sample, Japan. Says nothing about vCard vs URL |

**Bottom line on the numbers:** the scan-rate and save-rate ranges (3–8% scan on business cards; 20–45% save after opening) are vendor rules of thumb. None of them splits vCard QR from URL QR. The one hard, reproducible difference is **physical: code density and module size**, which I measured on Roman's own data.

---

## 2. Density, measured on Roman's data

Generated with the segno QR library. Module size = printed width ÷ (modules + 8 for the 4-module quiet zone on each side).

| Payload | Bytes | EC L version / modules | EC M version / modules | mm per module at 20 mm (EC M) | at 25 mm (EC M) |
| --- | --- | --- | --- | --- | --- |
| \`https://spektrumbau.sk/roman\` | 28 | v2 / 25 | **v3 / 29** | 0.54 | **0.68** |
| Same + UTM parameters | 58 | v4 / 33 | v4 / 33 | 0.49 | 0.61 |
| Minimal vCard (name + phone) | 92 | v5 / 37 | v6 / 41 | 0.41 | 0.51 |
| Medium vCard (name, company, phone, email) | 135 | v7 / 45 | v8 / 49 | 0.35 | 0.44 |
| **Existing \`mockups/roman.vcf\`** (name, company, title, phone, email, address, 2 URLs) | 324 | v12 / 65 | **v13 / 69** | 0.26 | **0.32** |

![URL QR vs vCard QR at the same printed size](vcard-vs-url-qr-density-25mm.png)

*Both codes are drawn at the same physical size (25 mm including the quiet zone). Both decode correctly with zbarimg on screen; the issue is print resolution and real-world scanning, not whether the code is valid.*

- A stripped vCard (name + phone only) is still denser than the URL, and it drops the email, company and website.
- **Keep the URL short.** Don't add UTM parameters to the printed code; track scans on the server instead.
- Whichever code is chosen: black on white, matte finish (gloss causes glare), at least 4 mm from the trimmed edge, and **scan a physical proof on an iPhone and a Samsung** before ordering (Qordway, UseQR).

---

## 3. How phones handle each format

### Scanning a vCard QR
- **iPhone Camera:** Apple's own iOS 11 tech talk says that for contact QR codes, "tapping on this notification shows you a preview of the contact card with options to save to your contacts list". iOS also reads the shorter MeCard format. ([Apple Developer, QR Code Recognition on iOS 11](https://developer.apple.com/videos/play/tech-talks/206/)). Apple's current support page only describes scanning in general terms. ([Apple Support](https://support.apple.com/guide/iphone/scan-a-qr-code-iphe8bda8762/ios))
- **Android camera / Google Lens:** stock camera apps since about Android 8 usually support vCard and show the contact name, then "add to contacts" ([Android Stack Exchange, 2023](https://android.stackexchange.com/questions/254105/how-can-i-import-a-vcard-file-contact-information-via-a-qr-code-into-android-c)). The same thread reports scanner apps that showed **only raw vCard text**. Vendor guides agree that "some older phones show the raw text first" ([QRFlow](https://qrflow.codes/help/vcard-qr-code)). Samsung's Contacts app has its own "Scan QR code" ([Samsung support](https://www.samsung.com/us/support/answer/ANS10001925/) covers the camera and quick-settings QR scanner).

### Scanning a URL QR
- Both iPhone and Android show a **banner with the URL and wait for a tap**; nothing opens automatically. For URLs, Lens often shows the domain and page title before opening ([UseQR, checking a QR code before opening](https://useqr.app/docs/security/how-to-check-a-qr-code-before-opening); [UseQR, Google Lens](https://useqr.app/docs/scanning/google-lens-qr-scanning)). On a card printed with \`spektrumbau.sk\`, the visible domain matches the printed one, which builds trust.

### Tapping "Uložiť kontakt" (.vcf) on a web page
- **iOS Safari:** opens a contact preview sheet. The known trap: in older iOS the top-left **"Done" closed the sheet without saving**, and the user had to scroll down to "Create New Contact". HiHello raised this in an open letter to Apple in 2022 ([HiHello](https://www.hihello.com/blog/dear-apple-lets-improve-contact-saving); [OpenRadar FB11965624](http://www.openradar.appspot.com/FB11965624)). Popl's current help page describes iPhone users confirming with a **check mark (Done)** at the top right ([Popl help](https://support.popl.co/en/articles/8728463-how-others-save-your-information)). A UI recreation dated Nov 2026 says iOS 26 shows the card "with done and share; done, it is in Contacts" ([ui.adriangalilea.com](https://ui.adriangalilea.com/contacts-app)). I couldn't check this on a real device, so **test it on a current iPhone**.
- **Android Chrome:** usually **downloads** the .vcf as a file. The user then taps the download notification or the file and picks Contacts. A developer describes this as "a much worse UX" than iOS ([Stack Overflow, 2022](https://stackoverflow.com/questions/74887107/open-vcard-file-in-contacts-app-from-browser-android)). Zotiba (Oct 2026): "Often downloads the file and shows a small notification instead of opening Contacts… Someone walking away never taps the notification." ([Zotiba](https://zotiba.com/blog/why-saved-contacts-fail-vcard-iphone-android/)). Popl's Android flow is "Save Contact → Save to Contacts → Add Contact".
- **In-app browsers** (Instagram, Facebook, WhatsApp link previews): can fail to hand a .vcf to Contacts, especially if the file is built in JavaScript as a \`blob:\` URL. Serve it from the server with \`Content-Type: text/vcard\` ([Beeps](https://blog.beepscard.com/vcard-qr-code-in-app-browser-download-fix/); [Zotiba](https://zotiba.com/blog/why-saved-contacts-fail-vcard-iphone-android/)). A camera-scanned QR opens in the normal browser, so this mainly matters when the link is shared in chat.
- **vCard file quality:** blank lines, wrong line endings, or vCard 2.1 can make a contact save with only a name ([Zotiba](https://zotiba.com/blog/why-saved-contacts-fail-vcard-iphone-android/)). The existing \`roman.vcf\` is vCard 3.0 with CRLF line endings, which is correct. Check that "Ondruška" and "Konateľ" show with correct diacritics on both phones.

### Other differences

| Factor | vCard QR | URL QR → spektrumbau.sk/roman |
| --- | --- | --- |
| Taps to a saved contact | 1 scan + confirm (if the scanner recognises vCard) | 1 scan + open link + "Uložiť kontakt" + confirm; on Android often + open the downloaded file |
| Needs internet | No | Yes (mobile data or Wi-Fi) |
| Code density at card size | High (v13 for Roman's full vCard) | Low (v3) |
| Can be changed after printing | No, reprint | Yes, edit the page |
| Analytics | None | Page views, clicks on Save / call / WhatsApp |
| Photo, projects, reviews on the landing | No | Yes (Roman's portrait, recent jobs, Google rating) |
| Shows call / WhatsApp directly | Only after saving to Contacts | Yes, buttons on the page |
| Privacy for the scanner | No server involved | Server logs a visit |

---

## 4. Tradespeople and small contractors

- I found **no case study or dataset specific to tradespeople** that compares vCard QR with URL QR.
- Vendor content aimed at contractors (e.g. [TradePass, a vendor comparing itself with HiHello/Popl](https://tradepassapp.com/blog/best-digital-business-cards-for-contractors)) lists "one-tap contact saving" as the top need, but gives no conversion data and is self-promotional.
- UK tradesperson NFC vendors recommend **NFC plus a printed QR on the same card**, both opening the same live profile ([KonarCard](https://www.konarcard.com/blog/nfc-cards-vs-qr-codes-for-tradespeople)). Also vendor marketing.
- Practical point from Qordway: "Many don't [scan]. They photograph the card, or file it." So **keep Roman's name, phone and website printed on the card** as well.

---

## 5. Hybrid options

1. **URL page with a prominent Save-contact button (recommended base).** Gets the vCard result after one extra tap, and adds editability, tracking, photo and links (Cardly, Qordway, QR Lion).
2. **Auto-offer the vCard on page load.** Some platforms have an "Auto-Save Contact" option that downloads the vCard when the landing page opens ([QRCodeChimp help](https://help.qrcodechimp.com/article/462-what-is-the-auto-save-contact-option-in-the-contact-us-section)). On Android it still only downloads a file, and automatic downloads can look intrusive. **Not recommended**; a large visible button is clearer.
3. **NFC + QR on the same printed card.** NFC costs extra per card (chip cards), but a tap is quicker than a scan. The Japanese TrailCard sample shows NFC openings far outnumbering QR (86% vs 12%), but that sample is small and vendor-run. Worth considering only if Roman wants premium PVC/NFC cards; a normal paper card can't carry NFC.
4. **Apple Wallet / Google Wallet pass.** The page can offer "Add to Wallet"; the pass can carry a QR whose content is the vCard or the URL, and passes can be updated after issue ([PassKit](https://help.passkit.com/en/articles/11936839-an-introduction-to-dynamic-digital-business-cards)). This is for Roman himself to show his card from his phone. It doesn't change what is printed on the paper card. Low priority.
5. **Two codes on the card (one vCard, one URL):** wastes space and confuses people. Not recommended.

---

## 6. Recommendation for Roman's card

1. **Print the URL QR** \`https://spektrumbau.sk/roman\` on the back, **at least 20–25 mm** including the quiet zone, black on white, matte. It matches the QR already in the mockup (\`mockups/qr-roman.png\` decodes to \`https://spektrumbau.sk/roman\`).
2. **Label it** "Naskenujte a uložte si kontakt" or "Môj kontakt a realizácie". Print the phone number and web address on the card too.
3. **Landing page:** Roman's portrait, name, "SPEKTRUM BAU", then **"Uložiť kontakt"** as the first, largest button (above the fold), then call, WhatsApp, and a link to the main site / projects.
4. **Serve the .vcf from the server** (\`Content-Type: text/vcard; charset=utf-8\`), not a JavaScript blob. On the page, add a one-line hint for Android, e.g. "Ak sa kontakt nestiahne, otvorte súbor z upozornení."
5. **Analytics:** count visits to /roman and clicks on Uložiť kontakt / call / WhatsApp with privacy-friendly analytics. A "save" click is only a proxy: it doesn't prove the contact ended up in the phone's address book.
6. **Test before printing:** a printed proof, scanned with iPhone Camera, a Samsung camera and Google Lens, on Wi-Fi and on mobile data. Check the .vcf save flow on iOS Safari and Android Chrome, including the diacritics.

---

## Sources

- Apple Developer, QR Code Recognition on iOS 11: https://developer.apple.com/videos/play/tech-talks/206/
- Apple Support, Scan a QR code with iPhone: https://support.apple.com/guide/iphone/scan-a-qr-code-iphe8bda8762/ios
- The Uptime Report, iPhone market share by country (StatCounter): https://theuptimereport.com/iphone-market-share-by-country/
- GS1 Ireland, How big should a QR code powered by GS1 be?: https://resources.gs1ie.org/helpdesk/how-big-should-a-qr-code-powered-by-gs1-be
- UseQR, QR code size for a business card: https://useqr.app/docs/print/qr-code-size-for-a-business-card
- UseQR, checking a QR code before opening: https://useqr.app/docs/security/how-to-check-a-qr-code-before-opening
- UseQR, Google Lens and QR scanning: https://useqr.app/docs/scanning/google-lens-qr-scanning
- Qordway, QR codes for business cards: https://qordway.com/qr-codes/use-cases/business-cards/
- Cardly, vCard QR vs URL QR: https://cardly.page/blog/vcard-qr-code-vs-url-qr-code
- Utiliome, vCard QR vs website link, density: https://utiliome.com/blog/vcard-qr-vs-url-on-business-cards/
- QR Lion, vCard QR vs website link: https://qrlion.io/blog/vcard-qr-vs-website-business-card
- Yuzool, add a contact from a QR code: https://www.yuzool.com/business-card/add-contact-from-qr-code/
- QRFlow, vCard QR on iPhone and Android: https://qrflow.codes/help/vcard-qr-code
- Android Stack Exchange, import vCard via QR on Android: https://android.stackexchange.com/questions/254105/how-can-i-import-a-vcard-file-contact-information-via-a-qr-code-into-android-c
- Samsung, ways to scan a QR code: https://www.samsung.com/us/support/answer/ANS10001925/
- Stack Overflow, open vCard in contacts app from Android browser: https://stackoverflow.com/questions/74887107/open-vcard-file-in-contacts-app-from-browser-android
- HiHello, open letter on contact saving (2022): https://www.hihello.com/blog/dear-apple-lets-improve-contact-saving
- OpenRadar FB11965624: http://www.openradar.appspot.com/FB11965624
- UI recreation of iOS contacts import: https://ui.adriangalilea.com/contacts-app
- Zotiba, why saved contacts fail: https://zotiba.com/blog/why-saved-contacts-fail-vcard-iphone-android/
- Beeps, in-app browsers and .vcf: https://blog.beepscard.com/vcard-qr-code-in-app-browser-download-fix/
- Popl help, how others save your contact info: https://support.popl.co/en/articles/8728463-how-others-save-your-information
- HiHello 2024 Recap: https://www.hihello.com/blog/hihello-2024-recap-reflecting-on-a-year-of-innovation-impact-and-connection
- HiHello 2025 Recap: https://www.hihello.com/blog/hihello-2025-recap
- Blinq vs Popl: https://blinq.me/comparison/blinq-vs-popl
- Uniqode, tracking digital business card engagement: https://www.uniqode.com/blog/digital-business-card-basics/how-to-track-digital-business-card-engagement
- Radius NFC, tap-to-save benchmark: https://radiusnfc.com/learn/what-is-good-tap-to-save-conversion-rate
- vBizCard, analytics KPIs: https://vbizcard.my/guides/digital-card-analytics-kpis.php
- Lenkli, QR scan-rate benchmarks by placement: https://lenkli.com/blog/statistics/qr-code-scan-rate-benchmarks-by-placement
- Linkbreakers, QR conversion benchmarks: https://linkbreakers.com/help/article/qr-code-conversion-rate-benchmarks
- PrintRuler, business card statistics: https://printruler.com/data/business-card-statistics/
- TrailCard data (Japan): https://trailcard.app/data
- TradePass, digital business cards for contractors: https://tradepassapp.com/blog/best-digital-business-cards-for-contractors
- KonarCard, NFC vs QR for tradespeople: https://www.konarcard.com/blog/nfc-cards-vs-qr-codes-for-tradespeople
- QRCodeChimp, Auto-Save Contact: https://help.qrcodechimp.com/article/462-what-is-the-auto-save-contact-option-in-the-contact-us-section
- PassKit, dynamic digital business cards in Wallet: https://help.passkit.com/en/articles/11936839-an-introduction-to-dynamic-digital-business-cards
