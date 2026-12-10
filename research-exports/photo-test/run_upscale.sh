#!/bin/bash
# usage: run_upscale.sh NN...
cd /workspace/spektrumbau/photo-test-work
for nn in "$@"; do
  s=$(date +%s)
  ./realesrgan-ncnn-vulkan -i crop_${nn}.png -o up_${nn}.png -n realesrgan-x4plus -j 2:4:2 > log_up_${nn}.txt 2>&1
  e=$(date +%s)
  echo "${nn} upscale_seconds=$((e-s))" >> timings.txt
done
