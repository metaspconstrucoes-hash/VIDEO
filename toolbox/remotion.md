# Remotion — React → video

- Source: github.com/remotion-dev/remotion · remotion.dev · skills from `packages/skills` (v4.0.550).
- Licence: free for individuals, for-profits with ≤ 3 employees, non-profits, evaluation. **Companies above
  that need a Company License.** Check before using it for a client or for the owner's company (`remotion-license`).
- Skills here: `remotion-best-practices` (router — read first), `remotion-create`, `remotion-markup`
  (content/animation/effects), `remotion-interactivity` (Studio-editable structure), `remotion-elements`
  (ready components), `remotion-captions`, `remotion-maps`, `remotion-multimedia` (Mediabunny),
  `remotion-render` (MP4, stills, OpenTimelineIO), `remotion-studio`, `remotion-docs`, `remotion-upgrade`,
  `remotion-saas`, `remotion-license`. Plus iArt's `remotion-video`.

```bash
npx create-video@latest my-video     # or follow remotion-create
npx remotion studio                  # preview
npx remotion render <CompId> out/video.mp4
```
- Use when: React codebase, data-driven batches (one template × many records), Elements ecosystem.
- Port to HyperFrames with `remotion-to-hyperframes` if the licence is an issue.
