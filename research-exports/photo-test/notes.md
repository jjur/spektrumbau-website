# SPEKTRUM BAU photo pipeline: test batch (4 photos)

## Sources (WhatsApp export, image files only; no .md files opened)
| NN | Source file | Source size | Crop |
|---|---|---|---|
| 01 | whatsapp-2026-12/2026-12-01_1631_parquet-stairs-photo-01.jpeg | 1600x900 | 3:2, centre (x 125-1475) |
| 02 | whatsapp-2026-12/2026-12-01_1631_parquet-stairs-photo-03.jpeg | 900x1600 (portrait) | 4:5, centre (y 238-1363) |
| 03 | whatsapp-2026-12/2026-12-02_1541_pool-terrace-photo-02.jpeg | 2000x1500 | 3:2, bias 0.6 (y 100-1433) |
| 04 | whatsapp-2026-12/2026-12-01_1631_parquet-stairs-photo-20.jpeg | 1600x1204 | 3:2, bias 0.6 (y 82-1149) |

## Outputs (this folder)
- NN_before.jpg: the same crop, plain Lanczos resize to the output size (no AI, no colour change)
- NN_after.jpg: AI upscale + colour normalisation, long edge 2400
- NN_compare.png: side-by-side, before on the left and after on the right, labelled, 2000 px wide
- process.py: reusable pipeline

Output sizes: 01, 03, 04 = 2400x1600 (3:2). 02 = 1920x2400 (4:5).

## Tool
- realesrgan-ncnn-vulkan 20220424 (official Real-ESRGAN release), model **realesrgan-x4plus** (general photo model, not anime), scale 4, threads -j 2:4:2, default tile.
- The box has no GPU. It runs on the CPU through Mesa **llvmpipe** software Vulkan (package mesa-vulkan-drivers; it was missing after the box restart and had to be reinstalled).
- Then an area-average downscale (cv2.INTER_AREA) from 4x to a long edge of 2400 px.
- Colour: OpenCV 5.1 in a venv at /workspace/spektrumbau/photo-test-work/.venv.

## Colour settings (final, deliberately gentle)
- White balance: blend of gray-world and 95th-percentile white-patch, strength 0.15, gain clamped to 1/1.12-1.12.
- Levels: 8 % blend of L toward a 0.5-99.5 percentile stretch.
- Exposure matching toward the set's median L: **off** (0.0). At 0.25 it darkened the parquet and staircase.
- CLAHE on L: clip 1.2, tile 8x8, blend 0.1.
- Extra unsharp mask: off.
- **Keep original chroma: on.** Real-ESRGAN lowered the yellow (LAB b) of the oak by about 1-1.5, and the WB step lowered it further. The final step puts the original a/b channels back, so the wood keeps its warm tone.

## Time per image (CPU, 8 vCPU)
| NN | Cropped input | 4x output | Upscale time |
|---|---|---|---|
| 01 | 1350x900 | 5400x3600 | 596 s (about 10 min) |
| 02 | 900x1125 | 3600x4500 | 590 s (about 10 min) |
| 04 | 1600x1067 | 6400x4268 | 871 s (about 14.5 min) |
| 03 | 2000x1333 | 8000x5332 | 1937 s (about 32 min) |
Cropping, colour and resizing take seconds. A full set of about 40-60 usable photos would take roughly 8-20 CPU-hours.

## Observations
- **Detail:** edges (stair nosings, black railing, radiator grille, hedge) are cleaner and crisper, and JPEG noise and compression speckles are reduced.
- **Wood grain:** on the herringbone parquet (01) the upscaler redraws the grain as fine, regular, parallel lines. At 100 % it looks slightly etched or synthetic. On the oak stairs and floor (02, 04) this is much milder.
- **Colour:** the first colour pass cooled and darkened the oak. With the gentler settings and the original chroma restored, the colour is now very close to the original.
- **Halos:** no obvious halos. The black railing edges are clean.
- **Pool (03):** before and after look almost the same at gallery size. The source was already 2000 px.

## Verdict
The gain is real but small, and it only shows at 100 % zoom. At gallery display sizes the before and after look nearly identical, and the herringbone parquet picks up a slightly artificial grain. On this CPU-only box the cost is 10-32 min per photo. **Not worth running the full set as is.** If more resolution is needed, the better fixes are getting the original camera files from Roman (not WhatsApp-compressed copies) and using light, manual colour correction. If the AI step is kept, use it only on the few hero images, and check the wood grain at 100 %.

## Re-run
    cd /workspace/spektrumbau/photo-test-work
    .venv/bin/python ../files/photo-test/process.py crop
    ./run_upscale.sh 01 02 03 04        # slow on CPU
    .venv/bin/python ../files/photo-test/process.py finish
