# Hero brainstorm

*Archived 10 Dec 2026.*

## Agreed baseline for the hero

From [best-practices.md](../../research-exports/best-practices.md) and the project discussion:
- One **real finished-project photo** plus a plain headline that says what they do and where; **one CTA "Nezáväzná konzultácia"** plus click-to-call.
- No autoplay video, no carousel, no headline that animates in. Keep GSAP/OGL for subtle optional reveals below the fold.
- Resolution limit: current photos are 1600–2048 px wide (some portraits 920 px), so use a split hero / max-width container or get the originals.
- Hyžová's draft hero is text and logo only, with no photo ([hyzova-layout-breakdown.md](../../research-exports/hyzova-layout-breakdown.md)).

## Concepts

| # | Concept | Idea | Notes / constraints |
|---|---|---|---|
| 1 | **Time-lapse** | A short time-lapse of a renovation progressing from shell to finished room. | Keep the poster image as the LCP; no autoplay download of large video; pause control if it loops > 5 s; reduced-motion shows the poster. Real footage from Roman only. |
| 2 | **Parallax before/after** | Scroll- or pointer-driven parallax that reveals the "after" from the "before". | Reduced-motion must disable parallax. Before/after needs same-position pairs; label "pred"/"po" in text. Snippet: [`before-after-reveal.js`](../../references/textures/snippets/before-after-reveal.js). |
| 3 | **Split-screen counter** | Split screen (e.g. before | after, or text | photo) with an animated counter for facts such as years on the market. | Only use numbers that are sourced (Hyžová's draft says "VIAC AKO 10 ROKOV NA TRHU"). Split layout also solves the photo-resolution limit. |
| 4 | **Material passport** | Hero that introduces the "Materiálový pas" idea: a material close-up with a passport card of sourced facts. | Facts from [materials-research.md](materials-research.md); macro photos from [macro-photos.md](macro-photos.md). Ties into the materials section. |
| 5 | **Blueprint motif** | Thin blueprint-line / floor-plan line drawings as background, echoing the SPEKTRUM ARCHÍV document mockup in Hyžová's draft. | Already used on the Roman contact page mockup ([roman-contact-page.md](roman-contact-page.md)). Gold only as lines on anthracite. |

## Inspiration screenshots

Folder: [`files/hero-inspo/`](../../research-exports/hero-inspo/), 12 selected hero screenshots:

1. `01_custom_interior_wrapping.png`
2. `02_loft_thirty_one.png`
3. `03_union_construction.png`
4. `04_bma_design_build.png`
5. `05_elite_bath_kitchen.png`
6. `06_avorino.png`
7. `07_essenze_design.png`
8. `08_ankestern_interior.png`
9. `09_liron_moran_interiors.png`
10. `10_dwp_interics.png`
11. `11_rsd_agencements.png`
12. `12_ninefor.png`

Sub-folders `_cand/`, `_work/`, `_work2/`, `_work3/` hold candidates, scroll frames and animation recordings; `_tools/` holds the screenshot scripts.

## Hero research findings (10 Dec 2026)

Full write-up: [`files/hero-inspo/findings.md`](../../research-exports/hero-inspo/findings.md). Grouped by technique:
- **Before/after slider:** 01 Custom Interior Wrapping (UK), a draggable divider as the hero. Easy (about 50 lines, no GSAP).
- **Parallax and scroll reveals:** 02 Loft Thirty One (US, a 30 s intro, too long), 03 Union (Québec), 04 BMA (Paris, GSAP and Lenis), 05 Elite Bath+Kitchen (Bratislava, the local benchmark).
- **Process and stages:** 06 Avorino (California), a pinned scroll through one real kitchen job in stages. No live company site builds up a room on scroll (templates only).
- **Material showcases:** 07 Essenze Design (Italy, macro wood video), 08 ankestern (Vienna, a Three.js photo cross-fade that maps to OGL).
- **Unusual:** 09 Liron Moran (Singapore), 10 dwp interics (India), 11 RS.D Agencements (Lyon, a calm serif hero built on Astro, the closest fit to our positioning and stack), 12 nine for (Osaka).

**Recommended for SPEKTRUM BAU:**
1. An RS.D-style calm Astro hero with a before/after slider, using Roman's real photo pairs and an anthracite and gold handle.
2. An Avorino-style "renovation in stages" scroll section (demolition, waterproofing, screed, tile, finished) with one research fact per stage.
3. An OGL macro-material cross-fade (travertine, oak, Venetian plaster) with a static fallback on mobile and for reduced motion.

Texture techniques that could support a hero background: [textures.md](../../references/textures/textures.md).
