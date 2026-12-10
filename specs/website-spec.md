# Website spec draft: component-by-component plan

> Moved here from `docs/research/website-spec-draft.md` (a pointer remains there). Mobile-first requirements are collected in [mobile-first.md](./mobile-first.md). Related specs: [Roman contact page](../docs/research/roman-contact-page.md), [hero concepts](../docs/research/hero-brainstorm.md).

*Archived 10 Dec 2026. Working draft for the SPEKTRUM BAU site (spektrumbau.sk). Baseline: Amélia Hyžová's draft site, analysed in [hyzova-layout-breakdown.md](../research-exports/hyzova-layout-breakdown.md). Supporting research: [best-practices.md](../research-exports/best-practices.md), [textures.md](../references/textures/textures.md), [materials-research.md](../research-exports/materials-research.md), [vcard-vs-url-qr.md](../research-exports/vcard-vs-url-qr.md).*

## Stack and hosting

- **Astro** (static site), **GSAP** (motion), **OGL** (WebGL textures), **PHP mailer** for the contact form, hosted on **Webglobe**.
- Local project folder: `/workspace/spektrumbau/website-repo/` (the placeholder page, README and FTP-deploy workflow live only on the local `main` branch and are not part of this research archive). The GitHub repo `jjur/spektrumbau-website` exists and this archive lives on its `research` branch; `main` is intentionally not published.
- Manual upload path exists via `/workspace/spektrumbau/wg_upload.sh`. Secrets stay in env / GitHub secrets only.

## Brand colours and contrast

| Colour | Hex |
|---|---|
| Anthracite | `#242528` |
| Gold | `#F4C34D` |
| Cream | (light background) |

| Pair | Ratio | Use |
|---|---|---|
| Gold on anthracite | 9.31:1 | gold text and buttons OK |
| Anthracite on cream | 13.61:1 | body text OK |
| Gold on cream | **1.46:1** | **fails**; gold on cream only for lines, icons and decoration |

WCAG AA: 4.5:1 normal text, 3:1 large text. Hyžová's draft uses dark charcoal ≈ #202125, CTA orange ≈ #f07929, rust ≈ #a54e21, warm beige #e9e6dd; its eyebrows on light backgrounds are dark copper, so it has no gold-on-cream problem yet.

## Baseline: what Hyžová's draft has and lacks

Page order (top to bottom): header/logo block + nav → hero → 01 / REMESLO "Čo realizujeme" (9 cards, 3×3) → MATERIÁLY "Materiály a kvalita" (6 category cards with illustrated swatches) → 02 / KLIENTSKY SERVIS (paid extra services) → two rust jump tiles → 03 / DOKUMENTOVANÁ REALIZÁCIA (FOTO / VIDEO / ARCHÍV packages) → SPEKTRUM ARCHÍV explainer → 04 / SPEKTRUM KOMFORT → O nás / filozofia → 05 / NÁŠ ŠTANDARD (6-step process) → 07 / KONTAKT (6-field form) → footer.

| Agreed direction | In Hyžová's draft |
|---|---|
| Real-photo hero | **Missing.** Text and logo only; the oversized centred logo block takes about half the first screen. |
| Case studies over galleries | **Missing.** Footer says "Referencie doplníme". |
| Transparent process section | Present but thin (6 steps, one line each). |
| Material mini-guides | **Missing.** 6 categories, illustrated swatches, one line each, no facts. |
| Roman in person | **Missing.** "O nás" is text only. |
| Trust strip | **Missing.** |
| Durable, high-quality positioning | Partly: in the copy, but the H1 "Kompletné stavebné a rekonštrukčné práce" is generic, with no proof points. |

Other issues: no real photography anywhere; many paid add-ons early on the page; prototype leftovers ("Vizuálny prototyp", "Ukážkový formulár"); section numbering skips 06.

**Working (keep):** consistent dark/gold brand look, transparent pricing for extra services with the refund promise, the process section, the SPEKTRUM ARCHÍV idea, split section headers with numbered eyebrows.

## Components

