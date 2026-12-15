# 04 — Editing and pacing

> The edit is where the film is finally written. Walter Murch's priorities: emotion (51%) > story (23%)
> > rhythm (10%) > eye-trace (7%) > 2D screen plane (5%) > 3D space (4%). When rules collide, keep emotion.

## 1. Cut types

| Cut | Use |
| --- | --- |
| Straight cut | Default. Invisible when motivated |
| Cut on action | Movement starts in A, completes in B — hides the cut |
| Match cut | Shape/motion/colour rhymes across the cut (wheel → clock) |
| J-cut | Audio of B starts before picture of B (pulls the viewer forward) |
| L-cut | Audio of A continues over picture of B (reaction shots, smooth dialogue) |
| Jump cut | Deliberate time compression (UGC, vlog energy) — change size ≥ 20% or it reads as error |
| Smash cut | Abrupt contrast (quiet → loud) for comedy or shock |
| Cutaway / insert | Information or to hide a jump in dialogue |
| Cross-cut | Two lines of action in parallel, building tension |
| Dissolve | Time passing / soft memory. Rare in ads. Never between motion scenes (no carrier) |
| Whip / speed ramp transition | Energy, match the direction of motion across the cut |

## 2. Pacing by format

| Format | Average shot length |
| --- | --- |
| TikTok/Reels performance ad | 0.7–1.5 s, a visual change every ≤ 2 s |
| Brand film | 2–4 s, longer holds for emotion |
| Explainer | Set by narration; new visual information every 3–5 s |
| Testimonial | Talking head with b-roll every 3–6 s to hide cuts and add proof |
| Trailer | Accelerating — long holds early, cuts tighten toward the climax, silence before the title |

Retention trick: every 3–5 s something must change — shot, angle, zoom punch-in (110–120%), text, SFX.

## 3. Rhythm & music

- Cut on the beat for energy; on the off-beat for groove; ahead of the beat (2–3 frames) feels snappier.
- Mark beats first (`ffmpeg-skill` / a beat-detection pass), then lay picture.
- Edit music to length at phrase boundaries (4/8 bars); hide edits under a hit or a cut.
- End on the music's resolution — never a fade-out mid-phrase in an ad.
- Silence is a tool: 0.3–0.75 s of stillness before the payoff (the dramatic comma).

## 4. Dialogue / talking head

- Cut breaths and ums but keep natural rhythm; leave 2–4 frames of air before a sentence.
- Use b-roll or punch-ins (scale 1.15–1.25 on a 4K source) to hide jump cuts.
- Room tone under every gap — never digital silence between lines.
- Captions on (85% of social is watched muted).

## 5. Assembly order

1. Select (stringout of best takes, labelled) → 2. Assembly (script order) → 3. Rough cut (story works)
→ 4. Fine cut (frame-accurate rhythm) → 5. Picture lock → 6. Sound, colour, graphics, captions → 7. Versions.
Do not colour or mix before picture lock: changes cascade.

## 6. Versioning matrix

From one master build: aspect (16:9, 1:1, 4:5, 9:16) × length (6/15/30/60) × language × hook variants.
Reframe per aspect by *re-composing*, not by blind centre-crop: keep the subject and text in the safe zone.

## 7. Common mistakes

Shots that outstay their information · cutting between two similar sizes · crossing the line ·
music fighting VO · text that leaves before it can be read (≥ 0.4 s per word + 1 s) · a logo
that appears only at the end · transitions used as decoration.
