# 09 — Platform specs, safe zones, delivery

Source of truth for automated checks: `.claude/skills/ffmpeg-skill/scripts/_platforms.py`
(upload limits as of 2026-10-30). Platforms change limits often: whoever uploads checks the current
one. Our `tools/qc.py --platform` reads that same table.

## 1. Main destinations

| Platform | Frame | Aspects accepted | fps | Loudness | Safe area (fraction covered by UI: top/bottom/left/right) | Max length (guide) |
| --- | --- | --- | --- | --- | --- | --- |
| TikTok | 1080×1920 | 9:16, 1:1 | 30 (≤60) | −14 LUFS, −1 dBTP | 0.125 / 0.22 / 0.06 / 0.17 | 10 min |
| Instagram Reels | 1080×1920 | 9:16, 4:5, 1:1 | 30 (≤60) | −14 LUFS | 0.13 / 0.22 / 0.06 / 0.17 | 90 s (Reels tab) |
| YouTube Shorts | 1080×1920 | 9:16, 1:1 | 30 (≤60) | −14 LUFS | 0.15 / 0.22 / 0.05 / 0.15 | 3 min |
| YouTube | 1920×1080 (or 4K) | 16:9 + others | source | −14 LUFS | 5% title-safe | 12 h |
| X (Twitter) | 1280×720+ | 16:9, 1:1, 9:16 | 30 | −14 LUFS | 5% | 140 s (standard) |
| LinkedIn | 1080×1080 | 16:9, 1:1, 9:16, 4:5 | 30 | −14 LUFS | 5% | 10 min |
| Meta feed ads | 1080×1350 (4:5) or 1080×1080 | 4:5, 1:1, 9:16 | 30 | −14 LUFS | keep 14% top/bottom clear on 9:16 placements | per placement |

Run `python3 .claude/skills/ffmpeg-skill/scripts/check.py FILE --platform tiktok` for the full row.

## 2. Encoding defaults (web/social masters)

```
-c:v libx264 -profile:v high -pix_fmt yuv420p -preset slow -crf 18 (master) / 20–23 (upload)
-r <constant fps> -g <2×fps> -movflags +faststart
-colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv
-c:a aac -b:a 320k (master) / 192k -ar 48000 -ac 2
```
- Constant frame rate always (VFR breaks editors and some platforms).
- Mezzanine/archive master: ProRes 422 HQ (`-c:v prores_ks -profile:v 3`) or DNxHR HQX, PCM audio.
- Alpha (overlays, lower thirds): ProRes 4444 (`-profile:v 4 -pix_fmt yuva444p10le`) or WebM VP9 with alpha.
- GIF: `palettegen`/`paletteuse`, ≤ 15 fps, ≤ 640 px wide.

## 3. Aspect strategy

Design in the most restrictive frame first (9:16 safe zone), then expand to 4:5, 1:1 and 16:9.
For code-made video, author one composition with responsive layout per aspect instead of cropping.
For footage, reframe with subject tracking (`ffmpeg-skill` `crop.py`/`fit.py`) and check every shot.

## 4. Thumbnails / covers

1280×720 (YouTube), 1080×1920 cover frame (Reels/TikTok — choose a frame with the hook text inside the
centre 1080×1350 because grids crop to 4:5 / 3:4). Faces with emotion, ≤ 4 words, high contrast.

## 5. Naming and packaging

`<brand>_<campaign>_<concept>-<hook>_v<NN>_<aspect>_<length>s_<LANG>.mp4`
Example: `metasp_lancamento_c1-h2_v03_9x16_15s_PT.mp4`. Deliver with: QC report, SRTs, credits/licences,
thumbnail, and the project source (or its git commit).
