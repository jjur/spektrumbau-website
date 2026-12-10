# Texturing techniques for high-end websites: developer reference

**Project:** SPEKTRUM BAU s. r. o. (Bratislava), interior renovation: floors and parquet, stone, tiles, pools, plaster and plasterboard
**Stack:** Astro (static), GSAP, OGL · **Brand:** anthracite `#242528`, gold `#F4C34D`, cream
**Written:** 10 Dec 2026 · **Snippets:** [`snippets/`](./snippets/) · **Demo:** [`snippets/demo.html`](./snippets/demo.html)

> Note on the repo: there is no GitHub repo for the site yet (the planned `jjur/spektrumbau-website` was never created). These files live only on the box under `/workspace/spektrumbau/docs/references/`. Move them into the repo's docs once it exists.

---

## Top 5 for SPEKTRUM BAU

| # | Technique | Why it fits SPEKTRUM BAU |
|---|-----------|--------------------------|
| 1 | **Real macro photos of the materials, with a CSS hover zoom** (AVIF/WebP, `srcset`) | Nothing procedural matches a real travertine pore or oak grain. The earlier research already put macro photos first, and they are what sells "durable, high-quality work". |
| 2 | **Static grain overlay on anthracite sections** (SVG `feTurbulence` data-URI or a 128 px PNG tile, `soft-light`, 4–8 % opacity) | Takes the flat digital look off large dark areas for almost no cost: no extra request with the data-URI, and no animation needed. |
| 3 | **Canvas "scratch to reveal" / slider before–after** of real jobs | Before/after is the strongest proof in renovation. The slider fallback keeps it keyboard- and screen-reader-friendly. |
| 4 | **OGL raking-light material card** (photo plus height or normal map, pointer-driven low-angle light), loaded lazily as an enhancement | This is the interactive version of the "light-raking video" idea. It shows surface relief on stone, plaster and wood. The static `<img>` stays underneath, so nothing breaks without WebGL. |
| 5 | **CSS/SVG structural patterns**: tile-joint grids, board lines, gold hairlines, `mask-image` edge fades | Cheap, crisp, resolution-independent details that tie sections together. Gold is used only as lines on anthracite, which matches the contrast rule. |

**Rule of thumb:** use real photos for anything that shows *a product or a job*. Use procedural textures (CSS, SVG, shaders) only for *atmosphere*: backgrounds, transitions and grain. A generated "marble" next to a real travertine photo looks fake and undercuts the quality message.

---

## 1. CSS texture patterns: gradients, conic/repeating, blend modes, mask-image

File: [`snippets/css-patterns.css`](./snippets/css-patterns.css)

- **`repeating-linear-gradient`** draws grout joints, deck boards and brushed-metal hairlines with no image at all. Use 1–2 px lines and low-alpha colours.
- **`conic-gradient`** (Baseline, available since Nov 2020 per MDN) makes angular wedges. Used very softly it gives a "caustic shimmer" on anthracite. Keep it subtle.
- **Blend modes:** `mix-blend-mode` / `background-blend-mode`. `soft-light` and `overlay` suit grain. `color` tints a greyscale material photo towards anthracite. `multiply` darkens. `mix-blend-mode` creates a stacking context, so wrap it in `isolation: isolate` to stop it blending with the page behind.
- **`mask-image`** fades a texture or photo out at its edges, or limits grain to a band. Gradients work as masks (`linear-gradient(black, transparent)`). MDN notes that CSS masking is "Baseline Newly available". Add the `-webkit-mask-image` prefix for older Safari (web.dev). Watch out: MDN says mask images referenced by `url()` are not accepted from `file://`, so test through a local server.

