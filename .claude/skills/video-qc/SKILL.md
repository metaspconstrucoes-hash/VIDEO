---
name: video-qc
description: Technical and creative quality control for any finished or draft video before it is shown or delivered — runs tools/qc.py (codec, frame, fps, colour tags, loudness LUFS/true peak, black/frozen frames, silence, faststart, A/V sync, platform safe-zone contact sheet), then a structured human-eye review (hook, legibility, safe zones, motion faults, sync, claims, end card, licences). Use after every render that will be shown to the owner, before every delivery, and when someone asks "is this ready?", "check this video", "QC", "why does it look/sound wrong".
---

# Video QC

Reference: `knowledge/11-qc-delivery.md`, platform rows in `knowledge/09-platform-specs.md`.

## Steps

1. **Automated:** `python3 tools/qc.py <file> --platform <tiktok|reels|shorts|youtube|x|linkedin|…> [--duration S]`
   → writes `<file>.qc.md` + `<file>.qc.png`. Exit 1 = a FAIL; fix it before anything else.
   For deeper platform compliance: `python3 .claude/skills/ffmpeg-skill/scripts/check.py <file> --platform <p>`.
2. **Look:** open the contact sheet (`.qc.png`, yellow box = safe area) with the Read tool. Check composition,
   text inside the box, colour consistency, no white/black flashes. For motion faults, extract frames around
   each seam: `ffmpeg -ss <t-0.2> -i f.mp4 -frames:v 12 -vf "fps=30,scale=480:-1,tile=6x2" seam.png`.
3. **Listen (measured):** loudness from the report; if earshot `[listen]` is installed, `earshot` timeline/critique
   for sync and mix. Never claim how something sounds without a measurement or a listening pass.
4. **Creative checklist** (knowledge/11 §2): hook ≤ 2 s sound-off · brand ≤ 3 s · legibility & typos & accents ·
   safe zones · faces/product uncovered · no idle wobble / unmotivated flips / seam flashes · every impact has
   sound · music resolves · colour/brand colours · claims/prices/dates/legal · end card ≥ 1.5 s · credits complete.
5. **Report** in this shape — and nothing rosier than the evidence:

```
QC <file> — PASS | PASS with warnings | FAIL
Technical: <the FAIL/WARN rows, numbers>
Visual: <what the contact sheet showed>  (or: "pixels not inspected" if you could not look)
Audio: <LUFS / TP / notes>
Creative: <checklist items that failed>
Fixes: <ordered list>
```

6. Log any defect class you found for the first time in `memory/errors.md` (with its prevention).

## Common fixes

| Problem | Fix |
| --- | --- |
| Loudness off | `ffmpeg-skill` `loudness.py` (two-pass loudnorm) to −14 LUFS / −1 dBTP |
| moov at end | `ffmpeg -i in.mp4 -c copy -movflags +faststart out.mp4` |
| Missing colour tags | re-encode with `-colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv` |
| VFR | re-encode with `-r <fps> -fps_mode cfr` |
| Text under UI | re-compose inside the platform safe box; don't shrink below caption minimums |
| White flash at seams | opaque stage ground (`seam-craft`) |
| 44.1 kHz / mono | `-ar 48000 -ac 2` |
