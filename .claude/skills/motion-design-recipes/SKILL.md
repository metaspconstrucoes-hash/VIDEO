---
name: motion-design-recipes
description: Apple-style / premium UI motion recipes for HyperFrames+GSAP (card intros, shape morphs, kinetic type, camera rigs, transitions, easing, stagger, glass, glow). Use when building or critiquing any animated title, card, transition or product shot, or when asked for an "Apple style" or "expensive-looking" edit.
---
# Motion design recipes
1. Read `knowledge/15-apple-style-motion-and-sfx-from-tutorials.md` (looks, 10 motion rules, V/D/U labels) and `knowledge/05-motion-design.md`.
2. Recipes (GSAP, 30 fps unless A/B'd at 60): card intro = y 40→0, scale .9→1, opacity 0→1, 0.35 s, `power4.out`, children stagger 0.067 s; morph = tween width/height/borderRadius (0.45–0.65 s, `cubic-bezier(.76,0,.24,1)`), content cross-fades; word reveal = split words, y 24→0, opacity, stagger .05, `power3.out`; button press yoyo scale .85; camera = nested `#pan>#tilt>#dolly` with overlapping tweens; transition = blur 0→12→0 at peak velocity + match cut at peak speed; glass = `backdrop-filter:blur(18px)` + white 28 % border.
3. Templates (when present): `templates/motion/` (eases.js, card-stack, shape-morph, imessage-chat, camera-3d, transitions, kinetic-type). If absent, build from the recipes and add the result there.
4. Check: render stills/contact sheet and LOOK; sample position-vs-time of the hero element (`tools/reverse/`); no static element > 1.5 s; ≤ 3 big movers at once.
5. Log failures to `memory/errors.md`, wins to `memory/lessons.md`. Brand: METASP blue gradient, never Apple blue.
