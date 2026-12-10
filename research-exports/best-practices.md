# SPEKTRUM BAU: best practices for a high-quality portfolio and preview website

Compiled 10 Dec 2026. Every source below was opened and read for this synthesis. Anything marked **(synthesis)** is my own application to SPEKTRUM BAU, not a claim from a source. Anything marked **(project notes)** comes from `context.md` or the files in the project folder.

Context: SPEKTRUM BAU s. r. o., a Bratislava renovation firm (bathrooms, floors, stairs, pools, interiors). Positioned on high-quality, durable work. Stack: Astro static, GSAP, OGL, PHP mailer. Audience: Slovak homeowners, mostly on mobile. Brand: anthracite #242528, gold #F4C34D, cream. Earlier research concluded: case studies over plain galleries, a transparent process section, material mini-guides, and Roman shown in person.

---

## 0. Top 5 highest-impact actions for the build

1. **Hero = one real finished project photo plus a plain headline that says what they do and where.** Add one primary CTA ("Nezáväzná konzultácia") and click-to-call. No autoplay video, no carousel, no headline that animates in. Sources: [1], [2], [3].
2. **Make the hero image fast.** Use Astro `<Picture>` with `priority`, `formats={['avif','webp']}`, `layout="full-width"`, and art-directed mobile and desktop crops. Targets: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1, measured at the 75th percentile of real mobile visits. Sources: [4], [5], [6].
3. **Build case studies, not a photo dump.** Each project gets its own page: brief, process or in-progress photos, materials used, before/after, a client quote, and a CTA at the end. Sources: [7], [8].
4. **Short contact form: 4 fields in one column.** Name, phone, type of work (radio or chips), short description. Visible labels, no placeholder-only labels, no reset button. Put `tel:` and WhatsApp links next to it, and state when Roman will reply. Sources: [9], [10], [7].
5. **Trust block tied to outside sources.** Show the Google rating with a link to the Google Business Profile, process photos, Roman in person, and warranty or material facts. Supplier logos only with the supplier's consent. Sources: [7], [11].

---

## 1. Hero section

- **Say who you are and what you do at a glance.** Put the logo top-left and add a concise tagline that states the offer and what sets the company apart. Don't use generic "welcome" lines. [1]
  - **(synthesis)** Example headline, Slovak: "Kvalitné a trvácne rekonštrukcie v Bratislave: kúpeľne, podlahy, schody, bazény a interiéry". Keep the subline short and put the durability message there.
- **The image has to carry information.** Users look at photos that show relevant content and real people, and skip decorative or stock imagery. [2] NN/g's homepage guidance warns that a generic stock hero can make visitors misread the business. [1]
  - **(synthesis)** Use a finished Roman job (pool, bathroom or floor). Do not use stock photos or AI-generated interiors in the hero.
- **Put the key content above the fold, and make it clear there's more below.** Users spent about 57% of their viewing time above the fold and 74% in the first two screenfuls. Avoid "false floors", where a full-bleed image makes the page look finished. [3][1]
- **Keep motion minimal.** Don't use animation just to draw attention, because moving elements get taken for ads. Parallax, auto-advancing carousels and scroll-jacking can cause disorientation or vestibular problems. Avoid autoplay video. Don't animate the headline or tagline, since scroll-triggered text animations delay users. [1]
  - **(synthesis)** Keep GSAP and OGL for subtle, optional reveals below the fold. The hero headline and image should render at once, with no intro animation.
- **Video hero, if used later:** make a small, optimised poster the LCP image, and preload it with `fetchpriority="high"`. `autoplay` videos start downloading as soon as they're found, even below the fold. Autoplay video can be unpleasant for visitors. [12] NN/g cites a homepage video that showed nothing for its first 6.4 s, and says the chance of bouncing rises 32% when load time goes from 1 s to 3 s. [1]
  - **(project notes)** `video_realizacia.mp4` is 848×478, 47 s, about 10 MB, a handheld phone shot with radio music in the background. The notes already mark it as unsuitable as a hero video. Recommendation: no hero video at launch.
- **CTAs must say what you get.** Generic labels like "Click here", "Explore" or "Learn more" are weak. Give the most important action the most visual weight, and don't let elements compete. [1]
  - **(synthesis)** Primary: "Nezáväzná konzultácia" or "Chcem cenovú ponuku". Secondary: "Pozrieť realizácie". Put click-to-call and WhatsApp in the header or a sticky mobile bar.
