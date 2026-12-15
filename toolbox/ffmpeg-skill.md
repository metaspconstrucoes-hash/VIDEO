# ffmpeg-skill — FFmpeg for agents

- Source: github.com/kajisho5/ffmpeg-skill (MIT). Needs FFmpeg 6.1+ (present: 6.1.1) and Python 3.10+; stdlib only.
- Scripts (in `.claude/skills/ffmpeg-skill/scripts/`): probe, cut, join, fit, crop, cropdetect, pad, speed,
  caption, overlay, graphics, silence, audio, loudness, sync, color, look (contact sheets), check (platform
  compliance), export (platform presets), render (templates/projects), scenes, multicam, broll, denoise,
  stabilize, deinterlace, redact, reverse, loop, freeze, grid, proxy, metadata, batch, report…
- Workflow: probe → prefer lossless → `--dry-run --json` → chain (colour → cut → join → silence → fit →
  caption/overlay → sync → audio → loudness → export) → `check.py --platform` → `look.py` and LOOK.
- Platform table (frames, fps, loudness, safe zones, caption sizes): `scripts/_platforms.py` — also used
  by our `tools/qc.py`.

```bash
S=.claude/skills/ffmpeg-skill/scripts
python3 $S/probe.py in.mp4 --json-brief
python3 $S/export.py in.mp4 --preset reels -o out/reels.mp4 --json-brief
python3 $S/check.py out/reels.mp4 --platform reels
python3 $S/look.py out/reels.mp4 --tiles 3x2
```
