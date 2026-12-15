# HyperFrames (HeyGen) — HTML → deterministic MP4

- Source: github.com/heygen-com/hyperframes (Apache-2.0) · docs hyperframes.heygen.com
- What: write HTML/CSS/JS + seekable GSAP timelines, render frame-exact MP4. No React. Built for agents.
- Skills here: `hyperframes` (entry: render contract, work loop), `hyperframes-cli`, `hyperframes-registry`
  (~450 blocks: transitions, titles, kinetic type, captions, charts, maps, 3D, camera moves),
  `reverse-any-video`, `media-use`, `style-sampling` (5 proven series styles), `slideshow`, `figma`,
  `remotion-to-hyperframes`, and the house motion doctrine: `motion-doctrine`, `cut-the-curve`,
  `seam-craft`, `oversized-cursor`, `captions-overlay`, `changelog-video`.
- Requirements: Node 22.19+ and FFmpeg (both present). Chromium is pre-installed in this container.

```bash
npx hyperframes init my-video && cd my-video
npx hyperframes preview          # live preview
npx hyperframes render           # MP4
npx hyperframes add <block>      # registry block as editable source
```
- Studio app / browser editor and an MCP connector exist (HeyGen account). Cloud render and AWS Lambda for scale.
- House rules: read `motion-doctrine` before composing; write `ledger.json` for seams; opaque `#root` background.
- Field notes: see memory/lessons.md and memory/errors.md (search "hyperframes").