- **Portfolio sites usually open with an intro block.** In Smashing's 2009 study of 55 agency portfolios, 79% had an introductory block at the top that blended imagery with big type. [8] (Old study, useful only for patterns.)

## 2. Image quality standards

- **Prefer images that carry information.** Real people, product and material details, and process photos get studied. Decorative filler gets ignored. Users often want to enlarge photos, and the enlargement should be at least twice as big, preferably more. Invest in good photography. [2]
- **Show the process, not only the result.** In NN/g's credibility study, people evaluating home services wanted photos of the work in progress and of the people doing it. Finished-result-only photos read as filler. [7]
- **Art direction:** use `<picture>` with `<source media>` to serve different crops or aspect ratios per breakpoint, e.g. a portrait crop on phones and a landscape crop on desktop. [6]
- **Responsive sizes:** serve 3–5 sizes of each image. Sending desktop-sized images to phones can use 2–4× more data than needed. [6]
- **Formats:** WebP is usually 25–35% smaller than JPEG. [13] Astro's `<Picture>` emits AVIF, then WebP, then a fallback. [5]
- **(project notes) Resolution ceiling in the current photo set** (checked with PIL):
  - Landscape: 1600×1200 up to 2048×1536.
  - Portrait: 1200×1600; some are only 920×2040.
  - Only 5 are in `A_ready` and 6 in `B_light_edit`.
  - A phone at 390 CSS px with a 3× screen needs about 1170 px wide. A full-width desktop hero at 1440 CSS px with a 2× screen needs about 2880 px. **The current photos are fine on mobile, but a full-bleed desktop hero will look soft.**
  - **(synthesis)** Options: a split hero (text on anthracite, photo in a panel), a max-width container, or ask Roman for original, full-resolution files from the Google Photos albums "Práca" and "Praca parkety".
- **(synthesis) Consistency:** use one crop ratio for gallery tiles (e.g. 3:2 landscape, 4:5 portrait on mobile), one white-balance and lighting treatment across the set, and no mixed filters. This matches the photo-test pipeline that is running (Real-ESRGAN upscale, colour normalisation, 3:2 crop). Upscaling can't add real detail, so compare at 100% before using it for hero images.

## 3. Gallery, masonry and case-study layouts

- **Case studies over galleries.** 63.6% of the portfolios in Smashing's study had a detailed page per project (case study, testimonial, screenshots). 12.7% showed only images, with no description. That study also says to be selective and to let visitors filter by style or type. [8]
  - **(synthesis)** Structure each realisation page as: hero photo of the finished job → the brief or problem → process photos → materials used, linked to the material mini-guides → before/after → client quote → "Chcem podobnú realizáciu" CTA.
  - **(project notes)** The in-progress shots currently filed under `C_not_usable` (levelling, laying floors, fitting door frames) can work as *process* photos inside case studies, even though they're too weak for the hero.
- **Filters:** offer simple category filters that match the services (kúpeľne, podlahy, schody, bazény, interiéry). **(synthesis)**, consistent with [8].
- **Masonry vs uniform grid (synthesis):** a uniform grid with one aspect ratio reads as calmer and more premium and avoids layout jumps. Masonry suits mixed portrait and landscape photos but looks busier. Use a uniform grid for the overview and mixed ratios inside case studies.
- **Lightbox:** use it only when the visitor asks to enlarge, and make the enlarged image clearly bigger. [2] Build it as an accessible modal dialog, ideally the native `<dialog>` with `showModal()`:
  - focus moves into the dialog when it opens and is trapped there;
  - Escape closes it;
  - there's a visible close button;
  - focus returns to the thumbnail that opened it;
  - it has a label. [14]
- **Before/after:** use pairs shot from the same position. Make the handle work with keyboard and touch, e.g. a native `<input type="range">`, and label the "pred" and "po" sides in text, not colour alone. **(synthesis)**; none of the fetched sources covers before/after sliders specifically.

## 4. Typography and spacing

- **Legibility:** use a reasonably large default font size and let users resize text. Keep high contrast on a plain background rather than a busy one, and use a clean typeface. Odd script or gothic fonts are harder to read. [15]
- **Readability:** plain, short words and short sentences, mostly active voice. Aim for about an 8th-grade reading level for a broad consumer audience. [15]
- **Comprehension:** start with the conclusion (inverted pyramid), and be even briefer on mobile, where the small screen makes context harder. [15]
  - **(synthesis)** Slovak copy: short sentences, homeowner words ("kúpeľňa na kľúč", "podlaha, ktorá vydrží"), and concrete facts from the materials research.
