# 07 — Colour: correction, grading, colour science

## 1. Order of operations

1. **Technical transform** — log → Rec.709 (manufacturer LUT or colour-managed pipeline, e.g. ACES / DaVinci Wide Gamut).
2. **Primary correction** — exposure, white balance, contrast, saturation, per shot, to a neutral match.
3. **Shot matching** — every shot of a scene matches skin tones and the light direction.
4. **Secondary** — qualifiers/masks: skin, sky, product colour, brand colour protection.
5. **Look / creative grade** — the film's personality (one LUT or node tree for the whole film).
6. **Finishing** — grain, vignette, sharpening, legal levels.

## 2. Scopes, not eyes

- **Waveform**: blacks ≈ 0–5%, skin ≈ 55–70% (IRE-ish), speculars ≤ 100%. Broadcast-legal 16–235 (limited range).
- **Vectorscope**: skin sits on the skin-tone line (≈ 11 o'clock) for all ethnicities; saturation ≤ the 75% targets.
- **Parade (RGB)**: neutral greys = three channels level.

## 3. Looks (and when)

| Look | Recipe | Use |
| --- | --- | --- |
| Clean commercial | Neutral whites, rich but natural saturation, crisp contrast | Products, real estate, corporate |
| Teal & orange | Warm skin, cool shadows/background | Action, energy, cinematic ads |
| Warm golden | Warm highlights, lifted mids | Family, home, emotion (housing!) |
| Bleach bypass / desaturated | Low saturation, high contrast | Industrial, grit, construction-site drama |
| Film emulation | Soft roll-off highlights, colour crosstalk, grain | Brand films, documentary |
| High-key | Bright, low contrast, airy | Health, beauty, lifestyle |

## 4. Brand colour protection

Brand colours must survive the grade: qualify and protect them (logo, uniforms, product) and check on a
calibrated display against the hex/Pantone in `memory/brands/<brand>.md`.

## 5. Colour in code-made video

- Design in sRGB; render with BT.709 tags; output `yuv420p`, full→limited range conversion handled by the
  encoder (`-colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv`).
- Saturated reds/magentas smear in 4:2:0 chroma — avoid thin red text on dark backgrounds; use weight ≥ 600.
- Gradients band in 8-bit H.264: add 1–2% noise/grain on large gradients.
- Palette discipline: 1 dominant, 1–2 accents, neutrals. Accent colour = attention; spend it on the hero.

## 6. HDR

Deliver HDR only when the platform and the brief need it (YouTube HDR10 with PQ/BT.2020 metadata).
Always make an SDR version; `ffmpeg-skill` has HDR→SDR tone mapping.

## 7. Tools here

`ffmpeg-skill` (`color.py`, LUT application, `look.py` contact sheets) · `threejs-postprocessing` patterns for
code-rendered 3D · DaVinci Resolve (free) for live-action grading (outside this container).
