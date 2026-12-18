# Training log — testing the agent's limits

Format: **date — test** · Goal · What was built · Result (numbers, QC) · Score /10 with reasons · Next.
Scores are honest. A failure written down is worth more than a success claimed.

## 2026-12-16 — Training 003 · Reverse-engineer a 41.8 s software promo (owner reference)
- **Goal:** measure, not guess, every motion/visual/audio decision so the language can be rebuilt for other content.
- **Done:** 1255 frames extracted; 11 cuts frame-exact; ~250 frames viewed; camera tracks (6 segments), 8 object tracks, 10 easing fits, cursor path, palette, rotating-gradient behaviour, word-wave timing, 125 BPM music grid + section changes, SFX sync points; validations (overlay, PSNR, CSS round-trip).
- **Gaps (honest):** owner's "reverse engineer flyer" skill not found; no word-level ASR offline; per-SFX onsets only at 4 big transients; S6b/S1b/S9 tracks lower confidence; no replica rendered yet.
- **Score: 7/10** (method + data strong, replica/diff not done).

## 2026-12-15 — Training 002 · METASP Construções 23 s Reels (real brand, PT-AO)
- **Goal:** answer the owner's audio complaint and make a real ad with the owner's logo and company photos.
- **Built:** hook / 4-stage process / 6-photo portfolio / logo end card; direction UP; music-structure edit
  (bars, drop, breakdown); 1 licensed track + 17 real SFX recordings, 30 cues, every sound with a visible cause.
- **Result:** check 0 errors (1 static false-positive warning). qc.py PASS with warnings: −14.1 LUFS, −2.1 dBTP,
  23.100 s, h264 High BT.709, faststart; no `audio_lowered`; sync ±2 ms on hook/drop/button.
- **Self-caught bugs:** card ghosting (immediateRender), black breakdown, frozen end hold, 3 safe-zone breaches,
  2 AAC overshoots (first frame, head-cut click), scraped id/title mismatch.
- **Score: 7.5/10.** Real brand, real photos, real sound, clean numbers. Held back by: no VO; stills only (no
  footage); w3 photo is a 1.6× upscale; process/endcard still leave the bottom third empty; owner hasn't seen it.
- **Next:** VO in PT-AO (ElevenLabs key or owner's own voice), real site footage, vector logo, 2 hook variants.

## 2026-12-15 — Training 001 · Alicerce 15 s Reels (fictional construction brand)
- **Goal:** prove the full pipeline end to end on code-made motion: brief → script → build (HyperFrames)
  → original sound design (earshot) → master → render → QC → retro. No paid APIs, no stock.
- **Built:** 5 scenes (hook crack / problem strike-through / blueprint solution / app-proof stamp / end card),
  one current direction (LEFT), cut-the-curve seams, inverse-zoom arrival; 120 BPM synthesised bed and
  20+ placed SFX, deterministic (`assets/make_audio.py`).
- **Result:** `hyperframes check` exit 0 (only the intentional crack-over-text warnings). qc.py on the MP4:
  PASS with warnings — h264 High yuv420p BT.709, 1080×1920 30 fps CFR, 15.000 s, −14.7 LUFS, −1.2 dBTP,
  faststart; remaining freezes are intended read holds (≤ 0.8 s) + pre-climax stillness + end-card hold.
- **Bugs found by my own process:** renderer cut audio 7 dB (AAC overshoot) → master chain v2; qc.py black
  false positive → threshold fixed; 7 safe-zone violations, a 1.2 s CTA, a stamp covering the 100 %
  figure, 1.6 s of dead air in the hook — all caught by check/QC/looking, all fixed before delivery.
- **Score: 6.5/10.** Technically clean and on-doctrine. Held back by: no VO and no real music (synth bed
  only, sounds "demo"); layouts top-heavy — the bottom ~40 % of the frame is empty in most scenes;
  type-only storytelling (no product, no people, no real footage); not yet seen by the owner (Gates A–C skipped
  because this was a self-run training).
- **Next:** Training 002 = same brief with VO (ElevenLabs key needed) + licensed music + real construction
  footage, and a vertical-composition pass (use the whole 9:16 frame); A/B two hooks.

## Training 004 — 2026-12-16 — METASP film 002 (architecture-led, VO Keren)
- Brief: 38 s PT-AO Reels from the owner's ElevenLabs voice-over; reverse-engineered motion (rise-from-below, cursor click, 3D push-in, word-wave).
- Result: check 0 errors; qc PASS −14.4 LUFS / −2.2 dBTP; 6.2 MB light file. Self-score 7.5/10 — weak spots: word-level timing is estimated (±0.1 s), SFX that coincide with speech are quiet, grid thumbnails small, no real footage (stills only).
- Next: Raquel + Matheus (files missing), then owner A/B pick; try real footage and a face/presenter variant.

## Phase 0 close — 2026-12-16
- Outcome: owner approved the 3-voice film set after one feedback round (centre, bigger, no decorative block). Reusable pipeline extracted into templates/voiceover-film + skill.
- Honest weak spot (owner confirmed): SOUND is still average → Phase 1 priority. Measured: repeated samples, masked cues, single-layer impacts, no risers/room/stereo, broadband ducking.
- Research prompt for Perplexity prepared: prompts/research/perplexity-sound-design-pro.md.

## 2026-12-16 — Phase 1 intake
- Perplexity #2 ingested; 14 YouTube links queued for Manus frame-by-frame study (awaiting results). Next research prompts: audio QA patterns, Anthropic brand/sound assets, MCP servers.
- 2026-12-16 (Opus): YouTube video download refused (bot check); titles + thumbnails read. Perplexity prompt #3 written: prompts/research/perplexity-apple-style-motion-files.md (asks for actual template/SFX code files). Waiting: answer, or owner puts the 14 videos in Drive.
- 2026-12-16: Ingested Manus study (14 transcripts, analyses, synthesis) → training/inbox/youtube-study-2026-12-16/, distilled to knowledge/15. Owner has no computer now: video files / real audio measurement deferred until owner says so. Next: build motion templates + sound upgrades from what we have (V-labelled rules), test by render.
- 2026-12-17: Motion Kit (toolkit/) + sfx_kit/auto_sfx added; see lessons.
- 2026-12-17: 5 showcase templates + Blender villa pipeline (see lessons).

## 2026-12-18 — project-explainer (multi-aspect, real assets)
One JSON spec → 4 aspect builds (check = 0 errors each) from real P1 Residencial renders + catalog plan page 1 cropped to the drawing; plan tour (room-by-room camera), render fit modes (cover/contain/scan/full-bleed), brand bug minimal. Not yet: sound, chapters/progress, real VO timing, MP4 renders of the new template (draft render only started).
- 2026-12-18: Built the instructions → video pipeline (MVS v1) in METASP_0; playbooks/instructions-to-video.md. Tests 10/10 + editor 30/30.