- **White space and colour set the perceived value.** Colours can make a business look corporate, budget or luxury, and adequate white space makes content look well organised. Typos and broken links quickly damage credibility. [7]
- **Brand contrast, calculated with the WCAG formula (synthesis):**

  | Pair | Ratio | Verdict |
  |---|---|---|
  | gold #F4C34D on anthracite #242528 | 9.31:1 | Passes AA, good for gold text and buttons |
  | anthracite on cream | 13.61:1 | Passes AA |
  | gold on cream | 1.46:1 | Fails; gold only for lines, icons or decoration on cream |
  | gold on white | 1.65:1 | Fails |

  WCAG AA needs 4.5:1 for normal text and 3:1 for large text (≥ 24 px, or ≥ 18.5 px bold). Ratios are not rounded, so 4.499 fails. [16]
- **(synthesis) Type scale for mobile:** body 16–18 px, line-height about 1.5, text column about 60–75 characters on desktop. Headings can use a refined serif or a clean sans; avoid script fonts.

## 5. Performance (Astro, images, video, Core Web Vitals)

**Targets** (measured at the 75th percentile, split by mobile and desktop) [4]:
- LCP ≤ 2.5 s
- INP ≤ 200 ms
- CLS ≤ 0.1

**LCP for the hero image** [17]:
- Put the hero `<img>` with `src`/`srcset` in the initial HTML, never injected by JS and never behind `data-src`.
- Never put `loading="lazy"` on the LCP image.
- Add `fetchpriority="high"` to the LCP image only.
- Astro outputs static HTML, which helps, because the resource is discoverable in the HTML.
- Don't let render-blocking CSS or JS delay painting. Keep critical CSS small. Defer GSAP and OGL until after first paint, or load them only on pages that use them. **(synthesis)**

**Lazy loading** [18]:
- Use native `loading="lazy"` for below-the-fold images.
- Always set `width` and `height`. Without them, a gallery can load everything at once, and layout shifts get worse.

**Responsive images** [6]:
- Use `srcset` with width descriptors plus `sizes`. Serve 3–5 widths.
- Use `<picture>` for art direction.

**Astro** [5][19]:
- Keep photos in `src/`, not `public/`. Files in `public/` are never optimised.
- `<Picture formats={['avif','webp']}>` outputs AVIF → WebP → fallback.
- `layout="full-width"` or `"constrained"` (Astro 5.10+) generates `srcset` and `sizes` automatically. The docs' example srcset: 640, 750, 800, 828, 1080, 1280, 1600w.
- **`<Image>`/`<Picture>` default to `loading="lazy"`.** Add the `priority` prop to the hero, which sets `loading="eager"`, `decoding="sync"` and `fetchpriority="high"` (Astro 5.10+).
- `alt` is mandatory on both components.
- Astro has no native video support.

**Video** [12]:
- Remove the audio track from silent background loops (`-an`).
- Use `preload="none"` or `"metadata"` for videos the visitor starts.
- The poster counts as an LCP candidate.
- Use `loading="lazy"` on below-the-fold videos.
- YouTube embeds blocked the main thread for more than 1.7 s on the median site, so use a click-to-load facade.

**Hero snippet (synthesis, following Astro and web.dev):**
```astro
<Picture
  src={hero}
  formats={['avif', 'webp']}
  layout="full-width"
  priority
  alt="Hotový bazén s drevenou terasou, realizácia SPEKTRUM BAU"
/>
```
For a different mobile crop, use `getImage()` to build a separate portrait source, or a `<picture>` with `<source media="(max-width: 767px)">`.

## 6. Mobile-first responsive behaviour

- **Phone screens fit much less.** Content above the fold on a large monitor takes about 5 screenfuls on a small phone, so prioritise content over UI chrome. [20]
- **Sessions are short and often interrupted.** The average mobile session is about 72 s, compared with 150 s on desktop. Put the gist first and keep tasks simple. [20]
- **Typing on a phone is hard.** Keep forms short, and use the phone's own features. [20]
  - **(synthesis)** `tel:` links, WhatsApp links and `type="tel"`/`type="email"` keyboards with correct `autocomplete`.
