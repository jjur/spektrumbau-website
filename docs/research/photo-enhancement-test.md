# Photo enhancement test (10 Dec 2026)

Test of AI upscaling plus gentle colour normalisation on 4 of Roman's WhatsApp job photos. Comparisons and scripts: [`research-exports/photo-test/`](../../research-exports/photo-test/).

## Tool and settings
- **Real-ESRGAN** (realesrgan-ncnn-vulkan 20220424) with the realesrgan-x4plus model at 4x, run on CPU through Mesa llvmpipe. The result is then downscaled to a 2400 px long edge with area averaging.
- **Crop first:** 3:2 landscape, or 4:5 for the staircase.
- **Colour (OpenCV):** white balance at strength 0.15 with gains capped at ±12 %, an 8 % levels stretch, very mild CLAHE, no extra sharpening. The original chroma is restored at the end so the oak keeps its warmth. Exposure matching is off because it darkened the wood.

## Results
| # | Photo | Source | Result |
|---|---|---|---|
| 01 | Herringbone parquet | 1600x900 | Crisper, but the grain turns into regular, etched-looking lines |
| 02 | Oak staircase | 900x1600 | Clearest gain: nosings, railing, less JPEG noise |
| 03 | Pool with wooden deck | 2000x1500 | Almost no visible change |
| 04 | Oak floor interior | 1600x1204 | Mild gain |

Each image takes 10–32 min to upscale on the CPU, so a full set of 40–60 photos would take about 8–20 CPU-hours.

## Verdict
Not worth running on the full set. The gain is visible only at 100 % zoom, the parquet picks up artificial grain, and the CPU cost is high. Better fixes are Roman's original camera files instead of the WhatsApp-compressed copies, plus light manual colour correction. Use the AI step, if at all, only on a few hero images, and check the wood grain at 100 % zoom.
