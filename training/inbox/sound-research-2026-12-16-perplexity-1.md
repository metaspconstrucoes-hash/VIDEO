# Perplexity answer #1 — professional sound design (partial) — 2026-12-16
Prompt used: `prompts/research/perplexity-sound-design-pro.md`. Pasted by the owner. Provenance: Perplexity (web), NOT verified by us except where marked **[AGENT-VERIFIED]**.
Perplexity itself states it did not complete sections 1 (case studies), 10 (library licences, 12-script catalogue), 11 (deep QC) and 13 (practice ladder).
Agent verification (2026-12-16): re-ran the supplied script (`perplexity_sound_ref_mix.py`): premaster −7.8 LUFS / +5.3 dBFS (float), master.m4a −16.1 LUFS, LRA 7.5, TP −2.9 dBFS, centroids and L/R correlation 0.977 all reproduced **[AGENT-VERIFIED]**. The attached `.m4a` (20 s, AAC 192k) and `.wav` (premaster, float) are the script outputs.
The raw answer follows verbatim (one pre-signed upload URL removed from the source list because it carried a credential token).

---

I verified the loudness, sync and Material guidance below and tested a working reference mix script. I did not complete all 14 sections. Studio case studies (Apple, Google, Nike and others), the library licences and the 12-script synthesis catalogue are not covered, and I won't invent sources for them. Everything marked UNVERIFIED is an engineering default, not a documented studio practice.

## 1. Verified standards
| Item | Value | Source | Confidence |
|---|---|---|---|
| EBU R128 target | −23.0 LUFS programme loudness | EBU R128 | High |
| EBU R128 true peak | ≤ −1 dBTP in production, ±0.3 dB meter tolerance | EBU R128 | High |
| Loudness range | Descriptor only. No limit for short-form content. | EBU R128 s1 | High |
| A/V sync, EBU R37 | Sound ≤40 ms before picture, ≤60 ms after (broadcast limits) | EBU R37 | High |
| A/V sync, ITU-R BT.1359 | Detectability about +45 ms (audio early) to −125 ms (audio late). Acceptability about +90 ms to −185 ms. | NAB summary | Medium (secondary) |
| Material sound | Hero sounds are infrequent and used consistently. Ordinary UI sounds are shorter and must tolerate repetition. | Material Design | High |
| Apple HIG | Sound should adjust relative levels automatically, and the system volume governs final output. Custom UI elements get custom sounds. | Apple HIG | High |

**Contradiction:** EBU and ITU disagree on sync tolerance. ITU allows audio about 125 ms late but only about 45 ms early, so audio lag is more forgiving than lead. The −14 LUFS figure is a convention, not a standard.

**Platform loudness:** TikTok and Instagram publish no official LUFS target. Sources agree on −14 LUFS with −1 dBTP as safe practice, only as secondary guidance. Murtagh reports YouTube only turns loud content down, and that Meta uses xHE-AAC with loudness management that adapts to playback context. TikTok's effective zone is reported as −14 to −16 LUFS (undocumented). Confidence in −14 ±1 is medium. The ≤ −1 dBTP after AAC requirement is not documented anywhere found: treat the −3 dBTP pre-AAC ceiling as an engineering default.

## 2. Sync defaults by event type
Audio ahead of picture is the stricter limit. The lead values are UNVERIFIED engineering defaults; test frame by frame.
| Event | Sound offset vs visual | Level vs VO | Length | EQ |
|---|---|---|---|---|
| Impact or hit | 0 to −10 ms (transient on the frame) | −3 to +3 dB, in VO gaps | 1–2 s with tail | Sub 40–80 Hz, click above 3 kHz |
| Whoosh | Peak 2–6 frames (~65–200 ms at 30 fps) before landing | −8 to −14 dB | 300–700 ms | Band-pass sweep 300 Hz–6 kHz |
| UI click or tap | 0 to −20 ms | −10 to −16 dB | 30–80 ms | Centre 1.5–3 kHz, avoid harshness |
| Logo sting | Lands on lock-up frame, tail rings over | about −6 dB | 1.5–2.5 s | Tonal, tuned to the music key |
At 30 fps one frame is 33.3 ms, so a whoosh peaking 2–6 frames early sits near or beyond the early-audio detectability limit. Intentional for anticipatory sounds; keep hits and clicks within the 40 ms window.