- **Touch targets need to be bigger than mouse targets.** [20] WCAG 2.2 AA requires at least 24×24 CSS px, with a spacing exception. Larger is encouraged for important controls. [21]
  - **(synthesis)** Aim for 44–48 px for buttons, filter chips and lightbox arrows.
- **(synthesis) Sticky mobile contact bar:** call · WhatsApp · dopyt, at the bottom, not covering content, and hidden while the contact form is on screen.

## 7. Accessibility (WCAG 2.2 AA)

- **Contrast:** 4.5:1 for text, 3:1 for large text. Gold is fine on anthracite (9.31:1) and fails on cream (1.46:1). [16] (ratios calculated)
- **Target size:** at least 24×24 CSS px (2.5.8). [21]
- **Motion:**
  - Moving content that starts on its own, lasts more than 5 s and sits next to other content needs a pause, stop or hide control. That covers looping hero video and auto-advancing sliders. [22]
  - Respect `prefers-reduced-motion: reduce`. Parallax and zoom effects can cause motion sickness. Check it in JS with `matchMedia('(prefers-reduced-motion: reduce)')`, and stop GSAP ScrollTrigger parallax or OGL animations when it matches. [23]
  - **(synthesis)** Under reduced motion, show the poster instead of a video and disable smooth-scroll effects.
- **Alt text:** follow the W3C decision tree. [24]
  - Informative photos get a short description of what matters.
  - Decorative images get `alt=""`.
  - Linked images describe where the link goes.
  - **(synthesis)** Example: "Kúpeľňa s walk-in sprchou, veľkoformátový obklad, realizácia Bratislava". Don't write "obrázok".
- **Dialogs and lightboxes:** follow the APG modal dialog pattern (focus trap, Escape, close button, focus returns). [14]
- **Forms:**
  - Every field needs a `<label>`.
  - Errors must use more than colour: outline, text and weight.
  - Keep the user's input after an error and explain the problem specifically. [9]

## 8. Trust signals

NN/g's four credibility factors [7]:
1. **Design quality:** organised navigation, a fitting colour scheme and imagery, no typos. Colour and white space signal budget vs luxury.
2. **Upfront disclosure:** show contact details prominently. Say what's included, and give price ranges if exact prices aren't possible. Don't make people fill in long forms to get a quote.
3. **Comprehensive, correct, current content:** thorough, useful content signals expertise. Show photos from all stages of the work and of the people doing it. Cover the full range of services, so no type of customer feels left out.
   - **(synthesis)** Show bathrooms, floors, stairs and interiors as well as pools, since pools dominate the current photo set.
4. **Connected to the rest of the web:** every participant in NN/g's study said they would read reviews before hiring. People trust reviews on outside sites more than testimonials on the company's own site, so link out to them.

- **Google rating (synthesis):** show "★ Google hodnotenie" with the count and a link to the Google Business Profile. Don't add self-serving `AggregateRating` markup for the business itself. Google's review-snippet docs limit LocalBusiness review snippets to sites that review *other* businesses. [11]
- **Roman in person and process section:** supported by [7] and [2], and matches the earlier quality research.
- **Partner and supplier logos (project notes):** logos need the supplier's permission. Before any consent, show material and brand *names* in text inside case studies.
- **Portfolio conventions:** Smashing found client logos often linked to case studies and testimonials. 74.5% of the portfolios had no workflow page. [8] A process section would therefore stand out. **(synthesis)**

## 9. Conversion: CTAs, form, phone/WhatsApp, response time

- **Short form.** NN/g: remove fields that can be derived, collected later or omitted. In one of their own forms they cut 6 fields to 2. Use one column, labels above the fields, no placeholder-only labels, no reset button, and at most 1–2 optional fields, clearly marked. [9]
- **Baymard (checkout research, applied by analogy):** the number of fields matters more than the number of steps. Most checkouts need only 8 fields, while the 2024 average was 11.3. Use a single name field: 42% of participants typed their full name into "First name" at least once. [10]
- **Proposed SPEKTRUM form (synthesis):**
  1. Meno a priezvisko (one field)
  2. Telefón (`type="tel"`, `autocomplete="tel"`)
  3. Typ práce: chips or radio buttons for kúpeľňa / podlaha / schody / bazén / interiér / iné
  4. Stručný popis (optional, marked "nepovinné")
  - E-mail optional, or skip it.
  - Optional photo upload ("Priložte fotku priestoru"). Phones have cameras, which NN/g notes can replace typing. [20]
  - GDPR consent text under the button, not as an extra field.
  - Button: "Odoslať dopyt". Then a thank-you message with the response-time promise.
