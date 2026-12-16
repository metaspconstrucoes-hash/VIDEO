# Perplexity prompt #3 — Apple-style motion + sound as real FILES (copy everything inside the block)
Why: the 14 owner-supplied YouTube tutorials (list + titles: `training/inbox/youtube-links-2026-12-16.md`) cannot be streamed from the agent's machine. This prompt asks Perplexity for the same techniques as working code the agent can drop into `templates/` and `tools/sound/`. Answers go to `training/inbox/perplexity-3-*`; code is tested by the agent before it is promoted.

```
You are helping build an AI video agent that makes premium ads and explainer videos WITHOUT After Effects. Its render engine is HTML + CSS + GSAP 3 (all GSAP plugins are free now: CustomEase, MorphSVGPlugin, Flip, SplitText, MotionPathPlugin), captured frame by frame into MP4 at 30 fps; audio is built with ffmpeg, sox and python (numpy/scipy). Canvas 1080x1920 (9:16) and 1920x1080 (16:9). Every animation must be ONE paused GSAP timeline that can be seeked to any time (deterministic: no Math.random without a seed, no CSS transitions, no requestAnimationFrame loops, no external network at render time).

I need ACTUAL FILES, not advice. Output each file as a separate code block with its file path as the first line comment (e.g. // templates/motion/apple-card-pop.html). Every file must be complete and run as-is. Numbers over adjectives. Mark every claim VERIFIED (with source URL) or ESTIMATED. Never invent a source.

STUDY MATERIAL (After Effects tutorials; find their transcripts, descriptions, chapter lists, written breakdowns, project-file notes or articles about them; tell me which you could actually read):
1 https://youtu.be/5qnyhO-oTew  Smooth Apple Style Animation - Trendy UI Animation (FLIMLION VisualFX)
2 https://youtu.be/cpQzSKuEAkM  Learn Apple Style Motion Graphics in 20 minutes (Bart_VFX)
3 https://youtu.be/5j4HmfgPCDI  The Ultimate Apple Style Animation Guide (NaughtyyJuan)
4 https://youtu.be/DJFQpmqAZ0U  Everything I Know About Sound Design (NaughtyyJuan)
5 https://youtu.be/QmXThvJSwCY  Master Camera Movements in After Effects 2026 (NaughtyyJuan)
6 https://youtu.be/ITc6ynMsW7w  10 After Effects Transitions You NEED to Know (NaughtyyJuan)
7 https://youtu.be/Z9mzdyHwax4  Everything I Wish I Knew Before Becoming an Editor (NaughtyyJuan)
8 https://youtu.be/jjP9H4tbrMs  Effect Ideas That Make Your Edits Look EXPENSIVE (NaughtyyJuan)
9 https://youtu.be/y5Q-AhxPh9A  Apple Style UI Shape Morphing Tutorial (NaughtyyJuan)
10 https://youtu.be/l4YUtf3aH54 ULTIMATE Text Message Animation + 3D iPhone Tutorial (NaughtyyJuan)
11 https://youtu.be/3sxjU3tZl4M Smooth 3D Camera Movements (NaughtyyJuan)
12 https://youtu.be/eTThmGkSWXU 3D Text Tutorial In After Effects (NaughtyyJuan)
13 https://youtu.be/mio5uSxh61o how to get disgustingly good at the apple style (dnyxstudios)
14 https://youtu.be/SB8JBPvtWvA Apple-Style UI Motion Graphics - Recreate Creatoroly Project (Mhd Labs)

PART 1 — KNOWLEDGE (markdown file knowledge/apple-style-motion.md)
a) Per video: the concrete techniques taught (effects used, keyframe values, graph-editor settings such as ease influence %, speed graph shape, durations, motion-blur shutter angle, layer stack). If you could not read a video, say so; do not guess its content.
b) After Effects → GSAP translation table: AE Easy Ease (33.33% influence), 50/60/75/90/100% influence, "speed graph spike" profiles, overshoot/bounce expressions, Motion Blur 180 deg, Drop Shadow, Gaussian Blur, CC Light Sweep, 3D camera with depth of field, Turbulent Displace, Echo, Shape Morph via paths → the exact CSS/GSAP equivalent (cubic-bezier numbers or CustomEase path strings).
c) The Apple style spec with numbers: background colours, card radius (px at 1080 wide), shadow recipe (layers, blur, spread, opacity), glass/blur (backdrop-filter values), font stack (SF Pro alternatives on Google Fonts: Inter, etc.), weights, tracking, gradient text stops, typical durations (enter, hold, exit), stagger, scale-from values, how much overshoot, how many elements move at once, pacing per scene.

PART 2 — MOTION TEMPLATES (each a standalone HTML file using GSAP from a local path ./gsap/gsap.min.js; a top-level config object; window.__timeline = the paused master timeline; 1080x1920)
1 templates/motion/apple-card-stack.html — white UI cards (notification, payment, message, calendar) enter with blur-to-sharp + scale + soft-shadow growth, tilt in 3D perspective, stagger, then stack.
2 templates/motion/shape-morph.html — rounded rectangle → pill → circle → app-widget morph (MorphSVG or border-radius/size tween) with content crossfade, like Apple Dynamic Island.
3 templates/motion/imessage-chat.html — iMessage bubbles typing indicator, bubble pop with tail, scroll-up, inside a 3D-tilted iPhone frame drawn in CSS.
4 templates/motion/camera-3d.html — "3D camera" fake: parent container with perspective, dolly-in, orbit, push-through layers with depth-of-field blur by distance, parallax ratios.
5 templates/motion/transitions.html — 10 transitions as reusable functions (zoom-through, whip pan with directional blur, mask wipe, shape-reveal, match-scale, glitch slice, light sweep, blur dissolve, card flip, ink/liquid) each with a duration parameter, to be inserted between two scene divs.
6 templates/motion/text-3d.html — extruded/chrome 3D headline with CSS (layered text-shadow or stacked layers), light sweep, letter-by-letter reveal using SplitText.
7 templates/motion/kinetic-type.html — Apple keynote kinetic typography: word-by-word, gradient words, mask reveals, number count-up.
8 templates/motion/eases.js — a library of named eases (appleOut, appleInOut, snappyOut, softSpring, overshoot10, AE_EasyEase_33/75/90) as CustomEase definitions with a comment showing the AE settings each reproduces.
9 templates/motion/motion-blur.js — deterministic motion blur for GSAP (sub-frame sampling or directional blur proportional to velocity), with the math explained.

PART 3 — SOUND DESIGN (from video 4 and pro practice)
a) knowledge/sound-design-rules.md: the rules taught (layering, when to use whoosh vs swoosh vs riser vs hit vs UI click, pitch/tempo matching, placing sounds slightly before the visual, levels in dB relative to music and voice, EQ, reverb choices, silence), with numbers.
b) tools/sound/sfx_synth.py: python (numpy, scipy, soundfile only) that SYNTHESIZES, at 48 kHz stereo, broadcast-quality: UI tap/click (3 variants), soft pop, whoosh (length + direction + pitch params), swoosh for card motion, riser (2/4/8 bar at given BPM), impact/hit with sub layer, reverse cymbal, glitch, shimmer/sparkle, notification ding tuned to a given key, typing-indicator sound, message send/receive sounds (original, not copies of Apple sounds). Each function returns a numpy array; include a main() that renders all to WAV, normalizes each to a stated peak, and prints spectral centroid and LUFS.
c) tools/sound/auto_sfx.py: given a JSON list of visual events [{t, type, intensity, pan}] and a music file, place the right SFX (with variations: ±2 semitones, ±5% time, ±1.5 dB), set lead offsets per type (e.g. whoosh peak on the cut, click 0-20 ms early), sidechain-duck the music, and write a mix WAV + a cue report. ffmpeg or numpy, no DAW.
d) A list of FREE SFX/music libraries usable in commercial ads, with exact licence name and link (CC0 preferred), and which ones have Apple-style UI sounds.

PART 4 — QC
templates/motion/README.md explaining how each template is configured, and a checklist of 12 measurable tests (e.g. no frame where two big elements move in opposite directions, every ease is from the library, every enter has a matching SFX within ±1 frame).

Deliver in order PART 1 → 4. If the answer is too long, stop at a whole file and write "CONTINUE FROM: <next file>" so I can ask you to continue. No placeholder code, no "// add more here".
```

## After the answer
1. Paste into `training/inbox/perplexity-3-<n>.md` (strip any pre-signed URLs).
2. Run every file: render templates through HyperFrames `check`/`snapshot`; run `sfx_synth.py` and measure (ebur128, centroid). Fix, then promote to `templates/motion/` and `tools/sound/` with V/D/U labels.