## 3. Mix architecture (tested)
Reference script: synthesised impact (sub, body, click, tail), whoosh, riser, clicks, tuned logo bell (fixed seed); **band-split ducking** (4 bands split at 150 Hz, 1.2 kHz, 4 kHz; depths −2, −7, −9, −3 dB) driven by a VO envelope (5 ms attack, 250 ms release, 30 Hz smoothing); mono-safe widener (content above 2.5 kHz offset 11 ms into the side channel); master through `loudnorm`, then `alimiter` 0.708 (−3 dBFS) with 2× oversampling, then AAC 192 kbps.
| Metric | Result | Target |
|---|---|---|
| Integrated loudness | −16.1 LUFS | −14 ±1 (missed) |
| Loudness range | 7.5 LU | none for short-form |
| True peak after AAC | −2.9 dBTP | ≤ −1 (pass) |
| L/R correlation | 0.977 | mono-safe (pass) |
Loudness missed because single-pass loudnorm aimed at −15 with a −3 dBTP ceiling undershot by ~1 LU. Production: two-pass loudnorm (measure, then feed measured_I/TP/LRA/thresh/offset back, target −14, ceiling −2 dBTP), re-measure after AAC, raise the ceiling only if still ≤ −1 dBTP.
| Cue | Length | Peak | Centroid |
|---|---|---|---|
| Impact | 1.6 s | −3 dB | 2.1 kHz |
| Whoosh | 0.6 s | −6 dB | 3.0 kHz |
| Riser | 2.0 s | −8 dB | 10.5 kHz |
| Click | 50 ms | −13 dB | 2.5 kHz |
| Logo | 1.8 s | −6 dB | 333 Hz |
The riser is far too bright for a bed-friendly cue; the logo sits low enough that phone speakers will thin it: add a harmonic at 800 Hz or higher.

## 4. Highest-impact fixes for the 9 problems
1. Two-pass loudnorm + post-AAC true-peak check (problem 9).
2. Band-split ducking replacing the single −9 dB envelope (problem 8): 5–10 ms attack, 250–400 ms release, deeper cuts at 1–4 kHz.
3. Mask-check every SFX against the VO: STFT band energy 1–4 kHz; shift into a speech gap or EQ-carve until ≥ +6 dB over the bed (UNVERIFIED figure) (problem 2).
4. Layer every impact (sub, body, click, tail); add reverse tails and risers before key hits (problems 3, 4).
5. Tune every sound to one key: detect the music key (librosa chroma), pitch-shift cues ≤ ±3 semitones (UNVERIFIED limit); generate logo/UI tones from the same root and ratios (problem 5).
6. Randomise repeated cues: ±2 semitones, ±5 % time, ±1.5 dB, round-robin ≥ 3 variants (problem 1). UNVERIFIED defaults.
7. Quiet room-tone bed ~ −35 LUFS + short shared early-reflection reverb send (problem 6). 200–800 ms silence before each key reveal.
8. Sonic logo 1.5–2.5 s from consonant partial ratios (1, 1.5, 2, 3) on the music root (problem 7).
9. Mono-check everything: L/R correlation > 0.9; keep sub-bass cues audible via harmonics above 150 Hz.
10. Muted autoplay: captions/visuals must carry meaning; sound is a reward for unmuting.

## 5. Not covered
Apple/Google/other studio workflows and case studies (no verified primary sources found); library licence terms (Mixkit, Freesound, Sonniss…); the 12 synthesis scripts (script covers five); deep QC (partial loudness, fingerprinting) and stem-separation reference dossiers.

## Sources
EBU R128 https://tech.ebu.ch/docs/r/r128.pdf · R128 s1 https://tech.ebu.ch/docs/r/r128s1v2_0.pdf · EBU R37 https://tech.ebu.ch/docs/r/r037.pdf · NAB lip sync http://www.nab.org/xert/scitech/pdfs/tv100509.pdf · Material sound https://m2.material.io/design/sound/applying-sound-to-ui.html · Apple HIG https://developer.apple.com/design/human-interface-guidelines/playing-audio · Murtagh https://danmurtagh.com/lufs-loudness-standards · JSM TikTok https://jsm-loudness.com/articles/tiktok-loudness · Valmera https://valmera.io/tools/audio-loudness-targets · R128 v4 https://tech.ebu.ch/docs/r/r128v4_0.pdf · R128 s3 https://tech.ebu.ch/docs/r/r128s3.pdf · AV desync study https://arxiv.org/html/2212.01686v1 · TV Tech lip sync https://www.tvtechnology.com/opinions/managing-lip-sync-267386 · Flux loudness https://doc.flux.audio/mira/Metering_Loudness.html · voxbooster drift stats https://voxbooster.com/blog/live-stream-audio-video-sync-drift-statistics-2026/ · EBU publication page https://tech.ebu.ch/publications/r128 · soundexpert loudness targets https://github.com/atomcut/soundexpert/blob/main/skills/soundexpert/references/mix/loudness-targets.md · YouTube Shorts loudness https://everpop.app/blog/youtube-shorts-audio-loudness-lufs-guide · sounddesignrv https://www.sounddesignrv.com/en/insights/what-lufs-to-deliver-a-video-instagram-youtube-tv-cinema/ · storycut https://www.storycut.com/blog/best-lufs-for-tiktok-youtube-shorts · thepostflow https://thepostflow.com/post-production/post-production-workflows/export-settings-youtube-instagram-tiktok/ · clickyapps https://clickyapps.com/creator/video/guides/lufs-targets-2025