- **Phone and WhatsApp (synthesis):** `tel:+421948781494` and a WhatsApp link (`https://wa.me/421948781494`) in the header, the sticky mobile bar and the contact section. Number from project notes.
- **Response-time promise:** NN/g found users expect to know how quickly a service responds, and sites that hide basic information get ruled out. [7]
  - **(synthesis)** e.g. "Ozveme sa do 24 hodín v pracovných dňoch", but only once Roman confirms he can keep it.
- **Placement:** in Smashing's study, only 12.7% of portfolios showed a phone number in the header. The contact link was top-right 71% of the time. 83.6% gave phone and email on the contact page. [8]
  - **(synthesis)** For mobile homeowners, showing the phone number in the header and sticky bar is worth breaking that convention.

---

## Sources (all fetched and read)

1. NN/g, *Homepage Design: 5 Fundamental Principles* (2024): https://www.nngroup.com/articles/homepage-design-principles/
2. NN/g, *Photos as Web Content* (2010, reviewed 2026): https://www.nngroup.com/articles/photos-as-web-content/
3. NN/g, *Scrolling and Attention* (2018): https://www.nngroup.com/articles/scrolling-and-attention/
4. web.dev, *Web Vitals*: https://web.dev/articles/vitals
5. Astro docs, *Images*: https://docs.astro.build/en/guides/images/
6. web.dev, *Serve responsive images*: https://web.dev/articles/serve-responsive-images
7. NN/g, *Trustworthiness in Web Design: 4 Credibility Factors* (2016): https://www.nngroup.com/articles/trustworthy-design/
8. Smashing Magazine, *Portfolio Design Study: Design Patterns and Current Practices* (2009): https://www.smashingmagazine.com/2009/09/portfolio-design-study-design-patterns-and-current-practices/
9. NN/g, *Website Forms Usability: Top 10 Recommendations* (2016): https://www.nngroup.com/articles/web-form-design/
10. Baymard Institute, *Checkout Optimization: 5 Ways to Minimize Form Fields in Checkout* (2024): https://baymard.com/research-articles/checkout-flow-average-form-fields
11. Google Search Central, *Review snippet (Review, AggregateRating) structured data*: https://developers.google.com/search/docs/appearance/structured-data/review-snippet
12. web.dev, *Video performance*: https://web.dev/learn/performance/video-performance
13. web.dev, *Use WebP images*: https://web.dev/articles/serve-images-webp
14. W3C WAI-ARIA APG, *Dialog (Modal) Pattern*: https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/
15. NN/g, *Legibility, Readability, and Comprehension* (2015): https://www.nngroup.com/articles/legibility-readability-comprehension/
16. W3C WAI, *Understanding SC 1.4.3 Contrast (Minimum)*: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
17. web.dev, *Optimize Largest Contentful Paint*: https://web.dev/articles/optimize-lcp
18. web.dev, *Browser-level image lazy loading*: https://web.dev/articles/browser-level-image-lazy-loading
19. Astro docs, *astro:assets reference* (priority, layout, widths): https://docs.astro.build/en/reference/modules/astro-assets/
20. NN/g, *Mobile User Experience: Limitations and Strengths* (2015): https://www.nngroup.com/articles/mobile-ux/
21. W3C WAI, *Understanding SC 2.5.8 Target Size (Minimum)*: https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum
22. W3C WAI, *Understanding SC 2.2.2 Pause, Stop, Hide*: https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide
23. web.dev, *prefers-reduced-motion: Sometimes less movement is more*: https://web.dev/articles/prefers-reduced-motion
24. W3C WAI, *An alt Decision Tree*: https://www.w3.org/WAI/tutorials/images/decision-tree/
25. NN/g, *Placeholders in Form Fields Are Harmful*: https://www.nngroup.com/articles/form-design-placeholders/ (fetched; supports the "no placeholder-only labels" point in [9])

Caveats:
- The Smashing portfolio study is from 2009 and covers design agencies, so use it for structural patterns only.
- Baymard's numbers come from e-commerce checkout, so they apply to a lead form only by analogy.
- No fetched source covers before/after sliders or masonry specifically. Those points are marked (synthesis).
