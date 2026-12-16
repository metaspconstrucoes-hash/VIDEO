# 15 — Apple-style motion & SFX craft (from 14 tutorials)
Source: `training/inbox/youtube-study-2026-12-16/` (read its README first for reliability). Labels: **V** stated by a tutor in the transcript · **D** our engineering default · **U** unverified/inferred (Manus estimate). Videos are After Effects (60 fps comps); we render HTML+GSAP, so values are translated, not copied.

## A. Apple-style look (V unless noted; V3, V1, V2, V13, V14)
- Ground: white / very light grey, or near-black (#0B0B0D rather than #000 — Deep Glow bands on pure black, V8). Layout centred, generous whitespace (V3). Rounded corners always; shapes driven by nulls.
- Type: SF Pro Display Bold for titles, Regular/Medium for small text (V3). Our substitute: Inter/Manrope/Sora (licence-safe) (D). Brand text colours: keep METASP blue gradient, not Apple blue.
- Glassmorphism (V3 recipe): shape layer + backdrop blur; duplicate with white stroke, blend Overlay ~30 % opacity. CSS: `backdrop-filter: blur(18px); background: rgba(255,255,255,.14); border:1px solid rgba(255,255,255,.28)` (U values, V idea). Drop shadows very subtle (V3).
- iMessage props: #007AFF bubble on #E5E5EA (seen in frames, V13/V10).
## B. Motion rules
1. **Morph by animating size + border-radius, never scale-stretch** (V2, V9, V13) → GSAP `width/height/borderRadius`.
2. **Never default Easy Ease / linear** (V1, V3, V5, V8, V14). Asymmetric fast-out / long-settle curves; tutors' Flow/Motion-4 curves quoted in the analyses: (0.85,0.01,0.15,0.99), (0,0.75,0,0.99), (1,0.01,1,0.25) — values read from AE UI screenshots (U±).
3. **Card intro = position + scale + opacity with ~5-frame spacing, inner items ~4 f stagger, bounce** (V13; at 60 fps ≈ 83 ms / 67 ms). At our 30 fps use 2–3 f.
4. **Word-by-word text reveal** (V3): animator Opacity 0 + Position 100, range selector Based On Words, Shape Ramp Up, Ease High −50, Ease Low 100, Offset −100→100 → GSAP `from(words,{y,opacity,stagger})`.
5. **Dynamic-Island bar morph** 8–10 f at 60 fps ≈ 0.13–0.17 s (V13). **Match cut at peak rotation speed** (V13). **Fast Box Blur 15→0 matte wipe** (V13). **Text exploder + 2-null scroll rig** (V13).
6. **No dead stops** in camera moves: overlap keyframes across stacked nulls; max 2 keys per null, parent Null1→Null2→Null3 (V5, V11). GSAP: nest `#pan > #tilt > #dolly` with overlapping tweens.
7. Master null with slow drift/rotation under everything (V1, V2, V13).
8. Cursor click: button press yoyo ~0.85 scale (V14, 5–10 f).
9. Motion blur on for fast moves (V-many; AE 180° shutter). GSAP has none → deterministic directional blur ∝ velocity (D; template pending).
10. 60 fps is the tutors' standard "buttery" claim (V2). Our default 30 fps; **test 60 fps on UI-card scenes** (render ×2, size ×~1.6; keep ≤ 7 MB with CRF; owner prefers light files) (D, to be A/B'd).
## C. Sound design rules (V4, "Everything I Know About Sound Design", NaughtyyJuan — Premiere Pro)
1 No SFX beats trash SFX. 2 Do SFX last; use 1–3 placeholders while cutting. 3 Every SFX matches a visual event; watch repeatedly. 4 Never too loud; balance by ear/frequency. 5 Don't saturate — let it breathe. 6 Monitor on wired headphones (Bluetooth latency breaks sync). 7 Swishes are the workhorse for fast transitions. 8 **Centre the swish's loudest peak on the midpoint of the visual transition, not the clip start.** 9 **Stack 3–5 layers (paper + wind + digital glitch) instead of hunting one perfect sound**, trims ≈ −5 dB per layer (the only dB figure stated). 10 Use real UI sounds (typing) cut to bursts. 11 Audition, delete what doesn't fit, **check the mix on a phone** before final. Tools used: Lowpass for muffled/underwater intros, Pitch Shifter (extremes sound robotic; music masks it), Rate Stretch to fit SFX length to motion, volume keyframes.
- Our implementation consequences (D): swish peak ↔ transition midpoint in `mix_film.py` (today we align onset); layers per hit = 3 (sub / body / air); a low-pass "muffled" state before a reveal; per-cue gain −5 dB steps; phone-speaker check via 300 Hz high-pass + mono preview.
- **Not stated by tutors (do not cite as sourced):** VO −12…−6 dB, music −24…−18 dB, pitch ±3–8 %, onset −20…−60 ms. Keep our own EBU/ITU-based numbers (knowledge/06 §9) until real files are measured.
## D. Cheap-look list (V): default easing; unlinked scale distorting rounded rectangles; glow on pure black; dead stops; silent UI transitions or un-layered repeated stock clicks; crowded edges/mixed fonts.
## E. Outstanding
Measure real audio/picture from the files (owner's computer needed); build `templates/motion/` (card-stack, shape-morph, imessage, camera-rig, transitions, kinetic-type, eases.js, motion-blur.js) and `tools/sound/` upgrades; Perplexity prompt #3 asks for code (prompts/research/perplexity-apple-style-motion-files.md).
