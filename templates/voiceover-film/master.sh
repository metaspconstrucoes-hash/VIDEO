#!/usr/bin/env bash
# usage: bash master.sh <voice>  -> hf/assets/audio/soundtrack_<voice>.wav (static gain to -14 LUFS pre-limiter, AAC-safe limiter at -3 dBTP)
set -euo pipefail
cd "$(dirname "$0")/hf/assets/audio"; v=$1
li=$(ffmpeg -hide_banner -nostats -i soundtrack_${v}_raw.wav -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1 | awk '{print $2}')
g=$(python3 -c "print(round(-13.2-($li),2))")   # aim slightly hot: the limiter takes ~0.8 LU
echo "raw I=$li LUFS -> gain $g dB"
ffmpeg -v error -y -i soundtrack_${v}_raw.wav -af "volume=${g}dB,lowpass=f=18000:poles=2,aresample=192000,alimiter=limit=0.708:attack=3:release=80:level=false,aresample=48000:resampler=soxr" -c:a pcm_s24le soundtrack_${v}.wav
ffmpeg -hide_banner -nostats -i soundtrack_${v}.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|LRA:|Peak:" | tail -3
