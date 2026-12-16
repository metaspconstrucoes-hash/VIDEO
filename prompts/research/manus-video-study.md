# (v1, superseded by v2 below) Manus AI prompt — frame-by-frame study of 14 YouTube videos (copy everything in the block)
Used because YouTube is blocked on the agent's network. Return path: Drive folder 164ex8WMZqphDWaapnoYFGXCdb2VfdB1I or pasted parts → `training/inbox/`.

```
ROLE: You are a senior motion-design and sound-design analyst. Study the 14 YouTube videos below FRAME BY FRAME and AUDIO WAVE BY WAVE, so that another AI agent (which cannot watch or hear video) can rebuild the same craft in HTML + GSAP + ffmpeg. Measured numbers beat adjectives. Never fabricate: label every value MEASURED (from frames/audio you processed) or ESTIMATED (with ±error), and if a video cannot be accessed or downloaded say so for that video and continue.

VIDEOS
1 https://youtu.be/5qnyhO-oTew
2 https://youtu.be/cpQzSKuEAkM
3 https://youtu.be/5j4HmfgPCDI
4 https://youtu.be/DJFQpmqAZ0U
5 https://youtu.be/QmXThvJSwCY
6 https://youtu.be/ITc6ynMsW7w
7 https://youtu.be/Z9mzdyHwax4
8 https://youtu.be/jjP9H4tbrMs
9 https://youtu.be/y5Q-AhxPh9A
10 https://youtu.be/l4YUtf3aH54
11 https://youtu.be/3sxjU3tZl4M
12 https://youtu.be/eTThmGkSWXU
13 https://youtu.be/mio5uSxh61o
14 https://youtu.be/SB8JBPvtWvA

METHOD (use a sandbox with ffmpeg/ffprobe, python, numpy, opencv, librosa; download at best quality for analysis only)
- Per video: title, channel, duration, resolution, fps, aspect ratio, language.
- Extract frames every 0.25 s plus the first/last frame of every cut; build contact sheets (6x4 grid, timestamp burned in). Detect cuts (scene-change threshold) and classify each: hard cut, match cut, whip/blur, zoom, mask/wipe, morph, dissolve.
- For each animated element (text, shape, UI card, logo, icon, camera): start s, end s, from→to for position, scale, rotation, opacity, blur; duration; delay; stagger between siblings; easing estimate (linear, power1-4 in/out/inOut, expo, back/overshoot, elastic, spring) by sampling position vs time over >=8 points and fitting; any overshoot % and settle time.
- 3D / camera: perspective, parallax layers (speed ratios), dolly/zoom range, depth of field, motion blur amount (shutter angle estimate).
- Typography: font family guess (closest Google font), weights, sizes as % of frame height, tracking, case, colour hex, kinetic-type style (per-letter/word/line), reveal method (mask, fade-up, scale, typewriter), hold time before exit.
- Colour: 6-colour palette (hex + % area), gradients (angles/stops), background treatment, contrast ratios, grain/glow/vignette, grade look.
- Layout: grid, margins, safe zones, hierarchy, how many things move at once, hold vs motion ratio, rhythm (cuts per 10 s, beat-aligned? BPM).
- AUDIO (most important, the weak point of the target agent): music BPM, key, structure (intro/build/drop/outro with timestamps), loudness (integrated LUFS, short-term range, true peak), stereo width and L/R correlation, spectral centroid. Voice-over: loudness, distance/EQ character, de-essing, pauses. Ducking: how many dB the music drops under voice, attack/release in ms, which bands. SFX inventory with a row per sound: timestamp (ms), what picture event it is attached to, type (whoosh, impact, riser, click/tick, swell, glitch, paper, UI pop, reverse cymbal, sub drop, ambience), duration, relative level vs music and vs voice (dB), frequency range/centroid, pitch if tonal, layering (how many layers), and the offset between the sound onset and the visual event in milliseconds (negative = sound early). Silence moments before reveals (ms). Sonic logo/sting if any (length, notes, partials). Ambient/room tone floor (dB). Provide spectrogram PNGs for 3 representative moments per video.
- Why it feels premium: 3-5 concrete, testable reasons per video (e.g. "all moves ease-out 0.5-0.7 s, 80 ms stagger, impact lands 2 frames before the hit").

OUTPUT per video (in this order)
A) metadata + 3-sentence summary
B) cut list table: n, time in-out, type, duration
C) element motion table (JSON array; fields: id, role, t_start, t_end, props_from, props_to, easing, ease_confidence, delay, stagger, evidence_frames)
D) typography + colour + layout tables
E) audio report (the SFX table as CSV) + loudness numbers
F) REBUILD RECIPE: HTML/CSS + GSAP code for the 3 most reusable moves (exact durations, eases, offsets) and the exact ffmpeg/sox recipe for the 3 most reusable sounds
G) confidence notes and what you could not measure
Then ONE cross-video synthesis: (1) a ranked list of the 25 most reusable motion recipes with numbers; (2) a sound rulebook with numbers (levels, timings, ducking, SFX layering, sync offsets); (3) patterns common to >=10 of 14 videos vs signature moves of individual videos; (4) a 10-point checklist a QC script could test automatically; (5) mistakes that make videos look cheap, seen or inferred.

DELIVERY
- Save everything as files: one folder per video (frames/, sheets/, spectrograms/, analysis.json, analysis.md), plus synthesis.md and index.json. Zip it. If you can write to Google Drive, put the ZIP in the folder https://drive.google.com/drive/folders/164ex8WMZqphDWaapnoYFGXCdb2VfdB1I ; otherwise give me the ZIP and ALSO paste the text deliverables (analysis.md per video and synthesis.md) in numbered parts "PART n/N" that I can copy.
- Do not redistribute the videos; analysis outputs only. Do not include any personal data. If time runs out, finish videos in order 1..14 and report exactly where you stopped; do not stub the rest with guesses.
```


