#!/bin/bash
# Re-render the generic mograph 3D ELEMENTS (alpha WebM) used by templates/showcase/explainer-3d (allowed by the owner; NOT the villa, NOT project models).
# usage: bash toolkit/blender/render_elements.sh WORKDIR [elements...]   (default: coin bars text3d device check)
# needs: uv venv --python 3.11 WORKDIR/.venv && uv pip install --python WORKDIR/.venv/bin/python bpy numpy ; ffmpeg
# ~4–12 s/frame at 720², 32 samples, 4 cores (≈5–12 min per element). Run with: setsid nohup bash ... &
W=${1:?workdir}; shift; E=${@:-coin bars text3d device check}; cd "$W" || exit 1
for s in $E; do
  extra=""; [ $s = text3d ] && extra='--text 30%'
  rm -rf seq_$s; .venv/bin/python "$(dirname "$0")/mograph3d.py" $s seq_$s --frames 60 --res 720 720 --samples 32 $extra > seq_$s.log 2>&1
  ffmpeg -loglevel error -y -framerate 24 -i seq_$s/f_%04d.png -c:v libvpx-vp9 -pix_fmt yuva420p -b:v 0 -crf 24 -auto-alt-ref 0 el_$s.webm
done; echo done > elements.done
