#!/usr/bin/env python3
"""
SPEKTRUM BAU photo pipeline (test batch):
  1. aspect-ratio crop  (3:2 landscape, 4:5 for strongly portrait shots)
  2. AI upscale         (Real-ESRGAN x4plus via realesrgan-ncnn-vulkan on CPU/llvmpipe,
                         then area-downscale to long edge 2400)
  3. colour normalise   (partial gray-world/white-patch WB, gentle L levels, gamma toward
                         the set's median L, mild CLAHE on L)
  4. outputs            NN_before.jpg (same crop, Lanczos to same size), NN_after.jpg,
                        NN_compare.jpg (before left, after right)

Usage:
  python process.py crop      # writes WORK/crop_NN.png
  bash WORK/run_upscale.sh .. # AI upscale -> WORK/up_NN.png (slow on CPU)
  python process.py finish    # normalise + resize + comparisons
  python process.py all       # crop + upscale + finish in one go
Needs: opencv-python-headless, numpy, pillow (venv at WORK/.venv).
"""
import json, os, subprocess, sys, time
import cv2
import numpy as np
from PIL import Image, ImageOps, ImageDraw, ImageFont

BASE = "/workspace/spektrumbau"
SRC = f"{BASE}/files/whatsapp-2026-12"
OUT = f"{BASE}/files/photo-test"
WORK = f"{BASE}/photo-test-work"
UPSCALER = f"{WORK}/realesrgan-ncnn-vulkan"
MODEL = "realesrgan-x4plus"
LONG_EDGE = 2400

# nn, source file, crop ratio (w,h), crop bias along the cropped axis (0=top/left, 0.5=centre, 1=bottom/right)
PHOTOS = [
    ("01", "2026-12-01_1631_parquet-stairs-photo-01.jpeg", (3, 2), 0.5),
    ("02", "2026-12-01_1631_parquet-stairs-photo-03.jpeg", (4, 5), 0.5),
    ("03", "2026-12-02_1541_pool-terrace-photo-02.jpeg",   (3, 2), 0.6),
    ("04", "2026-12-01_1631_parquet-stairs-photo-20.jpeg", (3, 2), 0.6),
]

# Colour settings (kept deliberately gentle)
WB_STRENGTH = 0.15        # fraction of the estimated cast that is removed
WB_MAX_GAIN = 1.12        # clamp per-channel gain
LEVELS_STRENGTH = 0.08    # blend of identity L with a full 0.5-99.5 percentile stretch
EXPOSURE_STRENGTH = 0.0    # how far the median L moves toward the set median (via gamma)
GAMMA_RANGE = (0.9, 1.12) # clamp for that gamma
CLAHE_CLIP = 1.2          # OpenCV CLAHE clip limit on L (tile 8x8)
CLAHE_BLEND = 0.1         # blend CLAHE result with un-CLAHE'd L
SHARPEN_AMOUNT = 0.0      # unsharp off: the AI output is already crisp
KEEP_ORIGINAL_CHROMA = True  # restore original a/b (LAB) after normalisation


def load(path):
    return ImageOps.exif_transpose(Image.open(path)).convert("RGB")


def crop_box(w, h, rw, rh, bias):
    if w / h > rw / rh:
        cw = round(h * rw / rh)
        x = round((w - cw) * bias)
        return (x, 0, x + cw, h)
    ch = round(w * rh / rw)
    y = round((h - ch) * bias)
    return (0, y, w, y + ch)


def do_crop():
    os.makedirs(WORK, exist_ok=True)
    manifest = []
    for nn, f, ratio, bias in PHOTOS:
        im = load(f"{SRC}/{f}")
        box = crop_box(*im.size, *ratio, bias)
        im.crop(box).save(f"{WORK}/crop_{nn}.png")
        manifest.append(dict(nn=nn, source=f, source_size=im.size, ratio=f"{ratio[0]}:{ratio[1]}", crop_box=box))
    json.dump(manifest, open(f"{WORK}/manifest.json", "w"), indent=1)