### 1. Hero
- One **real finished-project photo** (a Roman job: pool, bathroom or floor) + a plain headline that says what they do and where. **One CTA: "Nezáväzná konzultácia"** plus click-to-call. No autoplay video, no carousel, no headline animating in.
- Logo top-left, compact; shrink the "logo monument" of the draft.
- Photo resolution: current photos are 1600–2048 px wide (some portraits only 920 px). Fine on mobile; a full-bleed desktop hero will look soft. Options: **split hero** (text on anthracite, photo in a panel), a max-width container, or ask Roman for original full-resolution files.
- Concepts explored: see [hero-brainstorm.md](../docs/research/hero-brainstorm.md).

### 2. Materials section ("Materiály a kvalita") with category chips
- Replace the 6 illustrated swatch cards with real material photos plus facts from the materials research.
- **Category chips** as a horizontal scrolling filter on mobile (e.g. Všetko · Kameň · Drevo · Obklady · Bazény · Omietky); the last chip is cut off to hint at swiping. Chips ≥ 44 px touch height.
- Manufacturer facts credited to the maker; no advice-site lifespans or prices (see [materials-research.md](../docs/research/materials-research.md)).

### 3. Two-column masonry grid (mobile)
- **2-column masonry**, cards of varied heights, each with a photo and a short spec line (e.g. "Travertín · A1 · 14,5 kg/m²", "Dub rybia kosť · 130 × 725 mm").
- Note from best practices: a uniform grid reads calmer and avoids layout jumps; masonry suits mixed portrait/landscape photos but looks busier. Use masonry on the materials grid as in the wireframe; consider a uniform grid for the realisation overview.

### 4. Long-press macro-swap card with magnifier nudge
- **Long-press** on a material card swaps the photo to a **macro close-up** of the surface (card shows a "MACRO" tag).
- A small **magnifier icon** in the card corner nudges the user to try it.
- Mockup: [materials-mobile-wireframe.png](../mockups/materials-mobile-wireframe.png) · [materials-mobile-wireframe.html](../mockups/materials-mobile-wireframe.html) (annotations: horizontal scroll chips, 2-col masonry, long-press macro swap, magnifier nudge, material passport sheet).
- Provide a non-gesture alternative (tap on the magnifier icon / keyboard) for accessibility.
- Macro photos: [macro-photos.md](../docs/research/macro-photos.md) (mind the licences).

### 5. Material passport modal ("Materiálový pas")
- Bottom sheet that peeks and can be swiped up; rows such as Pôvod, Požiarna trieda, Údržba, Hrúbka (wireframe example for Travertín).
- Fill only with sourced datasheet values; write "nezistené" or omit if unknown. Link to the full material mini-guide.
- Implement as a modal `<dialog>` (see mobile specs).

### 6. Mobile specs
- **Sticky mobile bar** at the bottom: call · WhatsApp · dopyt; doesn't cover content; hidden while the contact form is on screen.
- **44 px** minimum touch targets for buttons, chips and arrows (WCAG 2.2 AA minimum is 24 × 24 px).
- **Reduced motion:** respect `prefers-reduced-motion: reduce`; disable parallax, GSAP ScrollTrigger and OGL animations; show posters instead of video. Guards: [`snippets/motion-guard.js`](../references/textures/snippets/motion-guard.js), [`snippets/reduced-motion.css`](../references/textures/snippets/reduced-motion.css).
- **`<dialog>` lightbox:** open with `showModal()`; focus moves in and is trapped; Escape closes; visible close button; focus returns to the thumbnail; labelled.

### 7. Scroll-spy
- Highlight the current section in the navigation while scrolling (e.g. with IntersectionObserver). Keep it light; don't animate the headline or tagline.

### 8. Case-study pages
- One page per realisation: hero photo of the finished job → brief/problem → process photos → materials used (linked to material mini-guides) → before/after → client quote → "Chcem podobnú realizáciu" CTA.
- Filters by service: kúpeľne, podlahy, schody, bazény, interiéry.
- Before/after: same-position pairs, handle works with keyboard and touch (native `<input type="range">`), "pred"/"po" labelled in text. Snippet: [`snippets/before-after-reveal.js`](../references/textures/snippets/before-after-reveal.js).
- Process photos (even weaker shots of levelling, laying floors, fitting frames) can go inside case studies.
- AI images never appear as real jobs (see [photorealism-prompts.md](../docs/research/photorealism-prompts.md)).

