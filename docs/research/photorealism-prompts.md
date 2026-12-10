# Photorealism prompts: making AI images look like real photographs

*Archived 10 Dec 2026. Condensed from [files/photoreal-prompts.md](../../research-exports/photoreal-prompts.md) (full templates T1–T10, tool notes and sources).*

## Core techniques

1. **Prompt the camera, not the quality.** "Shot on Fujifilm GFX 100S, 100mm macro lens, f/8, ISO 100, tripod". Drop "photorealistic", "8k", "hyperrealistic", "ultra-detailed", "perfect".
2. **One named, directional light source** with direction, softness and colour, e.g. "a single hard light from the upper left, almost parallel to the surface". Raking light for texture, north-window daylight for calm interiors, overcast for outdoor, golden hour for terraces.
3. **Material-specific texture words:** open pores and pits in travertine (some resin-filled), oak growth rings and medullary rays, faint trowel arcs in Venetian plaster, caustic lines under water, slight sheen on oiled ipe.
4. **Small imperfections:** shade differences between boards, a hairline crack, tiny chips at a stone edge, a few water droplets, dust.
5. **Guard against AI tells:** plastic/over-smooth surfaces, wavy grout lines, cloned boards, HDR oversaturation, dead-centre symmetry, shadows going different ways, cut-out halos, even noise. Check at 100 % zoom.
6. **Phrase negatives positively.** Flux has no negative-prompt field; Google suggests "semantic negative prompts". Only Midjourney has `--no`.
7. **Tool realism switches:** Midjourney `--raw` with low `--s` (about 50); FLUX1.1 [pro] Ultra `raw: true`; Nano Banana / ChatGPT: iterate one change at a time. **Midjourney V9 has been the default since 9 Dec 2026.** Imagen is shut down; Google points to Nano Banana.
8. **Finish lightly and label honestly.**

### Negative → positive equivalents

| Don't write | Write instead |
|---|---|
| no CGI / no 3D render | a photograph taken with a real camera, shot on … |
| no plastic look | matte, mineral surface; light sinks into the pores instead of reflecting off them |
| no repeating pattern | every board and stone with its own grain and shade |
| no warped geometry | straight, parallel grout lines; tile edges meet at right angles |
| no oversaturated HDR | muted, natural colours; restrained contrast |
| no people | an empty room |
| no text / watermark | clean, unmarked surfaces |
| no perfect symmetry | camera a little off-centre, framing slightly asymmetric |

### Improved shared suffix for studio macros

```
Shot on Fujifilm GFX 100S, 100mm macro lens, f/8, ISO 100, tripod. A single hard light from the upper left, almost parallel to the surface, so pores, joints and grain cast tiny shadows. Seamless matte anthracite (#242528) backdrop. Subtle fine film grain, natural colour balance, muted saturation. Interior-architecture photograph for a renovation company's website. 3:2.
```

(Replaces the earlier suffix `100mm macro, f/8, raking light, anthracite #242528 background, editorial, photorealistic, 3:2`.)

## Prompt templates (overview)

Each template in the full file has a **Prompt** (Nano Banana, ChatGPT, Flux, phrased positively), a **Midjourney line** (ends with parameters) and an **Optional negative** (ChatGPT "No …" sentence / Midjourney `--no`).

| # | Subject | Light / camera highlights |
|---|---|---|
| T1 | Natural travertine, macro | raking light upper left; GFX 100S 100mm macro f/8; anthracite backdrop |
| T2 | Travertine feature wall in a bathroom | north-facing daylight; Sony A7R V 24mm tilt-shift; not inside a shower (needs impregnation) |
| T3 | Oak herringbone parquet with raking light | late-afternoon sun low from left; GFX 100S 45mm f/11; Barlinek Dub Caramel reference |
| T4 | Large-format porcelain tile joint (edge detail) | hard light from left; 2 mm epoxy joint slightly below tile face |
| T5 | Venetian / lime plaster with trowel marks | soft daylight at shallow angle; Sony A7R V 90mm macro |
| T6 | Pool water with caustics over glass mosaic | sunlight from above, polariser; variant for PVC liner (AI tends to invent mosaic grids on liners) |
| T7 | Walk-in shower with a linear drain | frosted-window daylight; floor slope ~2 %, don't exaggerate |
| T8 | Finished-room wide shot (living room) | late-afternoon daylight + practical lamp; Canon EOS R5 24mm tilt-shift |
| T9 | Terrace with ipe decking | soft overcast |
| T10 | Terrace with 20 mm porcelain paving | golden-hour raking sun from right |

