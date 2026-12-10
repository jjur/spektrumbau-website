# Mobile-first requirements

*10 Dec 2026. Collected only from existing project documents; nothing here is a new requirement. Each item names its source. Audience context: Slovak homeowners, mostly on mobile ([best-practices.md](../research-exports/best-practices.md), header). Android is about 74.5 % of Slovak mobile traffic (StatCounter, Oct 2026; [vcard-vs-url-qr.md](../research-exports/vcard-vs-url-qr.md)).*

Abbreviations: **SPEC** = [specs/website-spec.md](./website-spec.md), **BP** = [research-exports/best-practices.md](../research-exports/best-practices.md), **TEX** = [references/textures/textures.md](../references/textures/textures.md), **HYZ** = [research-exports/hyzova-layout-breakdown.md](../research-exports/hyzova-layout-breakdown.md), **HERO** = [research-exports/hero-inspo/findings.md](../research-exports/hero-inspo/findings.md), **HB** = [docs/research/hero-brainstorm.md](../docs/research/hero-brainstorm.md).

## 1. Touch and navigation

| Requirement | Source |
|---|---|
| Minimum **44 px** touch targets for buttons, chips and arrows (WCAG 2.2 AA minimum is 24 × 24 CSS px; BP suggests aiming for 44–48 px). | SPEC §6 "Mobile specs"; BP §6 |
| Category chips: horizontal scrolling filter, last chip cut off to hint at swiping, chip touch height ≥ 44 px. | SPEC §2 |
| Sticky bottom bar with call · WhatsApp · dopyt; must not cover content; hidden while the contact form is on screen. | SPEC §6; BP §6 |
| `tel:+421948781494` and WhatsApp `https://wa.me/421948781494` in the header, next to the form and in the sticky bar. | SPEC §9; BP §9 |
| Show the phone number in the header and sticky bar even though few portfolios do. | BP §9 (synthesis) |
| Lightbox as native `<dialog>` with `showModal()`: focus trapped, Escape closes, visible close button, focus returns to the thumbnail, labelled. | SPEC §6; BP §3, §7 |

## 2. Touch gestures

