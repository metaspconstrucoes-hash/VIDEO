# 08 — Typography, titles and captions

## 1. Type for screens

- Sans-serif for UI/performance (Inter, Manrope, Satoshi, Söhne-like grotesks); serifs for heritage, luxury, documentary.
- Two families max (display + text). Three sizes max per frame. Weights: display 700–900, body 400–600.
- Minimum sizes at 1080×1920: captions ≥ 56–64 px (≈ 3–3.5% of height); headlines 90–160 px. At 1920×1080: captions ≥ 48 px.
- Tracking: tighten big display type (−1% to −3%); loosen small all-caps (+5% to +10%).
- Line length ≤ 32 characters for captions; break lines at phrase boundaries, never after an article/preposition.
- Contrast: WCAG-style ≥ 4.5:1 against the background; use a shadow/outline/box when over footage.
- Licences: fonts must be licensed for video/commercial use (Google Fonts = OFL, OK). Record in `credits.md`.

## 2. Caption styles

| Style | Spec | When |
| --- | --- | --- |
| Clean subtitle | Sentence case, white, 2 px outline or 60% black box, bottom third inside safe zone | Brand films, interviews, accessibility |
| Kinetic / karaoke | 1–4 words at a time, active word highlighted (brand colour or scale 1.1) | TikTok/Reels performance |
| Bold pop | Uppercase, heavy weight, word-by-word pop with 80–120 ms scale overshoot | High-energy UGC |
| Lower third | Name (bold) + title (regular), in from the side with the current, hold 3–4 s | Talking heads, testimonials |

Caption timing: on with the word (± 2 frames), ≥ 0.8 s per caption line, no more than ~17 characters/second
for subtitles; never cover faces or the product.

## 3. Placement and safe zones

Keep all text inside the platform safe area (`09-platform-specs.md`). For 9:16 the bottom ~22% and right ~17% are
covered by UI on TikTok/Reels — captions sit around 60–75% of frame height, not at the very bottom.

## 4. Subtitles as files

- SRT for most platforms; VTT for web; burn-in for social ads (algorithms and muted autoplay).
- Languages: one SRT per language, file `name.pt-BR.srt`, `name.en.srt`, `name.es.srt`.
- Tools: `remotion-captions`, `captions-overlay` (HyperFrames), `ffmpeg-skill caption.py`, VideoLingo
  (Netflix-grade segmentation + translation), `cinematic-film` (four caption styles + SRT).

## 5. Title design

Titles take their cue from the film: the font, the motion vocabulary and the colour are the same system.
End cards: logo centred or in its lock-up, one line, CTA — hold ≥ 1.5 s, and include a 0.5 s tail of
silence/room tone before the file ends (platform players clip the last frames).
