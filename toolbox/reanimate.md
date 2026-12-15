# reanimate — reverse-engineer any animation, prove the match

- Source: github.com/NiazMorshed2007/reanimate (MIT). Skill: `reanimate`.
- What: records the reference (live URL, screen recording, mp4/gif, Lottie) in headless Chromium — video,
  frames, CSS/WAAPI animations, per-element tracks, optional WebGL/WebGPU/canvas GPU calls (`--gl`) — writes a
  spec, rebuilds it in your stack (CSS, Framer Motion, GSAP, three.js), records the copy and compares timing,
  easing and pixels; iterates 2–5 rounds. "Clone" = motion match; "match exactly" = ≤ 2% mean pixel mismatch.
- Requirements: Bun ≥ 1.1 (present), macOS/Linux. First run downloads static ffmpeg + Chromium (~250 MB).
- Limits: no login-gated pages, no YouTube/Loom URLs (use a screen recording); springs fitted from overshoot/settle.
- Use: `/reanimate the hero entrance on https://example.com, into components/Hero.tsx`.
