# Hero & homepage animation inspiration for SPEKTRUM BAU (interiors only)

Captured 2026-12-10 (Europe/Berlin) with Playwright-core + system Chrome 156 on the box, viewport 1440x900, headless with SwiftShader (software WebGL). Every site below was actually loaded (HTTP 200). Files live in this folder: `NN_company.png` (hero), `NN_company_strip.png` (3-4 frame strip), `NN_company.mp4` (<10 s clip, 1280 px wide, no audio).

Scope: interior-only firms (renovation, fit-out, kitchen/bath, design-build). Candidates were found via Awwwards listings and web search (Awwwards, CSS Design Awards, Land-book, SiteInspire results); each one is a real company site, not a template. Library notes come from the live page (globals / script URLs / generator meta) and are marked "detected".

Note: the user's computer was offline, so all browsing went over the box's own network. A cookie banner was dismissed where it covered the hero.

---

## 1. Before/after sliders

### 01 Custom Interior Wrapping (UK) - https://custominteriorwrapping.co.uk
- Files: 01_custom_interior_wrapping.png / _strip.png / .mp4
- Does: the right half of the hero is a square photo with a draggable divider. A yellow "Drag to compare" pill sits on the handle. Dragging reveals the vinyl-wrapped kitchen over the old one. More sliders sit in services, reviews and FAQ. I dragged it in Playwright and the divider moved (strip frames 2-3).
- Why it works: the proof (the transformation) is the hero. It is interactive, but needs no instructions.
- Build effort with Astro + GSAP + OGL: **Easy.** A clip-path/width slider with pointer events, ~50 lines, no GSAP needed. The site itself uses Bricks (WordPress) with a before/after element (detected). For SPEKTRUM: anthracite divider, gold handle, per-trade pairs (bathroom, floor, stairs, pool).
- Caveat: it is a kitchen/bath vinyl wrapping firm, so the trade is narrower than SPEKTRUM's, but the pattern is the point.

---

## 2. Parallax and scroll-driven reveals

### 02 LOFT THIRTY ONE (USA, Idaho) - https://www.loftthirtyone.com
- Files: 02_loft_thirty_one.png / _strip.png / .mp4
- Does: on load, a ~30 s autoplay "flight" video descends from space to cloud level while a big serif altitude counter ticks down (863,000 ft to 9,630 ft). A "site loaded %" readout turns the preloader into the story. Scrolling is locked (scrollY stayed 0) until it ends. Then the page lands on a mountain valley ("From concept...") and scrolls through construction (framing, concrete pour), a finished interior and an aerial plan view, with "We build sensational spaces". The page wraps back to the top (infinite scroll). Built on Framer with Lenis (detected).
- Why it works: a dirt-to-decor narrative in the first seconds, and it hides loading time. Memorable.
- Effort: **Hard to match, Medium to borrow.** The idea for SPEKTRUM is a short (3-5 s) preloader with a counter or "layers" metaphor, not a 30 s intro. Needs compressed H.264/AV1 clips (this site loads several MP4s), a scroll lock and GSAP. Mobile needs a poster fallback.
- Caveats: a long intro would hurt SPEKTRUM's conversion. It is a custom homes design-build firm (new build plus interiors), so it is borderline for scope. I did not verify whether the post-intro sections scrub video or just trigger on scroll.

### 03 UNION (Québec, Canada) - https://unionconstruction.ca/
- Files: 03_union_construction.png / _strip.png / .mp4
- Does: black screen, the giant "UNION(c)" wordmark fades in edge to edge. Tiny contact/address columns sit around it. On scroll the wordmark parallaxes up and the hex-tile bathroom photo slides in with rounded corners, next to the intro text. Locomotive Scroll (detected). Awwwards Site of the Day. It is a tile, flooring and kitchen/bath renovation contractor.
- Why it works: typography as the hero, one product photo (tile) as the only image. It feels like a premium material brand despite being a local contractor. Gold on anthracite would sit well.
- Effort: **Easy-Medium.** GSAP ScrollTrigger + Lenis, one big SVG/text wordmark scaled to the viewport, image slide-in. Almost no asset weight.

