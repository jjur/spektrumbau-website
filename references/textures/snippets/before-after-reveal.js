/**
 * Before/after "scratch to reveal" on Canvas 2D.
 * Markup:
 *   <div class="ba" data-before="before.jpg" data-after="after.jpg">
 *     <img class="ba__after" src="after.jpg" alt="Po rekonštrukcii: …">
 *     <canvas class="ba__canvas" aria-hidden="true"></canvas>
 *     <label class="ba__slider">Odkryť výsledok
 *       <input type="range" min="0" max="100" value="0">
 *     </label>
 *   </div>
 * - "Before" is painted on the canvas; pointer strokes erase it (destination-out) to show "after" underneath.
 * - The <img> underneath is the real, accessible content and the no-JS fallback.
 * - The range input gives keyboard / screen-reader users a slider-style before/after.
 * - Canvas bitmap is capped at DPR 2.
 */
export function initBeforeAfter(root, { brush = 48 } = {}) {
  const canvas = root.querySelector('.ba__canvas');
  const slider = root.querySelector('input[type="range"]');
  const ctx = canvas.getContext('2d');
  const before = new Image();
  before.src = root.dataset.before;
  let dpr = 1, w = 0, h = 0, drawing = false, revealed = 0;
  const strokes = []; // [x, y] in 0..1 so scratches survive resizes

  function cover(img) { // object-fit: cover
    const s = Math.max(w / img.naturalWidth, h / img.naturalHeight);
    const dw = img.naturalWidth * s, dh = img.naturalHeight * s;
    ctx.drawImage(img, (w - dw) / 2, (h - dh) / 2, dw, dh);
  }

  function resize() {
    const nw = root.clientWidth, nh = root.clientHeight;
    if (nw === w && nh === h && canvas.width) return; // ignore no-op observer calls
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    w = root.clientWidth; h = root.clientHeight;
    canvas.width = Math.round(w * dpr); canvas.height = Math.round(h * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    repaint();
  }

  function repaint() {
    if (!before.complete || !before.naturalWidth) return;
    ctx.globalCompositeOperation = 'source-over';
    ctx.clearRect(0, 0, w, h);
    cover(before);
    if (revealed > 0) { // slider-driven wipe from the left
      ctx.globalCompositeOperation = 'destination-out';
      ctx.fillRect(0, 0, w * revealed, h);
      ctx.globalCompositeOperation = 'source-over';
    }
    for (const [sx, sy] of strokes) scratch(sx * w, sy * h);
  }

  function pos(e) {
    const r = canvas.getBoundingClientRect();
    return [e.clientX - r.left, e.clientY - r.top];
  }

  function scratch(x, y) {
    ctx.globalCompositeOperation = 'destination-out';
    const g = ctx.createRadialGradient(x, y, brush * 0.4, x, y, brush);
    g.addColorStop(0, 'rgba(0,0,0,1)');
    g.addColorStop(1, 'rgba(0,0,0,0)'); // soft edge
    ctx.fillStyle = g;
    ctx.beginPath(); ctx.arc(x, y, brush, 0, Math.PI * 2); ctx.fill();
    ctx.globalCompositeOperation = 'source-over';
  }

  canvas.addEventListener('pointerdown', (e) => { drawing = true; try { canvas.setPointerCapture(e.pointerId); } catch {} const p = pos(e); strokes.push([p[0] / w, p[1] / h]); scratch(...p); });
  canvas.addEventListener('pointermove', (e) => { if (drawing) { const p = pos(e); strokes.push([p[0] / w, p[1] / h]); scratch(...p); } });
  canvas.addEventListener('pointerup', () => { drawing = false; });
  canvas.addEventListener('pointercancel', () => { drawing = false; });

  slider?.addEventListener('input', () => { revealed = slider.value / 100; repaint(); });

  before.onload = repaint;
  new ResizeObserver(resize).observe(root);
}
