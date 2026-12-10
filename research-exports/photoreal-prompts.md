# SPEKTRUM BAU: making AI images look like real photographs

*Researched 10 Dec 2026. Covers Google Nano Banana (Gemini image), ChatGPT / GPT image, Midjourney (V7–V9) and Flux. It has 10 copy-paste prompt templates for construction-material imagery, a post-processing checklist and rules for labelling AI images honestly.*

---

## 1. Summary

- **Describe the camera, not the quality.** Say which lens, which aperture, where the light comes from and what the surface looks like up close. Words like "photorealistic", "8k", "hyperrealistic", "ultra-detailed" or "perfect" ask for a *picture style*, and they tend to push results toward the glossy, over-sharpened "AI look".
- **Name one light source.** Real light has one clear direction and the shadows agree with it. Say "low sunlight from the left, almost parallel to the floor" rather than "cinematic lighting".
- **Ask for small imperfections.** Open pores, filled pits that don't quite match, slight board-to-board colour variation, hairline plaster cracks, a few water droplets, dust in a corner.
- **Put what you don't want in positive words.** Flux has no negative-prompt field. Google's own guide suggests "semantic negative prompts", meaning describing the wanted scene instead. Midjourney's \`--no\` is the only real negative switch.
- **Finish in post, lightly.** Add grain that follows the brightness (more in the shadows), a very slight vignette and restrained colour. AI upscalers can invent detail and can turn real texture into a plastic "repaint".
- **Label every AI image on the site** as an illustration or visualisation. Never put one among Roman's real jobs without a label.

---

## 2. How each tool handles prompts and negatives