def do_upscale():
    for nn, *_ in PHOTOS:
        t = time.time()
        subprocess.run([UPSCALER, "-i", f"{WORK}/crop_{nn}.png", "-o", f"{WORK}/up_{nn}.png",
                        "-n", MODEL, "-j", "2:4:2"], check=True, cwd=WORK,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        with open(f"{WORK}/timings.txt", "a") as fh:
            fh.write(f"{nn} upscale_seconds={time.time()-t:.0f}\n")


def target_size(w, h):
    s = LONG_EDGE / max(w, h)
    return (round(w * s), round(h * s))


# ---------- colour ----------
def estimate_wb_gains(rgb):
    """Blend of gray-world and white-patch (95th percentile) on a downscaled copy."""
    small = cv2.resize(rgb, (400, int(400 * rgb.shape[0] / rgb.shape[1])), interpolation=cv2.INTER_AREA)
    px = small.reshape(-1, 3)
    means = px.mean(0)
    gw = means.mean() / means
    p95 = np.percentile(px, 95, axis=0)
    wp = p95.mean() / p95
    g = np.sqrt(gw * wp)
    g = g / g[1]  # keep green fixed -> preserve brightness
    g = 1 + WB_STRENGTH * (g - 1)
    return np.clip(g, 1 / WB_MAX_GAIN, WB_MAX_GAIN).astype(np.float32)


def median_L(rgb):
    return float(np.percentile(cv2.cvtColor(rgb.astype(np.float32), cv2.COLOR_RGB2LAB)[..., 0], 50))


def normalise(rgb_u8, gains, tgt_median):
    rgb = np.clip(rgb_u8.astype(np.float32) / 255.0 * gains, 0, 1)
    lab = cv2.cvtColor(rgb, cv2.COLOR_RGB2LAB)
    L = lab[..., 0]
    lo, hi = np.percentile(L, 0.5), np.percentile(L, 99.5)
    stretched = np.clip((L - lo) / max(hi - lo, 1e-3), 0, 1) * 100.0
    Ln = (1 - LEVELS_STRENGTH) * L + LEVELS_STRENGTH * stretched
    med = float(np.percentile(Ln, 50))
    t = med + EXPOSURE_STRENGTH * (tgt_median - med)
    gamma = float(np.clip(np.log(t / 100) / np.log(med / 100), *GAMMA_RANGE))
    Ln = (np.clip(Ln / 100, 0, 1) ** gamma * 100).astype(np.float32)
    clahe = cv2.createCLAHE(clipLimit=CLAHE_CLIP, tileGridSize=(8, 8))
    Lc = clahe.apply(np.round(Ln * 2.55).astype(np.uint8)).astype(np.float32) / 2.55
    lab[..., 0] = (1 - CLAHE_BLEND) * Ln + CLAHE_BLEND * Lc
    out = np.clip(cv2.cvtColor(lab, cv2.COLOR_LAB2RGB), 0, 1)
    if SHARPEN_AMOUNT > 0:
        blur = cv2.GaussianBlur(out, (0, 0), 1.2)
        out = np.clip(out + SHARPEN_AMOUNT * (out - blur), 0, 1)
    return (out * 255 + 0.5).astype(np.uint8), gamma


def font(size):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def compare(before, after, label_l, label_r, width=2000):
    gap, bar = 12, 64
    half = (width - gap) // 2
    h = round(half * before.height / before.width)
    b = before.resize((half, h), Image.LANCZOS)
    a = after.resize((half, h), Image.LANCZOS)
    c = Image.new("RGB", (width, h + bar), "white")
    c.paste(b, (0, bar)); c.paste(a, (half + gap, bar))
    d = ImageDraw.Draw(c)
    f = font(26 if before.height > before.width else 32)
    d.text((16, 14), label_l, fill="black", font=f)
    d.text((half + gap + 16, 14), label_r, fill="black", font=f)
    return c


def do_finish():
    os.makedirs(OUT, exist_ok=True)
    manifest = json.load(open(f"{WORK}/manifest.json"))
    ups, gains_all, meds = {}, {}, {}
    manifest = [m for m in manifest if os.path.exists(f"{WORK}/up_{m['nn']}.png")]
    for m in manifest:
        nn = m["nn"]
        up = np.asarray(load(f"{WORK}/up_{nn}.png"))
        ups[nn] = up
        f32 = up.astype(np.float32) / 255
        gains_all[nn] = estimate_wb_gains(f32)
        meds[nn] = median_L(f32)
    tgt = float(np.median(list(meds.values())))
    stats = {"target_median_L": round(tgt, 1), "images": {}}
    for m in manifest:
        nn = m["nn"]
        up = ups[nn]
        h4, w4 = up.shape[:2]
        tw, th = target_size(w4, h4)
        up_small = cv2.resize(up, (tw, th), interpolation=cv2.INTER_AREA)
        after, gamma = normalise(up_small, gains_all[nn], tgt)
        crop = load(f"{WORK}/crop_{nn}.png")
        before = crop.resize((tw, th), Image.LANCZOS)
        if KEEP_ORIGINAL_CHROMA:
            # Real-ESRGAN slightly desaturates warm wood; take a/b back from the original
            la = cv2.cvtColor(after.astype(np.float32) / 255, cv2.COLOR_RGB2LAB)
            lb = cv2.cvtColor(np.asarray(before).astype(np.float32) / 255, cv2.COLOR_RGB2LAB)
            la[..., 1] = lb[..., 1]; la[..., 2] = lb[..., 2]
            after = (np.clip(cv2.cvtColor(la, cv2.COLOR_LAB2RGB), 0, 1) * 255 + 0.5).astype(np.uint8)
        before.save(f"{OUT}/{nn}_before.jpg", quality=92, subsampling=0)
        Image.fromarray(after).save(f"{OUT}/{nn}_after.jpg", quality=92, subsampling=0)
        cmp = compare(before, Image.fromarray(after),
                      f"{nn} BEFORE (original crop, Lanczos)",
                      f"{nn} AFTER (Real-ESRGAN x4plus + colour, {m['ratio']})")
        cmp.save(f"{OUT}/{nn}_compare.png")
        stats["images"][nn] = dict(source=m["source"], output_size=[tw, th],
                                   wb_gains=[round(float(x), 3) for x in gains_all[nn]],
                                   median_L_before=round(meds[nn], 1),
                                   median_L_after=round(median_L(after.astype(np.float32) / 255), 1),
                                   gamma=round(gamma, 3))
    json.dump(stats, open(f"{WORK}/colour_stats.json", "w"), indent=1)
    print(json.dumps(stats, indent=1))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "all"
    if cmd in ("crop", "all"):
        do_crop()
    if cmd in ("upscale", "all"):
        do_upscale()
    if cmd in ("finish", "all"):
        do_finish()
