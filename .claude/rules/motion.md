---
paths:
  - "projects/**/hf*/**"
  - "projects/**/*.html"
  - "templates/**"
---
# Motion rules (load only when touching compositions)
- HyperFrames/GSAP: ONE paused timeline, seekable; every tween `fromTo`; late entrances start at opacity 0; exits `immediateRender:false`; no CSS transitions, no rAF loops, no unseeded random.
- Morph by animating width/height/border-radius, never scale-stretch (warps corners). No linear, no default ease; asymmetric fast-out/long-settle. Stagger total ≤ 0.5 s. No dead stops: overlap camera/card moves 2–3 frames at 30 fps.
- Layout law (owner feedback): everything centred on the 1080 axis; hero cards 720 wide; big type; captions bottom-anchored y=1250; never a flat colour block — use real photo/texture.
- Verify: `plugin-cli.mjs check`, `snapshot`, look at the stills; render with the Bash tool's `run_in_background`; QC with `tools/qc.py`.
- Doctrine: `knowledge/05`, `knowledge/15`, skill `motion-design-recipes`, `playbooks/voiceover-led-film.md`.
