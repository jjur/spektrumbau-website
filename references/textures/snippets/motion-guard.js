/**
 * Reduced-motion + capability guard for decorative effects (grain animation, WebGL, parallax).
 * Usage:
 *   import { allowMotionEffects, allowWebGL, onVisibility } from './motion-guard.js';
 *   if (allowWebGL()) initRakingLight(card);
 */
const reduceMQ = window.matchMedia('(prefers-reduced-motion: reduce)');

export function prefersReducedMotion() { return reduceMQ.matches; }

export function allowMotionEffects() { return !reduceMQ.matches; }

/** Decorative WebGL only on capable, motion-OK devices. Static <img> otherwise. */
export function allowWebGL() {
  if (reduceMQ.matches) return false;
  const mem = navigator.deviceMemory;            // Chromium only; undefined elsewhere
  if (mem !== undefined && mem <= 2) return false;
  const cores = navigator.hardwareConcurrency;
  if (cores !== undefined && cores <= 2) return false;
  try {
    const c = document.createElement('canvas');
    return !!(c.getContext('webgl2') || c.getContext('webgl'));
  } catch { return false; }
}

/** Call cb(matches) now and whenever the user changes the OS setting. */
export function onReducedMotionChange(cb) {
  cb(reduceMQ.matches);
  reduceMQ.addEventListener('change', (e) => cb(e.matches));
}

/** Run start() when el enters the viewport, stop() when it leaves (pause offscreen loops). */
export function onVisibility(el, start, stop, rootMargin = '200px') {
  const io = new IntersectionObserver((entries) => {
    for (const e of entries) e.isIntersecting ? start() : stop();
  }, { rootMargin });
  io.observe(el);
  return () => io.disconnect();
}

/** Also pause when the tab is hidden. */
export function onPageVisible(start, stop) {
  document.addEventListener('visibilitychange', () => (document.hidden ? stop() : start()));
}
