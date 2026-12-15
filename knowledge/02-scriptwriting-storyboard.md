# 02 — Scriptwriting, beats and storyboards

## 1. The two-column script (AV script) — house format

| # | Time | VIDEO (what we see) | AUDIO (VO / dialogue / music / SFX) | On-screen text |
| --- | --- | --- | --- | --- |
| 1 | 0:00–0:02 | ECU: hand drops a level on a cracked wall, bubble off-centre | SFX: thud. VO: "That crack isn't the paint." | THAT CRACK ISN'T THE PAINT |

Rules
- One row = one beat = one idea. If the VIDEO cell needs "and", it's two rows.
- Every row names shot size + action (see `03-cinematography.md`).
- Write VO for the ear: short sentences, contractions, one breath per line, numbers spoken as people say them.
- VO pace: ≈ 2.5 words/s calm (150 wpm), 3 words/s energetic. A 15 s ad holds ~30–40 spoken words max, *less* is better.
- Read every line aloud with a stopwatch. The scratch voice (espeak/say) times the cut before the real VO.

## 2. Beat table (for motion and documentary work)

Columns: `beat_id · start · end · narration (exact words) · visual action · trigger word · SFX · transition out`.
The *trigger word* is where a motion event lands (a stamp, counter, highlight). Effects start ON the
causing frame — never "shortly after". The `cinematic-film` skill implements this with `doc.W(line, "word")`.

## 3. Story tools

- **Conflict** is the engine: no obstacle, no attention. Even a 15 s ad has a tiny problem → resolution.
- **Specificity** sells: "Dona Márcia, 62, waited 3 years for this kitchen" beats "families love our homes".
- **Show, don't tell**: if a visual says it, cut the words.
- **Rule of three**: lists, reveals and proofs land in threes.
- **Callback**: end on an image that rhymes with the opening (the crack → the perfect wall).
- **Time moves forward** after the opening (no unmotivated flashbacks in short form).

## 4. Storyboard / animatic

1. Thumbnails: 6–12 frames for a 15–30 s spot, drawn as boxes with arrows (camera and subject motion).
2. Style frames: 1–3 fully finished frames that define look, type, colour. Gate B approves these.
3. Animatic: the boards cut to the scratch VO/music with real timing. Fix pacing here — it's free.
4. For code-made video the animatic can be the first low-res render (`--size 640x360` / draft quality).

## 5. Script checklist before Gate A

- [ ] Hook works sound-off in 2 s
- [ ] Single-minded proposition appears in words AND picture
- [ ] Brand appears by 3 s
- [ ] Proof is concrete (number, demo, person)
- [ ] CTA is a verb + a benefit + (optionally) urgency
- [ ] Total spoken words fit the length at a natural pace
- [ ] Every claim has a source in `credits.md`
- [ ] Mandatories / legal lines placed and legible (≥ 2 s on screen for legal copy, more if long)
