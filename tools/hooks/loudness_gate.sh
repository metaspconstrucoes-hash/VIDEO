#!/usr/bin/env bash
# Manual/Stop-time gate: fail if the newest delivery MP4 in projects/*/out has AAC true peak > -1 dBTP or loudness outside -14 +-2 LUFS.
# usage: bash tools/hooks/loudness_gate.sh [file.mp4]
f=${1:-$(ls -t projects/*/out/*_small.mp4 2>/dev/null | head -1)}; [ -z "$f" ] && { echo "no file"; exit 0; }
r=$(ffmpeg -hide_banner -nostats -i "$f" -af ebur128=peak=true -f null - 2>&1)
i=$(echo "$r" | grep -E "^\s+I:" | tail -1 | awk '{print $2}'); tp=$(echo "$r" | grep -E "^\s+Peak:" | tail -1 | awk '{print $2}')
echo "$f  I=$i LUFS  TP=$tp dBFS"
python3 - "$i" "$tp" <<'P' || { echo "FAIL loudness gate" >&2; exit 2; }
import sys; i,tp=float(sys.argv[1]),float(sys.argv[2]); sys.exit(0 if (-16<=i<=-12 and tp<=-1.0) else 1)
P
