# Best practices: premium portfolio and preview website

*Archived 10 Dec 2026. Condensed from [files/best-practices.md](../../research-exports/best-practices.md), which has the full notes, the Astro hero snippet and all 25 sources.*

## Top 5 highest-impact actions

1. **Hero = one real finished-project photo + plain headline** saying what they do and where; one primary CTA "Nezáväzná konzultácia" + click-to-call. No autoplay video, carousel or animated headline. [1][2][3]
2. **Fast hero image:** Astro `<Picture>` with `priority`, `formats={['avif','webp']}`, `layout="full-width"`, art-directed crops. Targets **LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1** (75th percentile). [4][5][6]
3. **Case studies, not a photo dump:** own page per project with brief, process photos, materials used, before/after, client quote, CTA. [7][8]
4. **Short contact form: 4 fields, one column** (name, phone, type of work, short description), visible labels, `tel:` and WhatsApp links next to it, state response time. [9][10][7]
5. **Trust block tied to outside sources:** Google rating linked to the Google Business Profile, process photos, Roman in person, warranty/material facts. Supplier logos only with consent. [7][11]

## By topic

- **Hero:** logo top-left, concise tagline, no "welcome" lines. Real jobs, no stock or AI interiors. Users spend ~57 % of viewing time above the fold and 74 % in the first two screenfuls; avoid "false floors". Keep motion minimal. No hero video at launch (the existing `video_realizacia.mp4` is 848 × 478, ~10 MB, handheld). [1][2][3]
- **Image quality:** informative photos (people, material details, process) get studied; enlargement should be at least 2×. Art direction with `<picture>`; 3–5 sizes per image; WebP usually 25–35 % smaller than JPEG. Current photos: 1600–2048 px wide landscape, portraits down to 920 px, so fine on mobile, soft for a full-bleed desktop hero (needs ~2880 px). Consistency: one crop ratio, one white-balance treatment. [2][5][6][13]
- **Gallery / case studies:** Smashing 2009: 63.6 % of portfolios had a detailed page per project. Simple category filters by service. Uniform grid reads calmer; masonry suits mixed ratios. Lightbox only on request, as an accessible `<dialog>`. Before/after: same-position pairs, keyboard/touch handle, text labels. [2][8][14]
- **Typography:** large default size, high contrast on plain background, short sentences, conclusion first. Brand contrast: gold/anthracite 9.31:1 OK; anthracite/cream 13.61:1 OK; **gold/cream 1.46:1 fails** (lines/icons only). Mobile body 16–18 px, line-height ~1.5. [15][7][16]
- **Performance:** hero `<img>` in initial HTML, never lazy, `fetchpriority="high"` only on LCP; `width`/`height` always; photos in `src/`; defer GSAP/OGL. Video: `preload="none"`/`"metadata"`, poster, click-to-load YouTube facades. [17][18][5][19][12]
- **Mobile:** phone shows ~5 screenfuls for one desktop screen; average mobile session ~72 s vs 150 s desktop. `tel:`/WhatsApp links, correct keyboards and `autocomplete`. Touch targets ≥ 24 × 24 px (WCAG 2.2), aim for **44–48 px**. Sticky mobile contact bar. [20][21]
- **Accessibility (WCAG 2.2 AA):** contrast 4.5:1 / 3:1; pause control for auto-moving content > 5 s; `prefers-reduced-motion`; alt text per W3C decision tree; dialog pattern; form labels and errors not by colour alone. [16][21][22][23][24][14][9]
- **Trust:** NN/g's four credibility factors: design quality, upfront disclosure, comprehensive/correct/current content, connected to the rest of the web (people trust outside reviews more). Show all services (bathrooms, floors, stairs, interiors as well as pools). **No self-serving `AggregateRating` markup.** A process section would stand out (74.5 % of studied portfolios had none). [7][8][11]
- **Conversion:** fewer fields matter more than fewer steps; one name field (42 % typed full name into "First name" in Baymard checkout research, applied by analogy). Optional photo upload. Phone +421 948 781 494 in header and sticky bar. [9][10]

## Sources (as listed in the full file)

1. NN/g, *Homepage Design: 5 Fundamental Principles* (2024): https://www.nngroup.com/articles/homepage-design-principles/
2. NN/g, *Photos as Web Content* (2010, reviewed 2026): https://www.nngroup.com/articles/photos-as-web-content/
3. NN/g, *Scrolling and Attention* (2018): https://www.nngroup.com/articles/scrolling-and-attention/
4. web.dev, *Web Vitals*: https://web.dev/articles/vitals
5. Astro docs, *Images*: https://docs.astro.build/en/guides/images/
6. web.dev, *Serve responsive images*: https://web.dev/articles/serve-responsive-images
7. NN/g, *Trustworthiness in Web Design: 4 Credibility Factors* (2016): https://www.nngroup.com/articles/trustworthy-design/
8. Smashing Magazine, *Portfolio Design Study* (2009): https://www.smashingmagazine.com/2009/09/portfolio-design-study-design-patterns-and-current-practices/
9. NN/g, *Website Forms Usability: Top 10 Recommendations* (2016): https://www.nngroup.com/articles/web-form-design/
10. Baymard Institute, *Checkout Optimization: 5 Ways to Minimize Form Fields in Checkout* (2024): https://baymard.com/research-articles/checkout-flow-average-form-fields
11. Google Search Central, *Review snippet structured data*: https://developers.google.com/search/docs/appearance/structured-data/review-snippet
12. web.dev, *Video performance*: https://web.dev/learn/performance/video-performance
13. web.dev, *Use WebP images*: https://web.dev/articles/serve-images-webp
14. W3C WAI-ARIA APG, *Dialog (Modal) Pattern*: https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/
15. NN/g, *Legibility, Readability, and Comprehension* (2015): https://www.nngroup.com/articles/legibility-readability-comprehension/
16. W3C WAI, *Understanding SC 1.4.3 Contrast (Minimum)*: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
17. web.dev, *Optimize Largest Contentful Paint*: https://web.dev/articles/optimize-lcp
18. web.dev, *Browser-level image lazy loading*: https://web.dev/articles/browser-level-image-lazy-loading
19. Astro docs, *astro:assets reference*: https://docs.astro.build/en/reference/modules/astro-assets/
20. NN/g, *Mobile User Experience: Limitations and Strengths* (2015): https://www.nngroup.com/articles/mobile-ux/
21. W3C WAI, *Understanding SC 2.5.8 Target Size (Minimum)*: https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum
22. W3C WAI, *Understanding SC 2.2.2 Pause, Stop, Hide*: https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide
23. web.dev, *prefers-reduced-motion*: https://web.dev/articles/prefers-reduced-motion
24. W3C WAI, *An alt Decision Tree*: https://www.w3.org/WAI/tutorials/images/decision-tree/
25. NN/g, *Placeholders in Form Fields Are Harmful*: https://www.nngroup.com/articles/form-design-placeholders/

Caveats from the source: the Smashing study is from 2009 and covers design agencies; Baymard's numbers are from e-commerce checkout; no fetched source covers before/after sliders or masonry specifically (those points are marked synthesis there).