### 04 BMA Design + Build (Paris, France) - https://www.bmadb.fr/
- Files: 04_bma_design_build.png / _strip.png / .mp4
- Does: logo preloader, then a full-bleed office interior photo with thin orange crosshair lines. A serif headline "Faconneurs d'atmosphere" has an italic second line. Scrolling pins "Design x Build" with large italic/roman type that slides together, then project cards and a services list with a hover highlight. Webflow + GSAP 3.11 + ScrollTrigger + Lenis (detected). Awwwards Honorable Mention (2025).
- Why it works: serif and italic contrast, hairline grid and a single accent colour give a premium editorial feel.
- Effort: **Medium.** Pinned type with ScrollTrigger. Astro + GSAP is the same stack in spirit. Gold hairlines would replace the orange.
- Caveat: workplace fit-out, not residential.

### 05 ELITE BATH+KITCHEN (Bratislava, Slovakia) - https://www.elitebathkitchen.sk/
- Files: 05_elite_bath_kitchen.png / _strip.png / .mp4
- Does: a dark, rounded full-bleed luxury shower/terrace photo with a centred "E+KLUZIVNE ZNACKY" headline and a pill CTA ("Dohodnite si schodzku"). In my captures the hero was static. On scroll the photo slides under a large white paragraph, then a thin "+" crosshair and dark product photography (cooker, tap) reveal. Then a 3x2 grid of USPs fades in as it enters (High-end, Exkluzivita, Nadcasovost). Vue frontend, no animation library detected. Awwwards Nominee.
- Why it works: it is a direct local peer: dark, high-end bathroom, Slovak copy. It proves a restrained hero (one photo, one line) can feel premium with just scroll fades.
- Effort: **Easy.** CSS + IntersectionObserver or light GSAP.
- Caveat: it is a luxury bath/kitchen showroom with design services rather than a renovation contractor.

---

## 3. Room-building / process / time-lapse

I found **no live company site where furniture or elements literally assemble into a room as you scroll.** Examples of that effect exist only as templates/tutorials (Clicky blog, Animorio, Brand Motion), which are out of scope. The closest real equivalents are staged "renovation steps" scroll sequences:

### 06 Avorino (Orange County, California, USA) - https://avorino.com/renovations
- Files: 06_avorino.png / _strip.png / .mp4
- Does: dark hero "Renovations that read as new construction." with a video-like background. Further down: a "Watch it come together" film that crossfades Before and Finished labels (org-buildout.mp4), then a pinned, scroll-driven section "From honey oak to a new kitchen." that steps through photos of the same kitchen: Before, The plumbing reroute, The floor, Gutted, Backsplash, "The same kitchen, finished", with a small isometric stage icon and a thumbnail rail. Then "How a renovation actually runs" with an isometric floor plan stepping through Walkthrough/scope, Design/selections and so on. Next.js with Lenis (detected).
- Why it works: it makes the process, usually invisible, the product. It reassures buyers about "durable, not cheap and quick".
- Effort: **Medium-Hard.** The code is simple (a ScrollTrigger-pinned timeline swapping images and captions). The hard part is content: you need sequential photos of one job, plus an isometric SVG. Roman's jobs could supply this.

### 02 LOFT THIRTY ONE (see above) also covers the "dirt to decor" time-lapse feel (flight, construction, finished home).

Not found: a hero-level time-lapse from a pure interior renovator. Time-lapse kitchen videos exist on contractor blogs and video pages (Kowalske, Silent Rivers, Mayflower) but I did not load or verify them, so they are not listed.

---

## 4. Interactive material showcases

