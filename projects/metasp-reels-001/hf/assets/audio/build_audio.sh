#!/usr/bin/env bash
# Rebuild soundtrack.wav from licensed sources (raw files are never committed — Mixkit licence forbids redistribution).
set -euo pipefail
cd "$(dirname "$0")"
python3 fetch.py
python3 mix.py
ffmpeg -v error -y -i soundtrack_raw.wav \
  -af "lowpass=f=18000:poles=2,aresample=192000,alimiter=limit=0.708:attack=1:release=60:level=false,aresample=48000:resampler=soxr" \
  -c:a pcm_s24le soundtrack.wav
ffmpeg -hide_banner -nostats -i soundtrack.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