| Tool | Negatives | Settings that help realism | Notes |
|---|---|---|---|
| **Google Nano Banana (Gemini image)** | No negative-prompt parameter. Google's best practices say: *Use "Semantic Negative Prompts": Instead of saying "no cars," describe the intended scene positively: "an empty, deserted street with no signs of traffic."* | Their photoreal template: *"A photorealistic [type of shot] of a [subject] in a [setting]. [Description of the light]. Shot from a [camera angle] with a [lens type]."* Set the aspect ratio and size (512px up to 4K; 8K is listed for the newest model) in \`response_format\`. Iterate in the same chat: "Keep everything the same, but …". | Google's own examples use "photorealistic" and "ultra-realistic", so it isn't banned. Just don't lean on it. All Gemini images carry an invisible SynthID watermark. The Imagen models are shut down and Google points to Nano Banana. Can take reference images, so a real macro photo of the material can anchor the texture. |
| **ChatGPT / GPT image** | No separate negative field. A plain "No …" sentence in the prompt works: OpenAI's own example ends *"No glamorization, no heavy retouching."* | OpenAI: *"Describe a photograph through its subject, framing, light, and texture."* Their example uses *"Shot like a 35mm film photograph, medium close-up at eye level, using a 50mm lens. Soft coastal daylight, shallow depth of field, subtle film grain, natural color balance."* | Iterate by editing the previous output one change at a time. OpenAI adds C2PA Content Credentials and SynthID to generated images, so keep the metadata. |
| **Midjourney** | **\`--no\`** at the end, items separated by commas, e.g. \`--no text, watermark, people\`. Same as weighing that part to −0.5. Caution from the docs: moderation reads each \`--no\` word on its own. | **\`--raw\`** (the docs list it as Raw Mode; older guides call it \`--style raw\`). Midjourney says it turns off the automatic "creative touch" and gives "more realistic, photo-like images". **\`--s\`/\`--stylize\`** 0–1000, default 100. Low = follows the prompt literally. **\`--v 7\`** for V7; **V9 became the default on 9 Dec 2026** and follows prompts more closely. \`--ar 3:2\`. V9 has a new 4K upscaler. | Put every parameter at the very end, with a space before the dashes and no punctuation inside them. |
| **Flux (Black Forest Labs)** | **No negative prompt.** FLUX 3 docs: *"FLUX 3 Image has no negative prompt field. If a negative instruction gives an unwanted result, describe the intended scene directly: 'an empty promenade' instead of 'no crowds'."* Unknown fields return 422. | Name the camera, lens or film stock: *"Name the camera, lens, or film stock instead of writing 'professional photo'."* Hex codes work when tied to one named object. FLUX1.1 [pro] Ultra has a **\`raw\`** mode for "a less synthetic, more natural aesthetic". | The docs say to avoid empty words like "beautiful", "iconic" or "masterpiece" and to name only things you could point to in the frame. There is no seed on FLUX 3, so generate several and pick. |

**Negative → positive equivalents for our materials**

| Don't write | Write instead |
|---|---|
| no CGI / no 3D render | a photograph taken with a real camera, shot on … |
| no plastic look | matte, mineral surface; light sinks into the pores instead of reflecting off them |
| no repeating pattern | every board and stone with its own grain and shade; natural variation from piece to piece |
| no warped geometry / straight lines | straight, parallel grout lines; the tile edges meet at right angles |
| no oversaturated HDR | muted, natural colours; restrained contrast; highlights that aren't clipped |
| no people | an empty room |
| no text / watermark | clean, unmarked surfaces |
| no perfect symmetry | the camera a little off-centre, the framing slightly asymmetric |

---

## 3. The top techniques

1. **Prompt the camera, not the quality.** Write "Fujifilm GFX 100S, 100mm macro, f/8, ISO 100, tripod". Drop "photorealistic", "8k" and "hyperrealistic", or leave them out entirely. Source: Imagera, which says those adjectives "push the render further from photography"; BFL, which says to name the camera/lens/film stock "instead of writing 'professional photo'".
2. **Use one named, directional light source.** Give its source, direction, softness and colour, e.g. "late-afternoon sun from a tall window on the left, low and almost parallel to the floor, casting long thin shadows in the grain". Name the source for the look you want: raking light for texture, north-window daylight for calm interiors, overcast for even outdoor shots, softbox for studio macros, golden hour for terraces, and practical lights (lamps in shot) for evening rooms.
3. **Give the material real, specific texture words.** Open pores and pits in travertine (some filled with resin), fine micro-scratches, oak growth rings and medullary rays, faint trowel arcs and cloudy tonal patches in Venetian plaster, efflorescence-free clean joints, dancing caustic lines under water, a slight sheen on oiled ipe.
4. **Ask for the small flaws that make it believable.** Slight shade differences between boards, a hairline crack, tiny chips at a stone edge, a few water droplets, a bit of dust. Avoid "perfect", "flawless" and "pristine".
5. **Guard against the known AI tells.** Over-smooth or plastic surfaces, warped or wavy grout lines, impossible joints, repeating cloned boards, over-saturated HDR, dead-centre symmetry, several soft shadows going different ways, cut-out halos, noise that is even across the whole frame. Check each output at 100 % zoom.
6. **Phrase negatives positively.** Google calls these "semantic negative prompts" and Flux has no negative field at all. Keep a \`--no\` line only for Midjourney.
7. **Use each tool's realism switch.** Midjourney \`--raw\` with low \`--s\` (about 50). FLUX1.1 [pro] Ultra \`raw: true\`. In Nano Banana and ChatGPT, follow up in the chat with one change at a time.
8. **Finish lightly and label honestly.** Add fine, shadow-weighted grain, a gentle vignette and restrained colour. Be careful with AI upscaling. Mark every AI image as an illustration or visualisation and keep the C2PA/SynthID metadata.

---

## 4. Vocabulary cheat sheet

**Camera and lens** (from the BFL camera cheat sheet, plus common practice)
- **Focal length:** 24mm wide for rooms (can stretch the edges, so keep verticals straight); 35mm natural; 50mm neutral; 85–100mm slight compression; 100mm macro for close-ups.
- **Aperture:** f/1.4–f/2.8 gives a shallow depth of field; f/8–f/11 keeps a flat surface sharp across the frame (texture macros); f/8–f/16 keeps everything sharp (interiors).
- **ISO:** 100 is clean; ISO 1600–3200 is grainy, for a film look.
- **Bodies and film:** "Fujifilm GFX 100S", "Hasselblad X2D", "Sony A7R V", "Canon EOS R5", "shot on Kodak Portra 400, natural grain". A film stock is a good way to get softer, less digital colour.

**Light**
- **Raking light:** a hard light source almost parallel to the surface. It makes every pore, joint and trowel mark cast a tiny shadow, which is the best choice for showing texture.
- **North-window daylight:** soft, cool, even daylight. Good for calm, premium interiors.
- **Softbox:** a large, diffused studio source with soft shadow edges. Good for product-style macros.
- **Overcast:** flat, shadow-free. Good for terraces and outdoor stone.
- **Golden hour:** warm, low, long shadows. Good for terraces and pool decks.
- **Practical lights:** visible lamps in the scene. Good for evening interiors.

**Texture and material words**
- Stone: open pores, small pits, some pits filled with matching resin, slight fossil veining, honed (matte) or tumbled (soft rounded edges), faint crystalline sparkle.
- Wood: growth rings, medullary rays (the small flecks in oak), brushed texture where the soft grain is lower, matte lacquer or oil, slight shade variation from board to board, a hairline gap at the micro-bevel.
- Porcelain: rectified (machine-cut) edges, a thin even joint 1.5–2 mm wide, a joint surface slightly below the tile face, a matte stone-look print with **no** repeating motif.
- Plaster: faint trowel arcs, cloudy tonal variation, a soft satin sheen at some angles, hairline cracks, slight waviness of a hand-applied surface.
- Water: caustic light patterns (bright moving lines), refraction that shifts tile edges under water, small ripples, a waterline with a thin wet band.

---

## 5. Fixing the earlier Nano Banana style suffix

Earlier suffix: \`100mm macro, f/8, raking light, anthracite #242528 background, editorial, photorealistic, 3:2\`

| Part | Verdict | Better |
|---|---|---|
| 100mm macro, f/8 | Good. Keeps a flat surface sharp | Keep it, and add the body: "shot on Fujifilm GFX 100S with a 100mm macro lens, f/8, ISO 100, tripod" |
| raking light | Good, but no direction | "a single hard light from the upper left, almost parallel to the surface, so pores and grain cast tiny shadows" |
| anthracite #242528 background | Fine for studio sample shots. Hex works in Flux when tied to an object; in the others it's a hint, so check the result | "on a seamless matte anthracite (#242528) backdrop" |
| editorial | Vague. Can pull toward glossy magazine retouching | "interior-architecture photograph for a renovation company's website" (says the purpose, which Google recommends) |
| photorealistic | Can backfire. It's a style word, not a camera description | Leave it out, or replace it with camera and film details: "subtle film grain, natural colour balance" |
| 3:2 | Good | Keep it. In Nano Banana/Flux it's also a setting, so set it there too |

**Improved shared suffix for studio macros**
\`Shot on Fujifilm GFX 100S, 100mm macro lens, f/8, ISO 100, tripod. A single hard light from the upper left, almost parallel to the surface, so pores, joints and grain cast tiny shadows. Seamless matte anthracite (#242528) backdrop. Subtle fine film grain, natural colour balance, muted saturation. Interior-architecture photograph for a renovation company's website. 3:2.\`

---

## 6. Prompt templates (copy-paste)

Each template has:
- **Prompt:** works as-is in Nano Banana, ChatGPT and Flux, all phrased positively.
- **Midjourney line:** the same idea as one Midjourney prompt, ending in parameters.
- **Optional negative:** for ChatGPT (a "No …" sentence) and Midjourney (\`--no\`). For Flux and Nano Banana, the positive equivalent is already in the prompt.

**Material accuracy:** the myMEO "Travertine" panels are **PVC + limestone powder, not real stone** (datasheet, see materials-research.md). Templates 1–2 are for **real natural travertine**. If an image shows a myMEO panel, don't caption it as natural stone. Where possible, attach a real close-up from \`files/macro-refs/\` as a reference image so the texture and colour match the actual product.

---

### T1. Natural travertine, macro

**Prompt**
> Close-up photograph of a honed natural travertine slab in warm beige and light walnut tones. The surface shows open pores and small irregular pits, some filled flush with matching resin, faint horizontal banding from the stone layers, and a few tiny natural chips along one pit edge. The surface is matte and mineral: light sinks into the pores instead of reflecting off them. Shot on Fujifilm GFX 100S, 100mm macro lens, f/8, ISO 100, tripod. A single hard light from the upper left, almost parallel to the surface, so every pore casts a tiny shadow. Seamless matte anthracite (#242528) backdrop. Subtle fine film grain, natural colour balance, muted saturation. 3:2.

**Midjourney**
> close-up photograph of a honed natural travertine slab, warm beige and light walnut, open pores and small irregular pits, some pits filled flush with matching resin, faint horizontal banding, matte mineral surface, single hard light from upper left almost parallel to the surface, seamless matte anthracite #242528 backdrop, shot on Fujifilm GFX 100S 100mm macro f/8 ISO 100, subtle film grain --ar 3:2 --raw --s 50 --no text, watermark, glossy, plastic

**Optional negative (ChatGPT):** No gloss, no plastic sheen, no repeating pore pattern, no text or watermark.

---

### T2. Travertine feature wall in a bathroom

**Prompt**
> Interior photograph of a calm, high-end bathroom in a renovated Bratislava apartment. One wall is clad floor to ceiling in large honed natural travertine slabs with open pores, some filled with matching resin, and faint horizontal banding. Below it, a floating vanity in dark smoked oak with a stone basin, and a frameless mirror. The floor is large-format matte limestone-look porcelain. The slabs meet with thin, straight, continuous joints. Soft north-facing daylight from a tall window on the left, gentle shadows, neutral-warm colour. A small brass wall light is switched off. Shot on Sony A7R V, 24mm tilt-shift lens, f/8, ISO 200, camera at chest height, vertical lines straight. The room is empty. Subtle film grain, natural colour balance. 3:2.

**Midjourney**
> interior photograph of a calm high-end bathroom, one wall floor to ceiling in honed natural travertine slabs with open pores and resin-filled pits, faint horizontal banding, thin straight continuous joints, floating smoked-oak vanity with stone basin, frameless mirror, large-format matte limestone-look porcelain floor, soft north-facing daylight from a tall window on the left, empty room, Sony A7R V 24mm tilt-shift f/8, subtle film grain --ar 3:2 --raw --s 50 --no people, text, watermark

**Optional negative (ChatGPT):** No people, no glossy mirror glare, no bent or wavy slab joints, no text.

**Note:** travertine in wet areas needs impregnation. Don't show it inside a shower.

---

### T3. Oak herringbone parquet with raking light

**Prompt**
> Low-angle photograph along an oak herringbone parquet floor, boards about 130 × 725 mm, brushed with a matte lacquer and a fine 4-sided micro-bevel. Every board has its own grain: growth rings, small medullary-ray flecks, slight shade differences from board to board from pale honey to warm caramel. The herringbone points are crisp and meet cleanly. Late-afternoon sun comes through a window on the left, low and almost parallel to the floor, casting long thin shadows in the brushed grain and along the micro-bevels. A plain cream wall meets the floor in the far background with a thin shadow-gap skirting. Shot on Fujifilm GFX 100S, 45mm lens, f/11, ISO 100, camera 30 cm above the floor. Subtle film grain, natural colour balance, warm but not orange. 3:2.

**Midjourney**
> low-angle photograph along an oak herringbone parquet floor, 130x725 mm boards, brushed matte lacquer, fine micro-bevel, each board with its own grain and shade from pale honey to warm caramel, crisp herringbone points, late-afternoon sun from a window on the left low and almost parallel to the floor, long thin shadows in the grain, plain cream wall in the far background, Fujifilm GFX 100S 45mm f/11, subtle film grain --ar 3:2 --raw --s 50 --no text, watermark, repeating pattern

**Optional negative (ChatGPT):** No cloned or repeating boards, no orange colour cast, no glossy wet-look finish, no text.

**Reference:** Barlinek OnlyWood Dub Caramel Herringbone 130 (130 × 725 × 14 mm, brushed, matte UV lacquer, 4-sided micro-bevel).

---

### T4. Large-format porcelain tile joint (edge detail)

**Prompt**
> Macro photograph of the joint between two large-format rectified porcelain tiles, 120 × 60 cm, in a matte warm-grey stone look. The joint is a thin, even 2 mm line of mid-grey epoxy grout, filled flush to just below the tile surface, with a fine sandy texture. The tile edges are crisp and straight, with a tiny factory micro-chamfer. The tile surface has a subtle mineral texture with faint cloudy veining that differs between the two tiles. Shot on Fujifilm GFX 100S, 100mm macro lens, f/11, ISO 100, camera perpendicular to the surface. A single hard light from the left, almost parallel to the surface, so the joint reads as a shallow groove with a thin shadow. Subtle film grain, natural colour balance. 3:2.

**Midjourney**
> macro photograph of the joint between two large-format rectified porcelain tiles 120x60 cm, matte warm-grey stone look, thin even 2 mm mid-grey epoxy grout joint slightly below the tile surface, fine sandy grout texture, crisp straight tile edges with tiny micro-chamfer, subtle mineral texture differing between the tiles, single hard light from the left almost parallel to the surface, Fujifilm GFX 100S 100mm macro f/11, subtle film grain --ar 3:2 --raw --s 50 --no text, watermark, wavy lines

**Optional negative (ChatGPT):** No wavy or broken grout lines, no identical veining on both tiles, no glossy reflection, no text.

---

### T5. Venetian / lime plaster wall with trowel marks

**Prompt**
> Close-up photograph of a hand-applied Venetian lime plaster wall in a warm greige tone. Faint overlapping trowel arcs and strokes are visible, with cloudy tonal variation from lighter to slightly deeper patches, a soft satin sheen where the surface was burnished, and one hairline crack. The surface is subtly uneven, as handmade plaster is. Soft daylight from a window on the right falls across the wall at a shallow angle, so the trowel strokes catch light and cast faint shadows. Shot on Sony A7R V, 90mm macro lens, f/8, ISO 100. Subtle film grain, natural colour balance, muted saturation. 3:2.

**Midjourney**
> close-up photograph of hand-applied Venetian lime plaster wall, warm greige, faint overlapping trowel arcs and strokes, cloudy tonal variation, soft satin sheen on burnished areas, one hairline crack, subtly uneven handmade surface, soft daylight from a window on the right at a shallow angle, Sony A7R V 90mm macro f/8, subtle film grain --ar 3:2 --raw --s 50 --no text, watermark, marble veins

**Optional negative (ChatGPT):** No marble-like veins, no perfectly uniform colour, no glossy plastic finish, no text.

---

### T6. Pool water with caustics over glass mosaic

**Prompt**
> Photograph looking down into a clear swimming pool lined with small 20 × 20 mm glass mosaic tiles in mixed turquoise, teal and pale aqua, with thin 2 mm grout lines in a straight grid. Bright sunlight from above makes moving caustic light patterns, thin bright wavy lines, dance across the mosaic. Refraction slightly bends and shifts the tile lines under the water. Small gentle ripples on the surface, a few tiny air bubbles clinging to the tiles. The water is clear with a natural blue-green tint, not neon. Shot on Canon EOS R5, 35mm lens, f/5.6, ISO 100, polarising filter reducing surface glare. Natural colour balance, subtle film grain. 3:2.

**Midjourney**
> photograph looking down into a clear swimming pool lined with 20x20 mm glass mosaic tiles in mixed turquoise teal and pale aqua, thin 2 mm grout lines in a straight grid, bright sunlight from above, moving caustic light patterns of thin bright wavy lines across the mosaic, refraction slightly shifting tile lines under water, gentle ripples, a few tiny air bubbles on the tiles, natural blue-green water, Canon EOS R5 35mm f/5.6 polariser, subtle film grain --ar 3:2 --raw --s 50 --no text, watermark, neon

**Optional negative (ChatGPT):** No neon or oversaturated turquoise, no wavy grid lines, no text.

**Variant (PVC liner):** replace the mosaic sentence with *"a reinforced PVC pool liner in a plain sand tone with a subtle fine texture and welded seams running straight along the floor"*. AI tends to invent mosaic grids on liners, so check.

---

### T7. Walk-in shower with a linear drain

**Prompt**
> Interior photograph of a walk-in shower in a renovated apartment bathroom. The walls are large-format matte porcelain slabs, 120 × 260 cm, in a warm light-grey stone look with faint veining. The floor is the same porcelain in a smaller format, sloping gently toward a slim brushed stainless-steel linear drain set along the glass wall. A single frameless clear glass panel with a slim anthracite-coloured profile. A recessed niche holds two plain bottles. Thin, straight, even grout joints. Soft daylight from a frosted window, plus a warm recessed ceiling light. A few water droplets on the glass and a thin wet sheen on the floor near the drain. Shot on Sony A7R V, 24mm tilt-shift lens, f/8, ISO 200, vertical lines straight. Empty, clean, uncluttered. Subtle film grain, natural colour balance. 3:2.

**Midjourney**
> interior photograph of a walk-in shower, walls in large-format matte porcelain slabs 120x260 cm warm light-grey stone look with faint veining, porcelain floor sloping gently to a slim brushed stainless linear drain along the glass wall, single frameless clear glass panel with slim anthracite profile, recessed niche with two plain bottles, thin straight even grout joints, soft daylight from a frosted window and a warm recessed ceiling light, a few water droplets on the glass, empty and clean, Sony A7R V 24mm tilt-shift f/8, subtle film grain --ar 3:2 --raw --s 50 --no people, text, watermark

**Optional negative (ChatGPT):** No people, no warped glass reflections, no duplicated fixtures, no text.

**Accuracy:** the shower floor slopes about 2 % (20 mm/m) toward a linear drain. The slope is barely visible in a photo, so don't exaggerate it.

---

### T8. Finished-room wide shot (living room)

**Prompt**
> Wide interior-architecture photograph of a finished living room in a renovated Bratislava apartment. Oak herringbone parquet floor, walls in warm off-white lime paint with one wall in fine Venetian plaster in a cream tone, a low oak media cabinet, a linen sofa in oatmeal, a wool rug. Tall windows on the left with sheer linen curtains, soft late-afternoon daylight falling across the floor and showing the parquet grain. A brass floor lamp is switched on in the corner as a practical warm light. Restrained palette of cream, oak, oatmeal and anthracite. Shot on Canon EOS R5, 24mm tilt-shift lens, f/8, ISO 200, camera at chest height, vertical lines straight, framing slightly off-centre. The room is empty of people and lived-in but tidy: one open book on the sofa, a ceramic bowl on the cabinet. Subtle film grain, natural colour balance. 3:2.

**Midjourney**
> wide interior-architecture photograph of a finished living room in a renovated Bratislava apartment, oak herringbone parquet, warm off-white lime-painted walls, one wall in cream Venetian plaster, low oak media cabinet, oatmeal linen sofa, wool rug, tall windows on the left with sheer linen curtains, soft late-afternoon daylight across the floor showing the parquet grain, brass floor lamp switched on in the corner, restrained cream oak oatmeal anthracite palette, empty of people, lived-in but tidy, Canon EOS R5 24mm tilt-shift f/8, subtle film grain --ar 3:2 --raw --s 50 --no people, text, watermark

**Optional negative (ChatGPT):** No people, no perfect symmetry, no HDR look, no impossible windows or furniture, no text.

---

### T9. Terrace with ipe decking

**Prompt**
> Photograph of a garden terrace of a family house, decked with ipe hardwood boards in deep olive-brown with fine straight grain, thin even gaps between boards, each board a slightly different shade, a natural matte oiled finish with a soft sheen. A rendered cream house wall and a large sliding glass door on the left, a simple teak bench, a potted olive tree. Soft overcast daylight gives even light with gentle shadows that show the board grain. A few dry leaves in one corner. Shot on Sony A7R V, 35mm lens, f/8, ISO 100, camera at standing height, slightly off-centre. Natural colour balance, subtle film grain. 3:2.

**Midjourney**
> photograph of a garden terrace decked with ipe hardwood boards, deep olive-brown, fine straight grain, thin even gaps between boards, each board a slightly different shade, matte oiled finish with soft sheen, rendered cream house wall and large sliding glass door on the left, simple teak bench, potted olive tree, soft overcast daylight, gentle shadows showing the grain, a few dry leaves in one corner, Sony A7R V 35mm f/8 --ar 3:2 --raw --s 50 --no people, text, watermark

**Optional negative (ChatGPT):** No people, no repeating identical board grain, no orange-red oversaturation, no text.

---

### T10. Terrace with 20 mm porcelain paving (golden hour)

**Prompt**
> Photograph of a modern terrace paved with large 20 mm outdoor porcelain pavers, 60 × 120 cm, in a matte warm limestone look with subtle natural variation between slabs and thin straight joints about 3 mm wide. The terrace meets a small lawn with a clean aluminium edge. A rendered anthracite garden wall runs along the back, with a low concrete bench and an outdoor dining table in oiled wood. Low golden-hour sun from the right, warm light raking across the paving so the slight surface texture and the joints cast fine shadows, long soft shadows from the bench. Shot on Canon EOS R5, 35mm lens, f/8, ISO 100. Natural colour balance, warm but not orange, subtle film grain. 3:2.

**Midjourney**
> photograph of a modern terrace paved with large 20 mm outdoor porcelain pavers 60x120 cm, matte warm limestone look, subtle variation between slabs, thin straight joints about 3 mm, clean aluminium edge to a small lawn, rendered anthracite garden wall along the back, low concrete bench, oiled-wood outdoor dining table, low golden-hour sun from the right raking across the paving, fine shadows in the joints, Canon EOS R5 35mm f/8, natural colour balance --ar 3:2 --raw --s 50 --no people, text, watermark

**Optional negative (ChatGPT):** No people, no wavy joints, no identical slab pattern, no oversaturated orange sunset, no text.

---

## 7. Checking outputs for the "AI sheen" (at 100 % zoom)

- **Surfaces:** are pores and grain visible, or is everything smoothed? Plastic-looking stone or wood fails.
- **Lines:** are grout lines, slab edges, deck boards and drain edges straight and continuous? Do they meet at corners?
- **Repetition:** are there cloned boards, repeated veins or a tiled pattern?
- **Light:** is there one main light direction, with shadows agreeing? Watch for several soft shadows going different ways.
- **Colour:** is it muted and natural, or HDR-like and oversaturated? Are the highlights clipped?
- **Composition:** is it dead-centre and perfectly symmetrical? A slightly off-centre camera looks more like a real photo.
- **Edges and depth:** is there a cut-out halo between sharp and blurred areas? Does the blur fall off gradually?
- **Details:** reflections in glass and mirrors, duplicated fixtures, garbled text. Crop or regenerate.
- **Material truth:** does the texture match the real product (compare with \`files/macro-refs/\`)? An AI "travertine" that is really a PVC panel must not be sold as stone.

---

## 8. Post-processing checklist

1. **Pick at 100 % zoom** using the checks above. Fix problems by regenerating or editing, not by heavy retouching.
2. **Crop to one ratio per use.** 3:2 for gallery cards, 16:9 or 21:9 for hero banners, 4:5 for mobile. Straighten verticals in room shots.
3. **Colour:** set a neutral white balance, keep saturation restrained, and use a gentle S-curve. Keep the brand colours (anthracite #242528, cream, gold #F4C34D) for the page design, not painted into the photo.
4. **Match the set.** Put the AI images and Roman's real photos side by side and match warmth, contrast and brightness so the gallery looks like one shoot. The photo-test pipeline (colour normalisation + 3:2 crop) can be the reference.
5. **Grain:** add fine grain that follows brightness, with more in the shadows and almost none in the highlights, plus a little colour noise. An even grain overlay looks like a filter.
6. **Lens character, very lightly:** a slight vignette and tiny chromatic fringing at high-contrast edges. Too much looks fake.
7. **Sharpening:** light output sharpening for the web size only. Sharpening can't create missing texture and makes plastic surfaces look worse.
8. **Upscaling cautions:** AI upscalers can invent pores, grain or grout lines, or repaint the texture. Use the tool's own upscaler where it stays faithful (Midjourney V9's 4K upscaler says it stays "more faithful to your original image"), or generate at a higher native size. Compare before and after at 100 %.
9. **Export for the web:** AVIF or WebP with a JPEG fallback, in the sizes the layout needs, with lazy loading below the fold. Google Search supports AVIF and WebP.
10. **Metadata:** keep C2PA Content Credentials and SynthID where the generator adds them. Don't strip them to hide the AI origin.
11. **Label it** (see section 9) and write honest alt text, e.g. *"Ilustračná vizualizácia: travertínová stena v kúpeľni"*.

---

## 9. Honest labelling

- **Rule for the site:** every AI image gets a visible caption or small badge such as **"Ilustračná vizualizácia"** / **"Illustrative visualisation"**. AI images never appear inside "Naše realizácie" (our completed jobs) or anywhere they could be read as Roman's work. Real jobs use Roman's own photos only.
- **Why:** it fits the brand's "quality and honesty, not cheap and quick" positioning. It also matters legally. EU AI Act **Article 50** transparency obligations apply **from 2 August 2026**. Article 50(4) says deployers of AI systems that generate image content that is a *deep fake* (AI content that "resembles existing persons, objects, places, entities or events and would falsely appear to a person to be authentic or truthful") must disclose that it was artificially generated. Article 50(5) says the disclosure must be clear and given at the latest at first exposure. A photoreal AI bathroom shown as a finished SPEKTRUM BAU job is exactly the risky case. This is general guidance, not legal advice.
- **Provenance marks:** Google says all Gemini-generated images include a SynthID watermark. OpenAI adds C2PA Content Credentials and SynthID to its images. Keep these in the files.

---

## 10. Sources (fetched 10 Dec 2026)

**Official tool docs**
- Google, Gemini API image generation guide (photoreal template, best practices incl. "semantic negative prompts", SynthID, Nano Banana models): https://ai.google.dev/gemini-api/docs/image-generation
- Google, Imagen page (says Imagen is shut down, migrate to Nano Banana): https://ai.google.dev/gemini-api/docs/imagen-prompt-guide
- OpenAI, Image prompting guide (describe subject, framing, light, texture; "No glamorization, no heavy retouching"): https://developers.openai.com/api/docs/guides/image-prompting
- OpenAI, Advancing content provenance (C2PA, SynthID): https://openai.com/index/advancing-content-provenance/
- Midjourney, Raw: https://docs.midjourney.com/hc/en-us/articles/32634113811853-Raw
- Midjourney, No (\`--no\`): https://docs.midjourney.com/hc/en-us/articles/32173351982093-Negative-Prompting-and-Weights
- Midjourney, Stylize: https://docs.midjourney.com/hc/en-us/articles/32196176868109-Stylize
- Midjourney, Parameter List: https://docs.midjourney.com/hc/en-us/articles/32859204029709-Parameter-List
- Midjourney, Version (V9 default since 9 Dec 2026, 4K upscaler): https://docs.midjourney.com/hc/en-us/articles/32199405667853-Version
- Black Forest Labs, Technical Parameters (no negative prompts, replacement strategy): https://docs.bfl.ml/guides/prompting_unified_technical.md
- Black Forest Labs, Style, Aesthetics & Text (camera/film stock instead of "professional photo", hex colours, lighting): https://docs.bfl.ml/guides/prompting_unified_style.md
- Black Forest Labs, Prompting Basics (only what's visible, no "beautiful/masterpiece"): https://docs.bfl.ml/guides/prompting_unified_basics.md
- Black Forest Labs, Prompt Reference (camera, lens, lighting cheat sheets): https://docs.bfl.ml/guides/prompting_unified_reference.md
- Black Forest Labs, FLUX1.1 [pro] Ultra Raw mode: https://docs.bfl.ml/flux_models/flux_1_1_pro_ultra_raw.md

**Reputable / other guides and rules**
- Imagera, "Make AI Images Look Real: Fix 6 Camera Tells" (quality adjectives like "8K"/"hyperrealistic" backfire; shadow-weighted grain; single light source): https://imagera.ai/blog/make-ai-images-look-real-2026
- Miraflow, "How to Make AI Images Look Like Real Photos: 10 Prompt Tricks" (avoid "perfect/flawless", symmetry, generic lighting): https://miraflow.ai/blog/how-to-make-ai-images-look-like-real-photos-prompt-tricks
- arXiv 2406.08651, guide to distinguishing AI images from photographs (artifact categories): https://arxiv.org/abs/2406.08651
- EU AI Act Article 50 (transparency; deep-fake disclosure; applies from 2 Aug 2026): https://artificialintelligenceact.eu/article/50/
- European Commission, Code of Practice on Transparency of AI-generated Content: https://digital-strategy.ec.europa.eu/en/policies/code-practice-ai-generated-content
- Google DeepMind, SynthID: https://deepmind.google/technologies/synthid/
- Google Search Central, image SEO (AVIF/WebP supported, alt text): https://developers.google.com/search/docs/appearance/google-images
- MDN, image file types (AVIF/WebP compression, fallbacks): https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Image_types

*Internal context: /workspace/spektrumbau/materials-research.md (myMEO = PVC + CaCO₃; Barlinek herringbone specs; 2 % shower slope; glass mosaic 20×20 mm; terrace materials) and /workspace/spektrumbau/files/macro-refs/ (real reference close-ups).*