### Example: T1 Midjourney line

```
close-up photograph of a honed natural travertine slab, warm beige and light walnut, open pores and small irregular pits, some pits filled flush with matching resin, faint horizontal banding, matte mineral surface, single hard light from upper left almost parallel to the surface, seamless matte anthracite #242528 backdrop, shot on Fujifilm GFX 100S 100mm macro f/8 ISO 100, subtle film grain --ar 3:2 --raw --s 50 --no text, watermark, glossy, plastic
```

Optional negative (ChatGPT): "No gloss, no plastic sheen, no repeating pore pattern, no text or watermark."

**Material accuracy:** the myMEO "Travertine" panels are **PVC + limestone powder, not real stone** ([materials-research.md](materials-research.md)). T1–T2 are for real natural travertine. Attach a real close-up from [`files/macro-refs/`](../../references/macro-refs/) as a reference image where possible.

## Checking outputs for the "AI sheen" (100 % zoom)

- **Surfaces:** pores and grain visible, or smoothed?
- **Lines:** grout lines, slab edges, deck boards, drain edges straight and continuous?
- **Repetition:** cloned boards, repeated veins?
- **Light:** one main direction, shadows agree?
- **Colour:** muted and natural, not HDR?
- **Composition:** slightly off-centre looks more real.
- **Edges and depth:** cut-out halos, gradual blur fall-off?
- **Details:** reflections, duplicated fixtures, garbled text.
- **Material truth:** texture matches the real product?

## Post-processing checklist

1. Pick at 100 % zoom; fix by regenerating/editing, not heavy retouching.
2. Crop to one ratio per use: 3:2 gallery cards, 16:9 or 21:9 hero banners, 4:5 mobile. Straighten verticals.
3. Neutral white balance, restrained saturation, gentle S-curve. Keep brand colours for the page design, not painted into the photo.
4. Match the set: AI images next to Roman's real photos, same warmth/contrast/brightness. The photo-test pipeline (colour normalisation + 3:2 crop) can be the reference.
5. Fine grain that follows brightness (more in shadows), plus a little colour noise.
6. Very light lens character: slight vignette, tiny chromatic fringing at high-contrast edges.
7. Light output sharpening for web size only.
8. Upscaling caution: AI upscalers can invent pores or repaint texture; compare at 100 %.
9. Export AVIF/WebP with JPEG fallback, sizes the layout needs, lazy below the fold.
10. Keep C2PA Content Credentials and SynthID metadata; don't strip them.
11. Label it and write honest alt text, e.g. "Ilustračná vizualizácia: travertínová stena v kúpeľni".

## Rules for AI images on the site

- Label every AI image with a visible caption or badge **"Ilustračná vizualizácia"**.
- **Never put AI images under "Naše realizácie"** or anywhere they could be read as Roman's work. Real jobs use Roman's own photos only.
- **No AI-generated faces of real people** such as Roman.
- **EU AI Act Article 50** transparency obligations apply **from 2 August 2026**: deployers of AI systems generating image content that is a deep fake (resembles existing persons, objects, places or events and would falsely appear authentic) must disclose that it was artificially generated, clearly and at the latest at first exposure. A photoreal AI bathroom shown as a finished SPEKTRUM BAU job is exactly the risky case. General guidance, not legal advice.
