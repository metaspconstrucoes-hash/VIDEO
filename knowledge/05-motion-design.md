# 05 — Motion design: timing, easing, choreography

Synthesis of the 12 principles, the HyperFrames motion doctrine (`motion-doctrine`, `cut-the-curve`,
`seam-craft`), iArt (`animation-principles`, `motion-art-direction`) and MotionVideo's public Moves
vocabulary (`prompts/motionvideo/MOVES.md`, 120 named techniques in 10 families). Read the skills for
code; this page is the director's checklist.

## 1. Twelve principles, as they apply to motion graphics

| Principle | In UI/type/product motion |
| --- | --- |
| Squash & stretch | Pressed buttons, landing chips, mascots. Preserve volume: scaleX ≈ 1/scaleY. Squash from the contact point |
| Anticipation | A small pull-back (2–6% / 80–150 ms) before a big move tells the eye where to look |
| Staging | One hero per moment; dim, blur or shrink everything else |
| Straight-ahead vs pose-to-pose | Code = pose-to-pose (keyframes); add overlap for life |
| Follow-through & overlap | Children settle after the parent; trailing elements lag 40–120 ms |
| Slow in / slow out | Every move eases. Linear only for mechanical/continuous motion (tickers, spinners) |
| Arcs | Natural things move on curves; translate x and y with different eases to get an arc |
| Secondary action | Shadow, reflection, a particle, a sound — supports, never competes |
| Timing | Weight = time. Small/light = fast (150–300 ms); large/heavy = slow (500–900 ms) |
| Exaggeration | Push poses 10–20% further than "real" — the screen flattens energy |
| Solid drawing | Consistent perspective, light direction and depth across the film |
| Appeal | Clear silhouettes, good shapes, restraint |

## 2. Easing — the house table

| Intent | GSAP | CSS cubic-bezier |
| --- | --- | --- |
| Entry (arrive and settle) | `power3.out` / `expo.out` | `(0.16, 1, 0.3, 1)` |
| Exit (leave with intent) | `power3.in` / `power4.in` | `(0.7, 0, 0.84, 0)` |
| Move on screen (A → B) | `power2.inOut` / `power3.inOut` | `(0.65, 0, 0.35, 1)` |
| Overshoot entry (playful) | `back.out(1.4–1.7)` | `(0.34, 1.56, 0.64, 1)` |
| Seam (cut mid-motion) | exit `power4.in` + entry `power4.out` (same distance/duration) | — |
| Mechanical/continuous | `none` (linear) | `linear` |

Banned as defaults: `bounce.out`, `elastic.out` (they read as cheap unless the brand is a cartoon).
Similar elements share one ease + duration — never a unique pair per element.

## 3. Durations (at 30 fps)

| Element | Duration |
| --- | --- |
| Micro (icon, chip, tick) | 150–250 ms (5–8 frames) |
| Single text/element entry | 400–800 ms |
| Exit | ≈ 75% of the entry |
| Stagger between siblings | 30–80 ms; total cascade ≤ 500 ms |
| Camera push (dolly-in) | 1.2–2.5 s, scale 1.1–1.3×, interpolate scale in log space |
| Hold to read text | 0.4 s per word + 1 s; logo end card ≥ 1.5 s |
| Stillness before climax | 0.3–0.75 s |

## 4. The seam law (multi-scene films) — summary of `motion-doctrine`

1. **Vector law**: scene A's exit decides scene B's entry — same axis, same direction, matched speed,
   cut mid-motion on both sides. On Z, direction = sign of scale change (push grows, pull shrinks).
2. **The current**: one dominant direction for the whole film (default LEFT). Up = elevation/conclusion,
   Z-forward = deeper into the thought, Z-back = arrival/payoff, scale-burst = leaving a world. Spend
   reserved vectors on meaning only. No ping-pong.
3. **Carriers**: hand an object across the cut (cursor, card that docks, word group). Never a crossfade.
4. **Causal motion**: click → squash → release → flight → impact → recoil → reveal. Effects start ON the
   causing frame.
5. **No idle wobble**: no breathing/floating loops to fill time. Every second is owned by a route —
   staged reveals, camera with intent, sequenced UI life, animated sequences, cursor-led action.
6. **2–3 transition types per film**, repeated. Default boundary: cut-the-curve in the current's direction.
7. **Ledger first**: write `ledger.json` (one row per seam) before authoring; verify with the seam gate.

Key numbers: partial travel ≈ 12% of frame (230 px @1920); zoom-through exit 1→1.2 / entry 0.75→1 with
10 px blur on text (18–20 px on full-frame surfaces); waterfall stagger 0.022 s per word; opaque stage
ground (`#root{background:#000}`) or seams flash white.

## 5. Kinetic typography

- Animate by word or line, not by letter, unless the letter IS the idea (≤ 1 effect per film).
- Big words for the idea, small words for the connective tissue. Max 3 type sizes per frame.
- Text moves with the current; emphasise with scale/weight/colour change on the spoken word.
- Never animate legibility away: text is fully readable for its whole hold.

## 6. Camera in code

The camera is one transform on a world container. Keep HUD layers (captions, logo bug, grain) OUTSIDE the
world. Establish wide → travel → arrive on the subject. End moves with a settle, never a hard stop.
Don't push past a screenshot's native resolution (it goes soft) — capture UI at 2× device scale.

## 7. Texture & finish (the "premium" layer)

Film grain 2–4% (static per-frame noise, not a looping 1 s tile), subtle vignette (10–20%), light leaks
only at chapter boundaries, motion blur on fast moves (shutter-angle 180° equivalent), consistent shadow
direction, chromatic aberration ≤ 1 px and only on impacts.

## 8. Families of Moves (MotionVideo public vocabulary — names to use in briefs)

timing · type · transitions · ui · vector · generative · camera · texture · data · sound (12 each).
Look up any named move in `prompts/motionvideo/MOVES.md` for its explanation, numbers and mistakes.
