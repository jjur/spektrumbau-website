/**
 * Generated grain tile on Canvas 2D (no image request).
 * Produces a small greyscale noise canvas; use it as a CSS background via toDataURL(),
 * or draw it over a canvas scene with globalAlpha.
 */
export function makeGrainTile(size = 128, { monochrome = true, seed = 1 } = {}) {
  const c = document.createElement('canvas');
  c.width = c.height = size;
  const ctx = c.getContext('2d');
  const img = ctx.createImageData(size, size);
  // tiny deterministic PRNG (mulberry32) so the tile is stable between reloads
  let s = seed >>> 0;
  const rnd = () => {
    s = (s + 0x6D2B79F5) >>> 0;
    let t = s;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
  for (let i = 0; i < img.data.length; i += 4) {
    const v = Math.round(rnd() * 255);
    img.data[i] = v;
    img.data[i + 1] = monochrome ? v : Math.round(rnd() * 255);
    img.data[i + 2] = monochrome ? v : Math.round(rnd() * 255);
    img.data[i + 3] = 255;
  }
  ctx.putImageData(img, 0, 0);
  return c;
}

/** Expose the tile as a repeating background through a --grain custom property. */
export function applyGrainBackground(el, size = 128) {
  el.style.setProperty('--grain', 'url(' + makeGrainTile(size).toDataURL('image/png') + ')');
}
