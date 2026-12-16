# 06 — Sound: design, music, voice, mix, loudness

> Half of the picture is sound. Viewers forgive soft focus; they leave on bad audio.

## 1. Layers of a finished soundtrack

1. **Dialogue / VO** — the information channel. Always on top.
2. **Music** — emotion and pace. Ducked under VO.
3. **SFX — hard effects** — every visual impact, whoosh, click, stamp, counter tick has a sound.
4. **Foley** — footsteps, cloth, handling (real-world scenes).
5. **Ambience / room tone** — continuous bed; never digital silence.
6. **Sonic logo** — the brand's 1–3 s sound signature at the end card.

## 2. SFX tools in this studio (order of preference)

| Need | Tool |
| --- | --- |
| Realistic, licensed recordings placed on exact frames | `real-sound` (earshot) / `real-sfx` (Clipwing, ships 78 CC0 UI sounds) |
| Offline synthesis of UI sounds, foley, ambience, motion whooshes | `earshot make "…"` / `earshot build` |
| Search CC0/CC-BY audio | Openverse API → `tools/openverse_sfx.py` (record licence + attribution) |
| Generated from text (API key) | `elevenlabs` sound effects |
| Synthesised doc-film SFX | `cinematic-film` `build_sfx.py` |

## 3. Sync rules

- The sound starts ON the frame of the visual event (impact frame). Whooshes start 3–6 frames *before*
  the motion peak so the peak lands with the motion.
- Layer an impact: transient (click/snap) + body (thump) + tail (reverb/debris). Each layer from a different source.
- Vary repeated sounds (pitch ±2 semitones, different takes) — identical repeats sound machine-made.
- Pan with screen position for 16:9; keep it near-mono for phone-first 9:16.

## 4. Music

- Choose by tempo and structure first, genre second. Find the BPM; the edit lives on its grid.
- Licence: royalty-free library with a licence that covers paid ads, AI-generated (`acestep`, ElevenLabs
  music) with terms checked, or commissioned. Never commercial tracks without a sync licence.
- Edit at phrase boundaries; end on the resolution (button ending), not a fade.
- Ducking: music −8 to −12 dB under VO, with 150–300 ms attack/release (sidechain or keyframed).

## 5. Voice-over

- Record/generate per section; split into timed lines (word timestamps drive the cut).
- Processing chain: high-pass 80 Hz → de-noise (light) → EQ (cut mud 200–400 Hz, presence 3–5 kHz) →
  de-ess → compressor 3:1, 3–6 dB GR → limiter.
- Pace: 150 wpm calm, 170–180 energetic. Leave breaths in, cut clicks out.
- AI voices: consent and licence for the voice; never clone a real person without written permission.

## 6. Loudness targets (measure integrated LUFS over the whole programme, true peak in dBTP)

| Destination | Integrated | True peak |
| --- | --- | --- |
| Social (TikTok, Reels, Shorts, YouTube, X, LinkedIn, Facebook) | −14 LUFS (±1–2) | ≤ −1 dBTP |
| Podcast / Spotify video | −16 LUFS (stereo) | ≤ −1 dBTP |
| Broadcast Europe (EBU R128) | −23 LUFS ±0.5 | ≤ −1 dBTP |
| Broadcast US (ATSC A/85) | −24 LKFS ±2 | ≤ −2 dBTP |
| Brazil TV | Follow the broadcaster's delivery spec (commonly −23/−24 LKFS) — always request it; never assume | per spec |
| Cinema | Not LUFS-normalised; mix at 85 dB SPL reference (Dolby) | — |

Measure and normalise with `ffmpeg-skill` (`loudness.py`), or `ffmpeg -af loudnorm=I=-14:TP=-1:LRA=11`
two-pass. Our `tools/qc.py` reports integrated LUFS, true peak and LRA.

## 7. Mix balance starting points (relative, VO peaking around −6 dBFS before the limiter)

VO 0 dB reference · music −10 to −18 dB under VO (−6 to −10 with no VO) · SFX −6 to −12 dB (impacts can
touch VO level for one frame) · ambience −20 to −30 dB. Check the mix on phone speakers AND headphones.

## 8. Sound-off design (mandatory for social)

Burned-in captions or kinetic text carry the message; the picture tells the story without audio;
audio is the bonus layer, never the only carrier of the offer or CTA.

## 9. Status of our own sound (read before promising "premium")
Film 002 sound = functional, not premium (owner agrees). What exists: ducked licensed music with the drop on the first verb, real SFX on every visual cause,
audibility rule, AAC-safe master. What is missing (Phase 1 targets): layered impacts, designed risers/reverse tails, tonal consistency (SFX in the track's key),
band-wise ducking/dynamic EQ, room/ambience glue and stereo design, a sonic logo, non-repeating variations, objective masking/repetition QC.
Research prompt: `prompts/research/perplexity-sound-design-pro.md`. Write findings here as numbered rules with sources.