### 9. Contact form (4 fields) + tel/WhatsApp
1. Meno a priezvisko (one field)
2. Telefón (`type="tel"`, `autocomplete="tel"`)
3. Typ práce: chips or radio (kúpeľňa / podlaha / schody / bazén / interiér / iné)
4. Stručný popis (optional, marked "nepovinné")

- One column, visible labels above fields, no placeholder-only labels, no reset button. GDPR text under the button. Button "Odoslať dopyt", then a thank-you with a response-time promise only once Roman confirms it.
- `tel:+421948781494` and WhatsApp `https://wa.me/421948781494` next to the form, in the header and in the sticky mobile bar.
- Hyžová's draft form has 6 fields (name, email, phone, location, service select, requests).
- Form backend: PHP mailer on Webglobe.

### 10. Trust block
- Google rating with a link to the Google Business Profile, process photos, **Roman in person**, warranty/material facts.
- **No self-review star schema** (no self-serving `AggregateRating` markup for the business itself).
- Supplier logos only with the supplier's consent; text credits before that ([partner-rules.md](../docs/research/partner-rules.md)).

### 11. Performance targets
- **LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1** (75th percentile of real visits, mobile and desktop).
- Hero image: Astro `<Picture>` with `priority`, `formats={['avif','webp']}`, `layout="full-width"`; art-directed mobile/desktop crops. Astro `<Image>`/`<Picture>` lazy-load by default, so the hero needs `priority`.
- Hero `<img>` in the initial HTML, never lazy, `fetchpriority="high"` only on LCP. Always set `width`/`height`. Photos in `src/`, not `public/`. Defer GSAP/OGL until after first paint.

```astro
<Picture
  src={hero}
  formats={['avif', 'webp']}
  layout="full-width"
  priority
  alt="Hotový bazén s drevenou terasou, realizácia SPEKTRUM BAU"
/>
```

### 12. Texture and background treatments
From [textures.md](../references/textures/textures.md), top 5 for SPEKTRUM BAU:
1. Real macro photos with a CSS hover zoom.
2. Static grain overlay on anthracite sections (SVG feTurbulence data-URI or 128 px PNG, soft-light, 4–8 %).
3. Canvas "scratch to reveal" / slider before–after of real jobs.
4. OGL raking-light material card (photo + height/normal map, pointer-driven low-angle light), lazy, static `<img>` underneath.
5. CSS/SVG structural patterns: tile-joint grids, board lines, gold hairlines, mask edge fades.

Rule: real photos for products and jobs; procedural textures only for atmosphere. The snippets are in [`references/textures/snippets/`](../references/textures/snippets/).

### 13. iOS long-press audio (for an interactive material card with sound)
Findings from the project discussion (no separate research file on the box):
- **Unlock audio on a prior tap** (`touchend`/`click`) with `audioCtx.resume()`; `touchstart` doesn't count.
- **Start the sound from a long-press timer of 300–400 ms.**
- **Loop with an `AudioBufferSourceNode`.**
- **The silent switch mutes Web Audio**; `navigator.audioSession.type = "playback"` (from about iOS 17) can let it play.
- Set `-webkit-touch-callout: none` and `preventDefault` on `contextmenu` so the long-press doesn't open the iOS callout menu.
- **No vibration API on iOS**, so don't rely on haptic feedback.
- Respect reduced motion / provide a mute control if sound plays on its own.

## Roman contact page
Separate short page at **spektrumbau.sk/roman** for the business card QR. See [roman-contact-page.md](../docs/research/roman-contact-page.md).

## Mockups in the project folder
- [materials-mobile-wireframe.png](../mockups/materials-mobile-wireframe.png) / [.html](../mockups/materials-mobile-wireframe.html)
- [roman-contact-mockup.png](../mockups/roman-contact-mockup.png), [roman-contact-screen.png](../mockups/roman-contact-screen.png), [roman.html](../mockups/roman.html), [roman.vcf](../mockups/roman.vcf), [qr-roman.png](../mockups/qr-roman.png)