## v2 (2026-12-16) — owner logs in to Manus's browser; Manus watches the videos
Owner clarified: the browser-agent prompt was meant for **Manus** (it can watch videos and build transcripts). v2 = Step 1 text first (title, description, chapters, full timestamped transcript, tools/settings named), then Step 2 picture + audio measurement (contact sheets, cut list, motion table, typography/colour, audio report + SFX CSV, rebuild recipes), cross-video synthesis; delivery as ZIP to Drive folder 164ex8WMZqphDWaapnoYFGXCdb2VfdB1I or pasted PART n/N. Full text was given in the owner's chat 2026-12-16; it supersedes v1 and `browser-agent-youtube-transcripts.md`. Results → `training/inbox/manus-video-study-*`.

### v2 full text (as pasted to Manus; Manus delivered `training/inbox/youtube-study-2026-12-16/`)
```
ROLE: You are a senior motion-design and sound-design analyst. I have logged in to YouTube in YOUR browser, so you can open and play the videos. Study the 14 videos below so that another AI agent (which cannot watch or hear video) can rebuild the same craft in HTML + GSAP + ffmpeg. Measured numbers beat adjectives. Never fabricate: label every value MEASURED (from frames/audio you processed) or ESTIMATED (with ±error). If something cannot be accessed, say exactly what and continue.
VIDEOS: the 14 links in training/inbox/youtube-links-2026-12-16.md (id, title).
STEP 1 — TEXT (all 14 first): in the logged-in browser copy title, channel, duration, full description, chapter list with timestamps, links to project files/presets/sound packs, and the COMPLETE timestamped transcript ("Show transcript"; never summarise). Note every plugin, preset, font, shortcut, number and setting the tutor says or shows.
STEP 2 — PICTURE + SOUND (as far as tools allow): download for analysis only or capture frames; with ffmpeg/python: contact sheets (frame every 2 s, every 0.25 s around key animations), cut list with type, motion table of main animated elements (start/end, from→to position/scale/rotation/opacity/blur, duration, delay, stagger, easing estimate from >= 8 samples, overshoot %), typography (closest Google font, weight, size % of height, hex), palette (6 colours + % area), layout, shadow/glass/glow recipes. AUDIO (most important): BPM/key; integrated LUFS, LRA, true peak; stereo width; voice vs music level; ducking depth dB + attack/release ms; SFX table per sound (timestamp ms, visual event, type, duration, level vs music/voice, spectral centroid, layers, onset offset ms vs visual); silence gaps before reveals; 3 spectrograms per video. For video 4 list every rule the tutor states with numbers. If you cannot hear/measure, say so.
OUTPUT per video: A metadata+3-sentence summary; B transcript; C tools/plugins/settings; D cut list; E motion table JSON; F typography/colour/layout; G audio report + SFX CSV; H rebuild recipe (HTML/CSS+GSAP for the 3 most reusable moves; ffmpeg/sox for 3 sounds); I what could not be measured. Then ONE synthesis: 25 most reusable motion recipes ranked, sound rulebook with numbers, patterns in >= 10 videos, 10-point automatic QC checklist, what makes edits look cheap.
DELIVERY: Step 1 for all 14 first. Zip (folder per video: transcript.md, analysis.md/json, frames/, sheets/, spectrograms/; synthesis.md). Upload to Drive folder 164ex8WMZqphDWaapnoYFGXCdb2VfdB1I if possible, else paste PART n/N. Analysis only; do not redistribute the videos. If time runs out, finish in order and report where you stopped.
```
Outcome: transcripts good; Manus had no raw media, so audio numbers are estimates (see the study README).
