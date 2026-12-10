# SPEKTRUM BAU: layout breakdown of Amélia Hyžová's draft site

Source: 29 screenshots in `/workspace/spektrumbau/files/whatsapp-2026-12/`:
- 21 mobile: `2026-11-30_1935_website-mobile-mockup-01…21.jpeg` (945×2048)
- 8 desktop: `2026-11-30_1940_website-desktop-mockup-01…08.jpeg` (2048×1535)

All of them show the same HTML file, **`spektrum-bau-upravene-logo.html`**, opened in the ChatGPT app's file preview. The preview bar shows only that file name. **No live demo URL appears in any screenshot or file name.** No .md file was opened.

Abbreviations: **M01–M21** = mobile mockups, **D01–D08** = desktop mockups, by file number.

---

## 0. Screenshot order (page order, top to bottom)

**Desktop (8):** D01 → D02 → D03 → D04 → **D08** → **D07** → **D05** → **D06**

| Page pos. | File | Shows |
|---|---|---|
| 1 | D01 | Logo block, nav, hero |
| 2 | D02 | 01 / REMESLO: Čo realizujeme (3×3) |
| 3 | D03 | Materiály a kvalita (3×2); dark "02" starts at the bottom |
| 4 | D04 | 02 / KLIENTSKY SERVIS: Nadštandardné služby a ceny |
| 5 | D08 | Two rust jump tiles, then 03 / DOKUMENTOVANÁ REALIZÁCIA: Tri úrovne dokumentácie |
| 6 | D07 | Collapsed "Porovnať…" accordion, then the SPEKTRUM ARCHÍV explainer |
| 7 | D05 | 04 / SPEKTRUM KOMFORT, then O nás / Naša filozofia |
| 8 | D06 | 05 / NÁŠ ŠTANDARD: Ako prebieha spolupráca, then 07 / KONTAKT (form cut off) |

**Mobile (21):** M21 → M20 → M19 → M18 → M17 → M16 → M15 → M14 → M13 → M12 → M11 → M10 → M09 → **M05** → **M06** → **M07** → **M08** → **M04** → M03 → M02 → M01

The mobile files mostly run **bottom-up**, apart from the M05–M08 block.

| Page pos. | File | Shows |
|---|---|---|
| 1 | M21 | Logo, nav (2 rows), Objednať obhliadku, hero, first hero button |
| 2 | M20 | Both hero buttons stacked, then 01 / REMESLO start |
| 3 | M19 | Service cards: Kúpeľne, Obklady, Podlahy, Dekoratívne povrchy (start) |
| 4 | M18 | Dekoratívne povrchy, Elektroinštalácie, Vodoinštalácie, Bazény |
| 5 | M17 | Bazény, Búracie a dokončovacie práce, then Materiály a kvalita start |
| 6 | M16 | Materials start: Veľkoformátová keramika, Prírodný a technický kameň, Drevo a vinyl (start) |
| 7 | M15 | Drevo a vinyl, Dekoratívne povrchy, Kalené sklo, Technické stavebné systémy (start) |
| 8 | M14 | Technické stavebné systémy and footnote, then 02 / KLIENTSKY SERVIS start |
| 9 | M13 | Refund banner, Odborná obhliadka, Detailný položkový rozpočet, next card (start) |
| 10 | M12 | Výber, nákup a doprava materiálov, Stavebný dozor, Porekonštrukčné upratovanie |
| 11 | M11 | Last service card, footnote, the two rust jump tiles, then 03 start |
| 12 | M10 | 03 / DOKUMENTOVANÁ REALIZÁCIA, SPEKTRUM FOTO card |
| 13 | M09 | SPEKTRUM VIDEO card, SPEKTRUM ARCHÍV card (start) |
| 14 | M05 | SPEKTRUM ARCHÍV card, "Porovnať všetky dokumentačné balíky" accordion |
| 15 | M06 | Accordion, ARCHÍV illustration card, "O desať rokov budete vedieť viac." (start) |
| 16 | M07 | SPEKTRUM ARCHÍV explainer text, CTAs, disclaimer |
| 17 | M08 | Disclaimer, then 04 / SPEKTRUM KOMFORT start |
| 18 | M04 | Rest of KOMFORT, then O nás / Naša filozofia |
| 19 | M03 | 05 / NÁŠ ŠTANDARD: process (2×3), then 07 / KONTAKT (start) |
| 20 | M02 | 07 / KONTAKT: text and form |
| 21 | M01 | Form end, submit button, footer |