| Requirement | Source |
|---|---|
| **Long-press** on a material card swaps the photo for a macro close-up (card shows a "MACRO" tag); a magnifier icon in the corner nudges users to try it. | SPEC §4 |
| Provide a non-gesture alternative (tap on the magnifier icon, keyboard) for accessibility. | SPEC §4 |
| Material passport as a bottom sheet that peeks and can be swiped up, implemented as a modal `<dialog>`. | SPEC §5, §6 |
| Before/after slider handle must work with keyboard and touch (native `<input type="range">`), with "pred"/"po" labelled in text, not colour alone. | SPEC §8; BP §3 |
| iOS long-press audio, if a card plays sound: unlock audio on a prior tap (`touchend`/`click`, `audioCtx.resume()`; `touchstart` doesn't count); start from a 300–400 ms long-press timer; loop with `AudioBufferSourceNode`; the silent switch mutes Web Audio (`navigator.audioSession.type = "playback"` from about iOS 17 can help); set `-webkit-touch-callout: none` and `preventDefault` on `contextmenu`; don't rely on vibration (not available on iOS); provide a mute control. | SPEC §13 |

## 3. Layout and content on small screens

| Requirement | Source |
|---|---|
| Materials grid: 2-column masonry on mobile with a photo and a short spec line per card; a uniform grid reads calmer, so consider it for the realisation overview. | SPEC §3; BP §3 |
| Put the gist first; mobile sessions are short (about 72 s vs 150 s on desktop) and content takes about 5 screenfuls compared with a large monitor, so prioritise content over UI chrome. | BP §6 (citing NN/g) |
| Be briefer on mobile; start with the conclusion (inverted pyramid). | BP §4 |
| Type scale for mobile: body 16–18 px, line-height about 1.5. | BP §4 (synthesis) |
| Hero: one real photo, plain headline, one CTA ("Nezáväzná konzultácia") plus click-to-call; no autoplay video, no carousel; compact logo top-left. | SPEC §1 |
| Gallery tile crops: one ratio per use, e.g. 3:2 landscape, 4:5 portrait on mobile. | BP §2; [photorealism-prompts](../research-exports/photoreal-prompts.md) post-processing checklist |
| Forms: 4 fields in one column, visible labels, `type="tel"` with `autocomplete="tel"`, `tel:`/WhatsApp links, short forms because typing on a phone is hard; keep user input after an error. | SPEC §9; BP §6, §7 |
| Mobile-specific problems seen in the Hyžová draft (observations to avoid, not requirements): oversized logo takes about a third of the screen and the H1 sits low; the second hero CTA falls below the fold; no hamburger and the nav isn't sticky; one-column stacks make the page very long and text-heavy. | HYZ §5, hero and mobile notes |
| In the draft's KOMFORT block the price and CTA come before the bullets on mobile, and the process section keeps 2 columns (2×3). | HYZ §5 |

## 4. Images and compression for cellular

The project docs contain **no cellular-specific byte budget or data cap**. The data-saving rules that exist are:

| Requirement | Source |
|---|---|
| Serve 3–5 sizes per image with `srcset` + `sizes`; sending desktop-sized images to phones can use 2–4× more data than needed. | BP §2, §5 |
| Formats: AVIF first, then WebP, then JPEG fallback (Astro `<Picture formats={['avif','webp']}>`). WebP is usually 25–35 % smaller than JPEG. | BP §2, §5; TEX (image formats) |
| Art-directed crops: portrait crop on phones, landscape on desktop (`<picture>` with `<source media>` or `getImage()`). | BP §2, §5; SPEC §11 |
| A phone at 390 CSS px with a 3× screen needs about 1170 px wide; current photos (1600–2048 px wide, some portraits 920 px) are fine on mobile. | BP §2 (project notes) |
| Photos in `src/`, not `public/` (files in `public/` are never optimised). Always set `width`/`height`. Below-the-fold images use native `loading="lazy"`. | BP §5; SPEC §11 |
| Video: remove audio from silent loops (`-an`); `preload="none"`/`"metadata"` for visitor-started video; small optimised poster as the LCP image; no autoplay download of large video; click-to-load facade for YouTube embeds. | BP §1, §5; HB concept 1 |
| Normal/height maps for WebGL textures as PNG/WebP; GPU-compressed (KTX2/Basis) only for colour, if at all. Static grain is enough; use a 128 px PNG tile (about 17 KB) or SVG data-URI. | TEX |

## 5. Performance targets

| Requirement | Source |
|---|---|
| LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1, measured at the 75th percentile of real visits (mobile and desktop split). | SPEC §11; BP §5 |
| Hero `<img>` in the initial HTML, never lazy, never behind `data-src`; `fetchpriority="high"` on the LCP image only; Astro `<Picture priority>`. | SPEC §11; BP §5 |
| Defer GSAP and OGL until after first paint, or load them only on pages that use them; keep critical CSS small. | SPEC §11; BP §5 |

## 6. Motion, GPU and fallbacks on mobile

| Requirement | Source |
|---|---|
| Respect `prefers-reduced-motion: reduce`: disable parallax, GSAP ScrollTrigger and OGL animation; show the poster instead of video. Guards: [motion-guard.js](../references/textures/snippets/motion-guard.js), [reduced-motion.css](../references/textures/snippets/reduced-motion.css). | SPEC §6; BP §7; TEX |
| Autoplaying motion longer than 5 s next to other content needs a pause/stop/hide control. | BP §7; HB concept 1 |
| WebGL only if `allowWebGL()` passes: WebGL available, no reduced motion, not `deviceMemory ≤ 2` or `hardwareConcurrency ≤ 2`; create the GL context lazily when the card nears the viewport; the static `<img>` is always in the DOM. | TEX (mobile GPU fallbacks) |
| Animated grain: at most one section, off for reduced motion and on mobile. | TEX |
| OGL macro cross-fade and the preloader/video heroes need a static or poster fallback on mobile. | HERO; HB (concept 3) |
| Don't animate the headline or tagline in scroll-spy. | SPEC §7 |

## 7. Contact-card (QR) flow on mobile

| Requirement | Source |
|---|---|
| Print a URL QR to spektrumbau.sk/roman with a prominent "Uložiť kontakt" button; the page needs a mobile connection. | [roman-contact-page.md](../docs/research/roman-contact-page.md); [vcard-vs-url-qr.md](../research-exports/vcard-vs-url-qr.md) |
| Serve the `.vcf` from the server with `Content-Type: text/vcard; charset=utf-8`, not a JavaScript blob (in-app browsers can fail on blobs). Optional Android hint: "Ak sa kontakt nestiahne, otvorte súbor z upozornení." | same |
| Test a printed proof with iPhone Camera, a Samsung camera and Google Lens, on Wi-Fi and mobile data; check the .vcf flow in iOS Safari and Android Chrome, including diacritics. | same |

## Other specs in the repo

- [website-spec.md](./website-spec.md): component-by-component plan.
- [docs/research/roman-contact-page.md](../docs/research/roman-contact-page.md): Roman contact page concept.
- [mockups/](../mockups/): materials mobile wireframe, Roman contact mockups, `roman.html`, `roman.vcf`, `qr-roman.png`.