### 07 Essenze Design (Italy) - https://essenzedesign.it/en/
- Files: 07_essenze_design.png / _strip.png / .mp4
- Does: a near-black full-screen hero with a vertical chapter dial on the left (Materials / Realizations / Company, with a large ghost letter). Each chapter cross-fades a looping macro video (wood inlay, workshop, drawing) behind big serif text ("Different materials for tactile emotions", "We shape harmony", "Synergy between technique and aesthetics"). A small texture thumbnail sits in the panel. Locomotive Scroll (detected). It is an inlaid wood floor/parquet maker and fitter.
- Why it works: macro texture video as the hero is the closest match to the "feel the material" brief. The chapter dial gives structure.
- Effort: **Medium.** Fullscreen video stack with a crossfade (GSAP or CSS), a small dial, lazy loading. Video weight is the main cost (4 videos).
- Caveat: this is a manufacturer/craft studio rather than a renovation contractor. Floors and parquet are on SPEKTRUM's list, though.

### 08 ankestern interior (Vienna, Austria) - https://ankestern.com
- Files: 08_ankestern_interior.png / _strip.png / .mp4
- Does: a WebGL canvas (Three.js detected, 1400x788) cross-transitions between full-bleed interior renders/photos (terrace, living room, loft shop, laundromat), while a wide, stretched "we make you shine" headline sits on top and warps. Further down, a project grid with parallax. CSS Design Awards nominee (Nov 2026).
- Why it works: the interior photos are the shader's input, so every slide is a "material" moment. The headline stays legible.
- Effort: **Medium-Hard with OGL.** A fragment shader that blends two textures with a displacement map, ~150 lines, plus a static fallback for mobile/reduced-motion. OGL fits this exactly (lighter than Three.js).
- Caveat: interior architecture studio (hotels, restaurants, offices, flats), not a contractor.

---

## 5. Unusual / creative hero treatments

### 09 Liron Moran Interiors (Singapore) - https://www.lironmoran-interiors.com
- Files: 09_liron_moran_interiors.png / _strip.png / .mp4
- Does: a loader counts to 100%. Then a huge serif "ICONIC INTERIORS" fills the screen, with a portrait photo window in the middle that cycles through projects while the whole background colour changes with each photo (sage green, charcoal, taupe). The cursor and scroll nudge it. "Scroll" and "1-3" counters sit at the sides. It uses WebGL/Next.js (a canvas is present). A "your browser" warning appeared once in the software-GL headless browser, though the site rendered fine. Awwwards Site of the Day.
- Why it works: type and image fuse. The background tint taken from the photo makes each project feel like a "palette".
- Effort: **Medium.** Mostly CSS/GSAP (a masked photo over text, a colour tween per slide). A WebGL distortion is optional.
- Caveat: commercial interiors / fit-out.

### 10 dwp interics (Bangalore, India) - https://dwpinterics.com/
- Files: 10_dwp_interics.png / _strip.png / .mp4
- Does: a white page; the headline "Designing Workspaces that expand Possibilities" types in word by word (GSAP SplitText), while a cluster of tilted photo cards floats in at an angle, bleeding off the edge, with a slow drift. GSAP 3.13 + ScrollTrigger + SplitText + CustomEase (detected). A vertical "Honors" tab is on the left.
- Why it works: the angled photo stack adds energy to a plain white page.
- Effort: **Easy-Medium.** SplitText is now free in GSAP 3.13.
- Caveat: corporate workspace design-build; the white hero would need cream + gold carefully (gold on cream is only about 1.5:1, so use gold as lines/icons or on dark).