I checked overlaps between consecutive shots (bottom edge of one against top edge of the next). There are no gaps, and the section numbering is consistent: 01, 02, 03, 04, 05, **07**.

Overview sheets (in `/workspace/spektrumbau/hyzova-layout/`): `desktop_order_check.jpg`, `mobile_order_check.jpg`.

---

## 1. Section by section, top to bottom

### A. Header / logo block + navigation (dark)
- **Layout, desktop:** a very tall, centred logo block. The 3D house-and-bars logo sits above a short gold line, with the serif wordmark "SPEKTRUM BAU s.r.o." in gold below it. Under that is a full-width nav bar: links on the left, CTA on the right, and a thin orange rule under the bar. The dark background has a faint isometric-cube pattern.
- **Layout, mobile:** the same centred stack. The logo takes about a third of the screen height. The nav links wrap onto two centred rows, and "Objednať obhliadku ↗" becomes a full-width orange button.
- **Nav items:** Čo realizujeme · Materiály · **Nadštandardné služby** (highlighted in orange) · O nás · Kontakt. CTA: **Objednať obhliadku ↗**.
- There's no hamburger menu on mobile; all links are shown. The nav is not sticky: it doesn't appear in any later screenshot.

### B. Hero (dark, same background as the header)
- **Eyebrow:** "VIAC AKO 10 ROKOV NA TRHU"
- **H1:** "Kompletné stavebné a rekonštrukčné práce"
- **Sub:** "Byty, domy, kúpeľne, veľkoformátové obklady, podlahy, schodiská a technické inštalácie." / "Kvalitné materiály, precízna práca a komplexný servis."
- **CTAs:** "Čo realizujeme ↓" (orange, filled) and "Nadštandardné služby ↓" (outlined). On desktop they sit side by side; on mobile they are stacked and full width.
- Everything is centred. **There is no photo, video, project image or trust strip in the hero.** It's text and logo only.

### C. 01 / REMESLO: "Čo realizujeme" (white)
- **Header:** split. Headline on the left; on the right "Od kompletnej rekonštrukcie až po špecializované remeselné práce. Cena individuálne podľa rozsahu."
- **Layout:** 9 white cards in a **3×3 grid** on desktop, one column on mobile. Each card has a thin copper/brown top border, a bold title, a bold lead line and grey body text. There are no images or icons.
- **Cards:**
  1. Kompletné rekonštrukcie: "Byty, rodinné domy a komerčné priestory na kľúč."
  2. Kúpeľne na kľúč: "Od demontáže až po montáž sanity."
  3. Obklady a dlažby: "Interiér, exteriér a veľkoformátová keramika."
  4. Podlahy a schodiská: "Precízna pokládka a technicky náročné detaily."
  5. Dekoratívne povrchy: "Mikrocement a benátsky štuk."
  6. Elektroinštalácie: "Kompletné elektrické rozvody a osvetlenie."
  7. Vodoinštalácie: "Rozvody vody, odpadu a montáž sanity."
  8. Bazény: "Realizácia a obklady bazénov."
  9. Búracie a dokončovacie práce: "Príprava priestoru a finálne úpravy."
- **CTAs:** none inside the cards.

