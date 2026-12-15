# 11 — Quality control (QC) before anything leaves the studio

Run `python3 tools/qc.py <file> --platform <p>` — it writes `<file>.qc.md` (+ a contact sheet) and exits
non-zero on a FAIL. Then do the human (creative) pass below. Both are required.

## 1. Technical QC (automated by tools/qc.py)

| Check | Pass |
| --- | --- |
| Container/codec/profile | MP4 · H.264 High (or HEVC where allowed) · yuv420p · AAC 48 kHz stereo |
| Resolution & aspect | Matches the platform row; no letterbox unless intended |
| Frame rate | Constant; matches the plan |
| Duration | As briefed (±1 frame for broadcast; platform maximum for social) |
| Colour tags | BT.709 primaries/transfer/matrix, tv range |
| Loudness | Integrated within target ±1 LU (social −14), true peak ≤ −1 dBTP |
| Black frames | None unintended (blackdetect ≥ 0.1 s flagged) |
| Frozen frames | None unintended (freezedetect ≥ 0.5 s flagged) |
| Silence | No unintended silence ≥ 1 s (silencedetect −50 dB) |
| Faststart | `moov` atom at the start for web playback |
| A/V sync | Audio and video stream durations within 1 frame |

## 2. Creative QC (human eyes — look at the contact sheet and play it twice: sound on, sound off)

- [ ] Hook lands in 2 s sound-off; brand by 3 s
- [ ] Every text is readable for its whole hold; no typos (read backwards to catch them); correct accents (PT-BR: ç, ã, é)
- [ ] Nothing important under platform UI (safe-zone overlay in the contact sheet)
- [ ] Faces/product never covered by captions
- [ ] Motion: no idle wobble, no unmotivated direction flips, no white flashes at seams
- [ ] Every impact has a sound; no clipped sounds at cuts; music ends on a resolution
- [ ] Colour consistent shot to shot; brand colours correct
- [ ] Claims, prices, offers, dates, legal lines correct and current
- [ ] End card held ≥ 1.5 s; CTA clear
- [ ] Credits/licences complete for every asset

## 3. Delivery package

`out/<final files>` + `qc/<file>.qc.md` + `captions/*.srt` + `credits.md` + thumbnail. Record the delivery
(what, where, when, version) in `projects/<slug>/log.md`, and the retro in memory.