```css
/* tile-joint grid */
.pattern-joints {
  background-color: #e9e3d6;
  background-image:
    repeating-linear-gradient(0deg,  rgba(36,37,40,.18) 0 1px, transparent 1px 120px),
    repeating-linear-gradient(90deg, rgba(36,37,40,.18) 0 1px, transparent 1px 120px);
}
/* gold hairline: gold on anthracite only */
.rule-gold { height: 1px; background: linear-gradient(90deg, transparent, #f4c34d 20%, #f4c34d 80%, transparent); }
/* fade a photo at the sides */
.fade-edges {
  -webkit-mask-image: linear-gradient(90deg, transparent, #000 12%, #000 88%, transparent);
          mask-image: linear-gradient(90deg, transparent, #000 12%, #000 88%, transparent);
}
```

Sources: [MDN conic-gradient](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/conic-gradient) · [MDN mix-blend-mode](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mix-blend-mode) · [MDN mask-image](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-image) · [web.dev CSS masking](https://web.dev/articles/css-masking)

---

## 2. Noise and grain overlays

Files: [`snippets/grain-overlay.css`](./snippets/grain-overlay.css), [`snippets/noise-data-uri.svg`](./snippets/noise-data-uri.svg) (+ the encoded [`noise-data-uri.txt`](./snippets/noise-data-uri.txt)), [`snippets/canvas-grain.js`](./snippets/canvas-grain.js)

| Method | How | Cost | Notes |
|---|---|---|---|
| **SVG `feTurbulence` data-URI** | Inline SVG filter as `background-image: url("data:image/svg+xml,…")` | No network request. The browser rasterises the filter once per tile size and caches it. Re-rasterising can happen on zoom or resize. | `fractalNoise`, `baseFrequency` 0.65–0.9 for fine grain, `numOctaves` 3, `stitchTiles='stitch'` so tiles meet cleanly. Add `feColorMatrix type='saturate' values='0'` to make it greyscale, because raw turbulence is coloured (CSS-Tricks "Grainy Gradients"). |
| **Tiny PNG tile** (128×128) | `background-repeat: repeat` | About 17 KB for our tile. Noise compresses badly, so expect tens of KB. One decode. | Predictable across browsers. Good if the SVG filter renders differently somewhere. |
| **Canvas-generated tile** | `makeGrainTile()` → `toDataURL()` | CPU once at load. No request. | Deterministic seed, so the grain is the same on every reload. |
| **Animated grain** | Oversized pseudo-element (`inset: -50%`) moved by `transform` in `steps()` | A composited layer that repaints or recomposites every step, forever. | CSS-Tricks "Animated Grainy Texture" uses an 8 s `steps(10)` loop. Use it on one section at most, and turn it off for reduced motion and on mobile. **Static grain is enough for SPEKTRUM BAU.** |

Compact CSS grain overlay (tested in the demo):

```css
.grain { position: relative; isolation: isolate; background: #242528; }
.grain::after {
  content: ""; position: absolute; inset: 0; z-index: -1; pointer-events: none;
  background-image: var(--sb-noise);      /* SVG feTurbulence data-URI, greyscale */
  background-size: 200px 200px;
  opacity: .07;                           /* 0.04–0.10 on dark; half of that on cream */
  mix-blend-mode: soft-light;
}
```

SVG noise source (before encoding):

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="200" height="200">
  <filter id="n" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="3" stitchTiles="stitch"/>
    <feColorMatrix type="saturate" values="0"/>
  </filter>
  <rect width="100%" height="100%" filter="url(#n)"/>
</svg>
```

Sources: [CSS-Tricks: Grainy Gradients](https://css-tricks.com/grainy-gradients/) · [CSS-Tricks: Animated Grainy Texture](https://css-tricks.com/snippets/css/animated-grainy-texture/) · [ibelick: Creating grainy backgrounds with CSS](https://ibelick.com/blog/create-grainy-backgrounds-with-css) · [Codrops: SVG Filter Effects, Creating Texture with feTurbulence](https://tympanus.net/codrops/2019/02/19/svg-filter-effects-creating-texture-with-feturbulence/)

---

## 3. Material simulation: wood, stone, brushed metal, fabric

Files: [`snippets/shaders.glsl`](./snippets/shaders.glsl), [`snippets/svg-embossed-plaster.svg`](./snippets/svg-embossed-plaster.svg), [`snippets/css-patterns.css`](./snippets/css-patterns.css)

| Material | CSS | SVG | Shader (GLSL) | Real photo? |
|---|---|---|---|---|
| **Wood / parquet** | `repeating-linear-gradient` for board joints, plus a brown gradient | Anisotropic `feTurbulence` (`baseFrequency="0.01 0.2"`) as streaks | `wood()`: sine rings warped by fBm, stretched along the board | **Yes.** Oak grain, knots and herringbone joints are specific. Procedural wood reads as "generic laminate". |
| **Stone: marble / travertine** | Not convincing | The SVG spec says `feTurbulence` "allows the synthesis of artificial textures like… marble" | `marble()`: `sin(x + turbulence)`, turbulence = Σ abs(simplex noise) | **Yes** for product cards. Procedural marble works for abstract backgrounds only. Travertine's pores and filled holes are hard to fake. |
| **Brushed metal** | Many hair-thin vertical lines at varied alphas | `feTurbulence baseFrequency="0.9 0.004"` plus `feDiffuseLighting` | `brushed()`: fBm stretched 400:3 | OK procedurally for *backgrounds* (e.g. fixture finishes). For a real product, use a photo. |
| **Fabric / felt / plaster** | Noise overlay on a flat colour | Rough-paper recipe: fractalNoise, 5 octaves, `feDiffuseLighting` with `feDistantLight` (Codrops) | fBm, low contrast | Venetian plaster and microcement: **photo**. Felt-like grain: procedural is fine as an overlay. |

**When real photos win (be honest):**
- Whenever the visitor is judging *the material itself*: material cards, galleries, "materiály" pages. Procedural textures have no real colour variation, no real pore structure and visible repetition.
- Whenever the site claims durability or quality. A synthetic texture quietly contradicts that claim.
- Procedural wins for atmosphere (grain, subtle backgrounds), for animated transitions (displacement between images) and for effects that must react to input (pointer light, hover distortion). There it is applied *on top of* a real photo.

---
## 4. WebGL and shader textures with OGL

File: [`snippets/RakingLightMaterial.astro`](./snippets/RakingLightMaterial.astro) · noise: [`snippets/shaders.glsl`](./snippets/shaders.glsl)

**OGL basics** (from the OGL examples and source):
- `new Renderer({ canvas, dpr })`. **`dpr` defaults to 1** in OGL 1.0.11, so pass `dpr: Math.min(devicePixelRatio, 1.75)` explicitly for sharp output.
- `new Triangle(gl)` is a single fullscreen triangle with `uv` 0→2. That is cheaper than a two-triangle quad.
- Textures: create an empty `new Texture(gl)` and assign `texture.image = img` once the image has loaded (OGL `textures.html` example). OGL's `Texture` flips images on upload by default (`flipY = true`).
- OGL ships `TextureLoader` and `KTXTexture` for compressed textures. `TextureLoader.load(gl, { src: { s3tc: …, etc: …, jpg: … } })` picks the first supported format in the order listed (OGL `compressed-textures.html`).

**Noise:** fBm = several octaves of noise, each at higher frequency (lacunarity) and lower amplitude (gain) (The Book of Shaders, ch. 13). Inigo Quilez shows gradient noise with *analytical derivatives*, which give normals for lighting directly and more cheaply than sampling the noise several times.

**Raking-light effect on a material photo.** The idea is the one used for normal and bump mapping: lighting depends on the angle between the light and the surface normal. Store per-pixel normals in a texture, and move the light with the pointer at a low elevation so grazing light exaggerates the relief.
- **Normal map** (best): a tangent-space RGB normal map. Generate it offline from photos with a tool (Materialize, NormalMap-Online, or a Substance/Photoshop export). Our demo normal map was derived from a blurred greyscale of the photo, which is a rough approximation.
- **Height map**: a greyscale height image. The shader computes normals with central differences (4 extra texture reads).
- **Luminance as height** (no extra asset): use the photo's own brightness. It works, but dark veins read as "deep", so dark and light patches get fake relief.

Shader core (tested in headless Chrome with OGL 1.0.11, see checks):

```glsl
vec3 normalAt(vec2 uv) {
  if (uMode == 0) { vec3 n = texture2D(tData, uv).rgb * 2.0 - 1.0; n.y = -n.y; return normalize(n); }
  float hl = heightAt(uv - vec2(uTexel.x, 0.0));
  float hr = heightAt(uv + vec2(uTexel.x, 0.0));
  float hd = heightAt(uv - vec2(0.0, uTexel.y));
  float hu = heightAt(uv + vec2(0.0, uTexel.y));
  return normalize(vec3(-(hr - hl), (hu - hd), 1.0 / (uRelief * 12.0)));
}
// ...
vec3 L = normalize(vec3((uLight - vUv) * vec2(1.6, 1.0), 0.22)); // low z = grazing light
float diff = max(dot(n, L), 0.0);
float shade = mix(1.0, 0.55 + 0.75 * diff, uHover);   // rest state = untouched photo
```

**Displacement on hover:** offset `uv` by `(pointer − uv) × (height − 0.5) × k × hover`. Keep `k` tiny (≈0.01). Larger values look liquid, which is wrong for stone. Codrops' displacement-hover and OGL flowmap demos show the family of effects.

**Cover crop:** the Astro sketch computes `uScale`/`uOffset` so the GL texture matches `object-fit: cover` on the `<img>` underneath, so the canvas lines up with the fallback image.

**Texture loading:** use `onload` (then `texture.image = img`). In our headless-Chrome runs, `img.decode()` and some `Image` loads failed intermittently ("source image cannot be decoded", or no server request at all), while the same files loaded fine in other runs. Treat that as a headless quirk, but prefer `onload` and keep the `<img>` fallback visible until the GL texture is ready.

**Render on demand:** the Astro sketch runs the rAF loop only while the light or hover value is still easing, and stops when it settles. It also pauses when the card is offscreen (IntersectionObserver) or the tab is hidden.

Sources: [OGL textures example](https://github.com/oframe/ogl/blob/master/examples/textures.html) · [OGL compressed textures example](https://github.com/oframe/ogl/blob/master/examples/compressed-textures.html) · [Codrops: Mouse Flowmap Deformation with OGL](https://tympanus.net/codrops/2019/09/25/mouse-flowmap-deformation-with-ogl/) · [Codrops: WebGL Distortion Hover Effects](https://tympanus.net/codrops/2018/04/10/webgl-distortion-hover-effects/) · [Codrops: Fake 3D image effect with depth maps](https://tympanus.net/codrops/2019/02/20/how-to-create-a-fake-3d-image-effect-with-webgl/) · [Apoorva Joshi: Exploring bump mapping with WebGL](https://apoorvaj.io/exploring-bump-mapping-with-webgl) · [The Book of Shaders: fBm](https://thebookofshaders.com/13/) · [Inigo Quilez: Gradient noise derivatives](https://iquilezles.org/articles/gradientnoise/)

---

## 5. SVG texture generation

File: [`snippets/svg-embossed-plaster.svg`](./snippets/svg-embossed-plaster.svg)

- **`feTurbulence`** generates Perlin noise/turbulence. `type="fractalNoise"` is smoother than `turbulence`. `baseFrequency` 0.02–0.2 is "a useful starting point" for most textures, and higher means finer. Going past about 5 octaves adds little (Codrops, Sara Soueidan).
- **`feDisplacementMap`** uses the noise as a displacement map to distort images or text, for "hand-applied" edges or hover distortion. `scale` sets the strength. Codrops warns that animating SVG filters is resource-intensive, so keep animated filter areas small.
- **`feDiffuseLighting` / `feSpecularLighting`** light the source using **its alpha channel as a bump map**. `feTurbulence` fills alpha with noise, which makes a variable-height terrain (Codrops, quoting Michael Mullany). Light sources: `feDistantLight` (sun, set by azimuth/elevation), `fePointLight`, `feSpotLight`. MDN: the specular result "is intended to be combined with a texture using the `add` term" of `feComposite operator="arithmetic"`.

```svg
<filter id="plaster" color-interpolation-filters="sRGB">
  <feTurbulence type="fractalNoise" baseFrequency="0.012 0.02" numOctaves="5" seed="4" result="noise"/>
  <feDiffuseLighting in="noise" lighting-color="#f6f1e7" surfaceScale="3" result="diffuse">
    <feDistantLight azimuth="235" elevation="35"/>
  </feDiffuseLighting>
  <feSpecularLighting in="noise" surfaceScale="2" specularConstant="0.25" specularExponent="18" result="spec">
    <feDistantLight azimuth="235" elevation="35"/>
  </feSpecularLighting>
  <feComposite in="diffuse" in2="spec" operator="arithmetic" k1="0" k2="1" k3="1" k4="0"/>
</filter>
```

Demo result: the left half gives a convincing rough-plaster relief. The right half, strongly anisotropic noise for "brushed metal", came out as flat grey vertical streaks. It needs tuning or a photo. Use SVG lighting for decorative panels and section backgrounds, not for showing a product.

Sources: [Codrops: Creating Texture with feTurbulence](https://tympanus.net/codrops/2019/02/19/svg-filter-effects-creating-texture-with-feturbulence/) · [MDN feSpecularLighting](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feSpecularLighting)

---

## 6. Canvas 2D texture effects

Files: [`snippets/canvas-grain.js`](./snippets/canvas-grain.js), [`snippets/before-after-reveal.js`](./snippets/before-after-reveal.js)

- **Generated grain:** fill an `ImageData` with seeded pseudo-random greys (mulberry32), then export it with `toDataURL()` as a repeating CSS background.
- **Scratch to reveal / before–after:** the "after" image is an `<img>` underneath. The "before" image is painted on a `<canvas>` on top. Pointer strokes erase the canvas with `globalCompositeOperation = 'destination-out'` (MDN: "the existing content is kept where it doesn't overlap the new shape") using a soft radial-gradient brush.
  - Accessibility: an `<input type="range">` drives a left-to-right wipe for keyboard and screen-reader users. The `<img>` carries the alt text and is the no-JS fallback.
  - Strokes are stored in normalised coordinates and replayed on resize. `setPointerCapture` is wrapped in try/catch because synthetic events can throw.
  - Tested in the demo: a simulated stroke revealed a coloured band through the greyscale "before". The "before" image is a **simulated** desaturated copy of a real job photo, not a real before shot.

Sources: [MDN globalCompositeOperation](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/globalCompositeOperation)

---
## 7. Performance and accessibility

| Topic | Recommendation for SPEKTRUM BAU |
|---|---|
| **Image formats** | Serve AVIF first, then WebP, then JPEG via `<picture>`. Smashing: "AVIF is a solid first choice if lossy… compression is acceptable and saving bandwidth is the number one priority", and WebP is more widely supported. Use `srcset`/`sizes` with 3–5 widths (web.dev responsive images). |
| **Texture sizes (WebGL)** | Upload textures no larger than their displayed size × DPR. MDN: WebGL 1 needs power-of-two sizes for mipmaps, and `MAX_TEXTURE_SIZE` is at least 4096 everywhere. Skip mipmaps for flat 2D quads that are never minified (MDN WebGL best practices). |
| **KTX2 / Basis for WebGL** | GPU-compressed textures are smaller in GPU memory and faster to sample, but lower quality, and "generally only acceptable for colors (not e.g., normals…)" (MDN). So compress the colour photo if at all, and keep normal and height maps as PNG/WebP. OGL's `TextureLoader` can pick among s3tc/etc/pvrtc KTX files, and OGL has a `BasisManager`. **For a few material cards this is overkill.** Use WebP/AVIF via `<img>` and let the browser decode. |
| **DPR caps** | Cap at 1.5–2 (`Math.min(devicePixelRatio, 1.75)`). Fragment cost grows with the square of DPR. MDN notes non-integer DPR can cause artefacts. `ResizeObserver` with `device-pixel-content-box` is the most reliable sizing. |
| **Pause offscreen** | `IntersectionObserver` with `rootMargin: '200px'` starts and stops rAF loops and CSS animations (`animation-play-state`). Also pause on `document.visibilitychange`. |
| **prefers-reduced-motion** | Opt in to motion inside `@media (prefers-reduced-motion: no-preference)`. In JS use `matchMedia('(prefers-reduced-motion: reduce)')` and listen for `change` (web.dev). Files: [`snippets/reduced-motion.css`](./snippets/reduced-motion.css), [`snippets/motion-guard.js`](./snippets/motion-guard.js). Verified in headless Chrome with `--force-prefers-reduced-motion`: `allowWebGL()` returned `false`. |
| **Mobile GPU fallbacks** | The static `<img>` is always in the DOM. Initialise WebGL only if `allowWebGL()` passes: WebGL available, not reduced motion, and not `deviceMemory ≤ 2` or `hardwareConcurrency ≤ 2` (both are Chromium hints and may be undefined). Create the GL context lazily when the card nears the viewport. |
| **Filters and backdrop-filter while scrolling** | web.dev: "`backdrop-filter` may harm performance. Test it before deploying", and it suggests falling back to a pre-blurred image. SVG filters over large areas are resource-intensive (Codrops). Avoid `filter`/`backdrop-filter` on elements that move during scroll, and never animate SVG filters full-screen. Grain as a *background image* is cheaper than grain as a live `filter: url()`. |
| **LCP impact** | Never lazy-load the LCP image, and give it `fetchpriority="high"` (web.dev optimize LCP). Load OGL and effect scripts as deferred modules after the hero. The hero stays a plain `<img>`/`<picture>`. Don't make the hero depend on WebGL or on a live SVG filter. |

Reduced-motion guard (JS), compact:

```js
const reduceMQ = matchMedia('(prefers-reduced-motion: reduce)');
export function allowWebGL() {
  if (reduceMQ.matches) return false;
  if (navigator.deviceMemory !== undefined && navigator.deviceMemory <= 2) return false;
  const c = document.createElement('canvas');
  return !!(c.getContext('webgl2') || c.getContext('webgl'));
}
export function onVisibility(el, start, stop) {
  new IntersectionObserver(([e]) => (e.isIntersecting ? start() : stop()), { rootMargin: '200px' }).observe(el);
}
```

Sources: [web.dev: Optimize LCP](https://web.dev/articles/optimize-lcp) · [web.dev: Serve responsive images](https://web.dev/articles/serve-responsive-images) · [Smashing: Modern image formats AVIF & WebP](https://www.smashingmagazine.com/2021/09/modern-image-formats-avif-webp/) · [MDN: WebGL best practices](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/WebGL_best_practices) · [web.dev: backdrop-filter](https://web.dev/articles/backdrop-filter) · [web.dev: prefers-reduced-motion](https://web.dev/articles/prefers-reduced-motion) · [MDN: Intersection Observer](https://developer.mozilla.org/en-US/docs/Web/API/Intersection_Observer_API) · [WebGLFundamentals: resizing the canvas](https://webglfundamentals.org/webgl/lessons/webgl-resizing-the-canvas.html)

---

## Files

| File | What it is |
|---|---|
| `snippets/grain-overlay.css` | Static and optional animated grain overlay, with a reduced-motion off switch |
| `snippets/noise-data-uri.svg` / `.txt` | Greyscale feTurbulence noise, raw and as an encoded data-URI |
| `snippets/css-patterns.css` | Joints, boards, brushed lines, conic shimmer, gold hairline, blend tint, mask fades |
| `snippets/svg-embossed-plaster.svg` | feTurbulence + diffuse/specular lighting (plaster), brushed variant, displacement filter |
| `snippets/shaders.glsl` | Value noise, fBm, simplex noise, wood/marble/brushed impressions |
| `snippets/RakingLightMaterial.astro` | OGL raking-light material card with `<img>` fallback, lazy init, render-on-demand, offscreen pause |
| `snippets/before-after-reveal.js` | Canvas scratch-to-reveal with a range-slider fallback |
| `snippets/canvas-grain.js` | Seeded canvas grain tile |
| `snippets/motion-guard.js`, `snippets/reduced-motion.css` | Reduced-motion and capability guards, IntersectionObserver helper |
| `snippets/demo.html` | Test page for all non-Astro snippets plus the OGL shader (OGL 1.0.11 vendored in `snippets/vendor/ogl`) |
| `snippets/checks/` | Headless-Chrome screenshots of the demo |

## Verification (headless Chrome 156, SwiftShader)

- **CSS grain, CSS patterns, blend tint, mask fade, PNG and canvas grain:** render as intended.
- **SVG plaster:** good relief. The **SVG brushed** variant is weak.
- **Canvas before/after:** the simulated scratch reveals the colour "after" through the greyscale "before" ([checks/ba-crop.png](./snippets/checks/ba-crop.png)).
- **OGL raking light:** both height-map and normal-map modes render with directional grazing light and no GL errors ([checks/demo-bottom.png](./snippets/checks/demo-bottom.png)).
- **Reduced motion:** emulated with `--force-prefers-reduced-motion`, and the guard disabled WebGL.
- **Caveat:** in later runs, headless Chrome intermittently failed to load some local images ("complete=true, naturalWidth=0", no server request). The earlier successful screenshots are kept in `checks/`. The Astro component itself was not compiled in an Astro project, because no repo exists yet. Its shader is the same one tested in the demo.
- **Image provenance:** `travertine*` come from the macro-ref set. `realizacia-*` come from Roman's parquet photo (photo-test crop_04). The "before" is a simulated desaturation.

## Sources fetched

- https://tympanus.net/codrops/2019/02/19/svg-filter-effects-creating-texture-with-feturbulence/
- https://css-tricks.com/grainy-gradients/
- https://ibelick.com/blog/create-grainy-backgrounds-with-css
- https://css-tricks.com/snippets/css/animated-grainy-texture/
- https://tympanus.net/codrops/2019/09/25/mouse-flowmap-deformation-with-ogl/
- https://tympanus.net/codrops/2018/04/10/webgl-distortion-hover-effects/
- https://tympanus.net/codrops/2019/02/20/how-to-create-a-fake-3d-image-effect-with-webgl/
- https://apoorvaj.io/exploring-bump-mapping-with-webgl
- https://github.com/oframe/ogl/blob/master/examples/textures.html (raw source)
- https://github.com/oframe/ogl/blob/master/examples/compressed-textures.html (raw source)
- https://thebookofshaders.com/13/
- https://iquilezles.org/articles/gradientnoise/
- https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feSpecularLighting
- https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/conic-gradient
- https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mix-blend-mode
- https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-image
- https://web.dev/articles/css-masking
- https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/globalCompositeOperation
- https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/WebGL_best_practices
- https://developer.mozilla.org/en-US/docs/Web/API/Intersection_Observer_API
- https://web.dev/articles/backdrop-filter
- https://web.dev/articles/prefers-reduced-motion
- https://web.dev/articles/optimize-lcp
- https://web.dev/articles/serve-responsive-images
- https://www.smashingmagazine.com/2021/09/modern-image-formats-avif-webp/
- OGL 1.0.11 npm package source (Renderer `dpr` default, Texture `flipY`, KTXTexture/TextureLoader), inspected locally