### D. MATERIÁLY / DLHODOBÁ HODNOTA: "Materiály a kvalita" (light grey #f4f4f4), unnumbered
- **Header:** split. Headline on the left; on the right "Pracujeme výhradne s kvalitnými, overenými a modernými materiálmi vhodnými pre konkrétnu realizáciu. Správna voľba a precízna montáž pomáhajú predĺžiť životnosť a šetriť vašu peňaženku v budúcnosti."
- **Layout:** 6 cards in a **3×2 grid** on desktop, one column on mobile. Each card has an illustrated texture swatch on top (abstract rendered tiles, wood, stone or glass, not photos) and a title and one-line description below.
- **Cards:** Veľkoformátová keramika · Prírodný a technický kameň · Drevo a vinyl · Dekoratívne povrchy · Kalené sklo · Technické stavebné systémy (hydroizolácie, podkladové a nivelačné materiály, lepidlá a inštalačné systémy).
- **Footnote:** "Konkrétne značky a výrobky vyberáme podľa technických požiadaviek a odsúhlaseného rozpočtu. Vzorky povrchov sú ilustračné."
- **CTAs:** none.

### E. 02 / KLIENTSKY SERVIS: "Nadštandardné služby a ceny" (dark)
- **Header:** split. Headline on the left; on the right "Vyberte si služby, ktoré vám ušetria čas a poskytnú lepší prehľad o rekonštrukcii. Všetky uvedené ceny sú s DPH."
- **Banner:** full-width, pale peach (#fef0e5) with an orange left bar: "Pri objednaní príslušnej realizácie vám uhradenú obhliadku aj položkový rozpočet odpočítame v plnej výške."
- **Layout:** 5 dark cards, orange top border, gold price. Desktop shows **3 on the top row and 2 on the bottom**; mobile is one column.
  1. Odborná obhliadka: **50 €** s DPH
  2. Detailný položkový rozpočet: **od 150 €** s DPH
  3. Výber, nákup a doprava materiálov: **od 290 €** s DPH
  4. Stavebný dozor: **Dohodou**
  5. Porekonštrukčné upratovanie: **Dohodou**
- **Card CTA:** "Mám záujem →" (text link, orange)
- **Footnote:** "Všetky uvedené ceny sú vrátane DPH. Rozsah a konečnú cenu služieb dohodneme vopred."

### F. Jump tiles (dark, continues the dark band of E)
- Two large **rust (#a54e21)** rectangular tiles, side by side on desktop and stacked on mobile:
  - "FOTO · VIDEO · ARCHÍV / Dokumentačné balíky ↓"
  - "SPEKTRUM KOMFORT / Rekonštrukcia bez starostí ↓"
- These are in-page anchors to sections G and I.

### G. 03 / DOKUMENTOVANÁ REALIZÁCIA: "Tri úrovne dokumentácie rekonštrukcie" (white)
- **Header:** split. Headline on the left; on the right "Vyberte si úroveň dokumentácie svojej rekonštrukcie. Od obrazového záznamu až po technickú históriu nehnuteľnosti."
- **Layout:** 3 pricing cards in a row on desktop, stacked on mobile. Light bordered cards, with tick-list features and a button at the bottom.
  1. 01 / FOTOGRAFIE, **SPEKTRUM FOTO, od 249 €** s DPH: "Fotografická história rekonštrukcie." 4 ticks. Button "Mám záujem ↗" (outline).
  2. 02 / FOTO + VIDEO, **SPEKTRUM VIDEO, od 399 €** s DPH: "Rekonštrukcia v obraze aj pohybe." 4 ticks. Button "Mám záujem ↗" (outline).
  3. **SPEKTRUM ARCHÍV, od 690 €** s DPH, highlighted with an orange border and a gold badge "ODPORÚČAME PRI KOMPLETNEJ REKONŠTRUKCII": "Technická pamäť vašej nehnuteľnosti." 5 ticks. Button "Preskúmať ARCHÍV ↗" (orange, filled).
- Below the cards: a collapsed accordion "► Porovnať všetky dokumentačné balíky", then the note "Základná kontrola kvality, potrebné kontrolné fotografie a povinná dokumentácia sú súčasťou dohodnutej realizácie. Platené balíky sú rozšíreným, systematicky spracovaným výstupom pre zákazníka."

### H. SPEKTRUM ARCHÍV explainer: "O desať rokov budete vedieť viac." (warm beige #e9e6dd), unnumbered
- **Layout:** two columns on desktop. On the left is a dark-framed "document" mockup: "SPEKTRUM BAU / ILUSTRAČNÁ UKÁŽKA · ARCHÍV rekonštrukcie", with a floor-plan line drawing and "01 / TECHNICKÁ HISTÓRIA · 02 / MATERIÁLY". On the right is the text. On mobile the mockup comes first and the text follows.
- **Eyebrow:** "SPEKTRUM ARCHÍV / OD 690 € S DPH"
- **Copy:** "Čo je za obkladom? Aký odtieň farby bol použitý? Ktorý výrobca dodal podlahu? Uchovajte si zdokumentované informácie o svojej investícii."
- **Bullets:** História etáp, dátumy a opisy prác podľa miestností · Fotografická evidencia viditeľných rozvodov a konštrukcií pred zakrytím · Materiálová karta: výrobky, kódy, odtiene a dodávatelia · Dostupné revízie, technické listy, záruky a odporúčania na údržbu · PDF s usporiadanými fotografickými a video prílohami.
- **CTAs:** "Prezrieť ukážku obsahu" (orange) and "Objednať ARCHÍV" (outline). Side by side on desktop, stacked on mobile.
- **Disclaimer:** "Archív má evidenčný charakter. Nenahrádza projekt, revízie ani odborné zameranie…"

### I. 04 / SPEKTRUM KOMFORT: "Vaša rekonštrukcia. Náš servis. Váš komfort." (dark)
- **Layout:** two columns on desktop, stacked on mobile. Left: eyebrow, 3-line headline, "Pre klientov žijúcich v zahraničí, investorov aj každého, kto nemá čas pravidelne navštevovať stavbu.", the gold price **od 1 490 €** s DPH and the CTA "Mám záujem o KOMFORT ↗". Right: 5 bullet points (Osobný koordinátor… · Výber, objednávanie… · Týždenné reporty… · Videokonzultácie… · Prehľad harmonogramu…), then "SPEKTRUM ARCHÍV je voliteľným rozšírením za zvýhodnených podmienok. Rovnaké činnosti neúčtujeme duplicitne." and a small print note about the price.
- On mobile the price and CTA come **before** the bullet list.

### J. O NÁS / NAŠA FILOZOFIA: "Investujte do kvality dnes. Ušetrite v budúcnosti." (white), unnumbered
- **Layout:** split, headline left and two paragraphs right on desktop; stacked on mobile.
- **Copy:** "SPEKTRUM BAU pôsobí na trhu viac ako 10 rokov…" / "Pracujeme výhradne s kvalitnými, overenými a modernými materiálmi… predĺžiť životnosť rekonštrukcie a predchádzať zbytočným opravám."
- **No photo, no Roman, no team, no CTA.**

### K. 05 / NÁŠ ŠTANDARD: "Ako prebieha spolupráca" (light grey #f4f4f4)
- **Header:** split. Intro on the right: "Transparentný rozsah, odsúhlasovanie zmien, interná kontrola kvality a protokolárne odovzdanie patria k nášmu štandardu."
- **Layout:** 6 steps. Desktop is **3 columns × 2 rows**, mobile is **2 columns × 3 rows**. Each step has a copper top rule, a large copper number and a bold title with a one-line description:
  01 Kontakt: Vaše predstavy a požiadavky. · 02 Obhliadka: Posúdenie možností. · 03 Rozpočet: Dohoda o rozsahu a cene. · 04 Príprava: Materiály a harmonogram. · 05 Realizácia: Práce a kontrola kvality. · 06 Odovzdanie: Dielo a dohodnuté služby.

### L. 07 / KONTAKT: "Začnime váš projekt." (dark)
- **Section number 06 is skipped** in the eyebrow numbering; 05 goes straight to 07.
- **Layout:** two columns on desktop (text left, form right); stacked on mobile (text, then form).
- **Text:** "Napíšte nám, čo plánujete. Spoločne nájdeme vhodné riešenie podľa vašich predstáv a rozpočtu." / "Úvodná telefonická konzultácia zdarma." / "Odborná obhliadka 50 € s DPH." / "Telefón, e-mail a firemné údaje budú doplnené pred zverejnením."
- **Form:** Meno a priezvisko · E-mail · Telefón · Lokalita nehnuteľnosti · Požadovaná služba (select, "Kompletná rekonštrukcia") · Vaše požiadavky (textarea). Button: **"Odoslať nezáväzný dopyt ↗"** (orange, full width). Note: "Ukážkový formulár – v prototype sa údaje nikam neodosielajú."

### M. Footer (dark), captured only on mobile (M01)
- Small logo, then "SPEKTRUM BAU · Vizuálny prototyp" and "Ilustračná grafika a vzorky · Ceny s DPH · **Referencie doplníme**".
- No contact details, links, social icons or legal links.

---

## 2. Visual hierarchy

- **What draws the eye first:** the oversized 3D logo and the gold serif wordmark. Together with the nav they fill roughly the **top half of the first desktop screen**, and the hero headline only starts below that. On mobile the logo block plus nav and CTA take more than half of the first screen, so the H1 and its buttons sit low. The first hero button ("Čo realizujeme ↓") is partly covered by the ChatGPT input bar in M21, and the second one ("Nadštandardné služby ↓") only appears in M20.
- **Headline scale:** the logo wordmark is the largest type. Next comes the hero H1 (white, bold, sans). Section H2s are a step smaller and bold. Card titles, prices (large, gold) and body text follow. Eyebrows are small, uppercase, letter-spaced and copper or peach.
- **Recurring header pattern:** each section has a split header, with the eyebrow and H2 on the left and a short intro paragraph on the right. It's consistent and tidy.
- **Colour:**
  - Dark charcoal ≈ **#202125** (faint cube pattern), white #ffffff, light grey #f4f4f4, warm beige #e9e6dd for the ARCHÍV block.
  - CTA orange ≈ **#f07929**; the jump tiles are a darker rust ≈ **#a54e21**.
  - **Gold** is used for the logo and wordmark and for the **prices on dark cards** (50 €, od 150 €, od 290 €, od 1 490 €). Gold on dark has good contrast.
  - Eyebrows on light backgrounds are a **dark copper/brown**, not light gold, so they stay readable.
  - **No gold-on-cream low-contrast problem appears in this draft.** The risk would come back if gold were used for text on the beige ARCHÍV block or on white.
- Dark and light sections alternate in a steady rhythm: dark (header and hero) → white (services) → grey (materials) → dark (extra services and jump tiles) → white (documentation) → beige (ARCHÍV) → dark (KOMFORT) → white (about) → grey (process) → dark (contact and footer).

## 3. Spacing and rhythm

- **Desktop:** generous and consistent. Side margins are about 8 % of the width, and section padding top and bottom is ample. Card gutters are even, and the split headers line up across sections.
- **Mobile:** side margins are about 4–5 %. The vertical padding is still roomy, but with one column the page gets very long. The services section is 9 stacked cards and materials is 6 stacked swatch cards. The documentation packages are three tall cards in a row, followed by the ARCHÍV explainer. There is a lot of text and little imagery, so mobile feels text-heavy and dense even though the spacing itself is fine.
- The logo block takes a lot of vertical space at the top on both breakpoints.

## 4. Notable design patterns, and what's working vs weak

**Patterns used**
- A centred "logo monument" header, like a brand splash, before the hero.
- Split section headers (headline left, intro right) with numbered eyebrows ("01 / REMESLO", "02 / KLIENTSKY SERVIS"…).
- Card grids with a copper or orange top border.
- Pricing cards with tick lists and a "recommended" badge (ARCHÍV).
- Two large in-page jump tiles (FOTO · VIDEO · ARCHÍV / SPEKTRUM KOMFORT).
- A collapsed "Porovnať všetky…" accordion.
- A document mockup illustration for the ARCHÍV.
- A 6-step numbered process grid.

**Working**
- Strong, consistent brand look: dark, gold and orange, matching the logo. Premium feel.
- **Transparent pricing** for the extra services and documentation packages, including the refund promise ("uhradenú obhliadku aj položkový rozpočet odpočítame v plnej výške") and the free phone consultation. This supports "transparentné ceny".
- A **process section exists** (6 steps, from contact to handover), which matches the agreed "transparent process".
- Quality and durability messaging is present in the copy: "predĺžiť životnosť", "Investujte do kvality dnes. Ušetrite v budúcnosti.", "overenými a modernými materiálmi".
- The ARCHÍV idea (documented history of the renovation) is a genuine differentiator and is explained well.

**Weak or missing, judged against the agreed direction**

| Agreed direction | In Hyžová's draft |
|---|---|
| Case studies over plain galleries | **Missing.** No gallery, no references, no case studies. The footer literally says "Referencie doplníme". |
| Transparent process section | **Present but thin.** 6 steps with a one-line description each, no detail on change approval, quality control or handover protocol. |
| Material mini-guides | **Missing.** The materials section is 6 category cards with illustrated swatches and one line each, with no durability, origin or care facts. |
| Roman shown in person | **Missing.** No photo of Roman or the team anywhere. The "O nás" section is text only. |
| Trust strip under the banner: "Poctivá práca. Transparentné ceny. Žiadne podvody." | **Missing.** |
| High-quality, durable positioning | **Partly.** The copy says it, but the hero H1 "Kompletné stavebné a rekonštrukčné práce" is generic, and there are no proof points (projects, photos, reviews, certifications). |

Other issues:
- **No real photography at all.** The hero, services and materials use no photos, only illustrated swatches and a diagram. For a renovation company this is the biggest visual weakness.
- The logo block pushes the message and CTAs down.
- Too many paid add-ons early: extra services, documentation packages and KOMFORT take up a large share of the page, ahead of the about and process sections.
- Prototype leftovers: "Vizuálny prototyp", "Ukážkový formulár…", "Telefón, e-mail a firemné údaje budú doplnené…".
- Section numbering skips 06.

## 5. Mobile vs desktop differences

- **Nav:** desktop has one row with the CTA on the right. Mobile wraps the links onto two centred rows, with a full-width CTA below. There's no hamburger on either.
- **Hero CTAs:** side by side on desktop; stacked and full width on mobile, and the second one falls below the fold.
- **Grids:**
  - Services: 3×3 → 1 column.
  - Materials: 3×2 → 1 column.
  - Extra services: 3+2 → 1 column.
  - Documentation packages: 3 across → stacked. The ARCHÍV card keeps its orange highlight.
  - Process: 3×2 → **2×3** (mobile keeps two columns).
- **Two-column splits** (ARCHÍV explainer, KOMFORT, About, Contact) become stacked on mobile. In the ARCHÍV explainer the illustration comes first. In KOMFORT the price and CTA come before the bullets.
- **Jump tiles:** side by side → stacked.
- **Typography:** mobile headlines wrap onto more lines. The hierarchy stays the same.
- **Footer:** only captured in the mobile set (M01). The desktop set ends inside the contact form (D06), so the desktop footer isn't shown.