### 11 RS.D Agencements & Renovation (Lyon, France) - https://www.rsd-agencements.com/
- Files: 11_rsd_agencements.png / _strip.png / .mp4
- Does: a clean logo loader fades out, revealing a full-bleed interior photo with a light dark overlay, a serif headline "Architecte d'interieur et renovation a Lyon depuis 1987" with two CTAs (gold-beige "Decouvrez nos realisations", ghost "Demander un devis"). On scroll: an icon strip (+35 years, sur mesure, 3D design, 200 m2 showroom), "Notre / Manifeste" with a big serif word, then project cards with an overlay title. **Built with Astro v5.18 (generator meta) and Lenis** (detected). Awwwards Honorable Mention.
- Why it works: the closest positioning match: premium renovation, years of experience as the core claim, sober, warm. And it is the same stack as the one planned for SPEKTRUM.
- Effort: **Easy.** Astro static, a loader, Lenis smooth scroll, fades. A realistic baseline for the Astro site.

### 12 nine for (Osaka, Japan) - https://ninefor.co.jp/
- Files: 12_ninefor.png / _strip.png / .mp4
- Does: a beige preloader with the rotating "94 nine for" seal, then a geometric diagonal-strip wipe reveals a full-screen renovation video. A thin white frame holds vertical Japanese text, with an orange CTA tab in the corner. Then a calm "Works" section with project cards and a swiper. jQuery/Swiper (detected). It won 4 CSS Design Awards in 2023 (Special Kudos, Best UI, Best UX, Best Innovation) according to its own announcement.
- Why it works: the ritual of seal, wipe and quiet video says "crafted". A framed hero keeps the text readable.
- Effort: **Medium.** A clip-path/polygon wipe in GSAP (or OGL shader), plus a loader. The video is a lightweight loop.

---

## Also loaded but not shortlisted
Dfine Design and Build (MD, USA), Jeff Seals Remodeling (general contractor, excluded), NYC Renovation, Somerville fit-out (UK), Rigby & Rigby (UK), InteriorLAB (UK), Daw Green (UK), Italian Fit Out (IT/UAE), Stone & Style (TH; looks like a stone/material brand, so I did not shortlist it and did not verify its business type), Mazzani (PL), Ensoul (UK), CRAIE CRAIE (FR; WebGL, but the intro gate stayed up in headless Chrome, so I could not verify the hero interaction).

## Could not verify / failed to load
- BALANS KITCHEN (PL): HTTP 403 for headless Chrome.
- brüderl (DE): HTTP error. Bam Rénovation (FR): the URL triggers a file download. Zest Bathrooms (UK): TLS certificate error. Platinum Kitchens, Ebony & Co: HTTP errors. Artis Flooring (AU), Teknik Remodeling: connection closed.
- Awwwards scores and awards are as listed on Awwwards or the site, not independently checked, except where noted.
- My recordings are 24 fps, software-rendered, so WebGL smoothness is not representative.

---

## Recommended 3 ideas for SPEKTRUM BAU

1. **"Proof-first" hero: Roman's real before/after (Custom Interior Wrapping + RS.D).**
   Calm Astro hero in the RS.D style (logo loader, one strong photo, "since..." claim), with a draggable before/after slider (anthracite divider, gold handle) switching between bathroom, floor, stairs and pool. It is the quickest to build (Easy), and it makes the "durable, not quick and cheap" claim visible. Needs 4-6 good paired photos from Roman.

2. **Scroll "renovation in stages" for durability (Avorino).**
   A pinned section where one real bathroom or floor job steps through: demolition, waterproofing, screed drying, tile, grout, finished. Each stage carries one hard fact from the materials research (2 % shower slope, screed drying time and so on). Medium-Hard because it needs sequential photos, but this is exactly the transparent-process content the quality research recommended.

3. **OGL material-macro transition hero (ankestern + Essenze + Liron Moran).**
   A WebGL crossfade or displacement between macro shots of travertine, oak parquet and Venetian plaster, with a gold hairline caption naming the material, and a cursor-reactive ripple. This is the "feel the material" hero without haptics. Medium-Hard (about 150 lines of shader). Needs a static fallback for mobile and `prefers-reduced-motion`, and optimised images (do not copy Loft 31's 30 s intro or Essenze's heavy video stack).
