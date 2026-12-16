# Playbook — voice-over-led motion film (the "Phase 0" recipe)

Use for: a 30–60 s vertical film where a narrator (ElevenLabs/Fish/real VO) carries the story and motion graphics
+ real photos illustrate it. Reference implementation: `projects/metasp-film-002` (3 voices, same design).
Template to copy: `templates/voiceover-film/` (read its README first). Skill: `voiceover-film`.

## 0. Principle
**The voice is the clock.** Never time picture from pasted transcript timestamps (they ran ~0.3 s early). Measure the audio.
One design + one timeline per voice = A/B tests of voices cost ~5 minutes of compute each.

## 1. Before the audio
1. Brief (`templates/brief.md`) + script in clauses (one idea per breath). Write the script with SPOKEN numbers/URLs avoided; show phone numbers on screen, don't say them.
2. Give the owner TTS-ready text in the flavours they need (`vo/vo_plain.txt`, `vo_elevenlabs_v3.txt` with tags, `vo_fish.txt`).
3. Checksum every uploaded audio file (`md5sum`) — three "different" voices once arrived as one file.

## 2. Audio in → timeline
`ffmpeg` to 48 kHz mono 24-bit → `timing.py <voice>`. It must find exactly one speech run per clause; expressive voices
pause inside clauses, so the DP grouping runs. **Read the printed table against the script.** Clause onsets/ends ≈ ±10 ms;
word times inside a clause are estimates (±0.1 s) — never anchor a hard sync on a function word ("do", "a", "e").
No offline ASR is available (huggingface/pytorch hosts blocked); if the owner approves hosts, a forced aligner would replace the estimate.

## 3. Picture grammar (what made it work; defaults in `film_template.html`)
- **Cuts at the midpoint of the pauses**; hard cut with an upward accelerating exit (power3.in, 0.3 s, blur 10 px) — direction of the film is UP.
- **One hero object per beat**, entering from below on the *content word* (power3.out 0.5 s, 120–150 px travel; small objects power2.out 0.45 s).
- **Cursor action**: arcs in (x and y on different eases), dwell, press (scale .82), the object reacts (scale .97 + fill), cursor fades.
- **Push-in**: still first (≥ 0.6 s), then 0.9 s power2.inOut to 1.55× inside a clipped frame ("dive"); keep drifting after so nothing freezes.
- **Sequence of verbs** = one card per clause + a progress track lighting on each onset (the audience feels the list).
- **Word-wave captions**: bottom-anchored at y = 1250, centred, 60 px Sora 800, width 720; spoken words white, active word brand-light blue, upcoming 34 %. Doubles as sound-off captions.
- **Real photos beat decoration.** The owner rejected a plain blue block; use a real photo or a meaningful object.
- **End card**: logo lights on the music drop/beat, wordmark, tagline word-wave, CTA pill + cursor click, contact line (≥ 2 s on screen), slow push-in so the hold is alive.
- **Layout laws** (owner feedback 2026-12-16): everything centred on the 1080 axis; hero cards 720 wide at x=180, top ≈ 330; type and logo large enough to read on a phone; text a little lower; no left-column layouts.

## 4. Sound (current level: functional, NOT yet premium — Phase 1 target)
VO + music (drop aligned to the first verb; kick-out under the pre-drop line; ducked 9 dB, attack 40 ms/release 400 ms) +
real SFX on each visual cause; audibility rule ≥ +3 dB over the bed capped at −8/−6 dB so effects never mask words;
master to −13…−14 LUFS with an AAC-safe limiter. Known weaknesses (see `memory/lessons.md`, Phase 1): repeated generic
ticks/swooshes, many cues masked under speech, no layered impacts, no designed risers, no room/tonal consistency, no sonic logo.

## 5. Check → look → render → QC
`plugin-cli check` (0 errors; accept the known info/warnings: `nested_structure_needs_subcomposition`, `duplicate_media_discovery_risk`) →
`snapshot` at every beat and LOOK (centred? big? overlapping? safe zone?) → render with `run_in_background` (a render started with `&`
inside a tool call is killed when the call ends) → grep `audio_lowered` (must be 0) → light re-encode → `tools/qc.py --platform reels`.

## 6. Traps already paid for
- `fromTo` paints the *from* state immediately: late entrances need from-opacity 0 (CSS rest 0 for rings/cursor); exits need `immediateRender:false`.
- Tween that outlives its scene clip → warning; end tweens before the boundary.
- Closing line needs ≥ 2 s on screen (craft check) → D = last word end + 1.45 s.
- `rm -rf` of a directory your shell is in kills the shell's cwd: `cd` out first.
- AAC first-frame overshoot (needs T0 pre-roll only if a full-level transient sits at t=0; film 002 fades music in, so none).
- Files for download: send the ~7 MB `_small.mp4`, not the 24 MB master.
