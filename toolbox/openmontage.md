# OpenMontage — agentic video production system

- Source: github.com/OpenMontageInc/OpenMontage (README still says calesthio/OpenMontage; the org moved). **AGPL-3.0.**
- What: turns a coding agent into a production studio: research → script → asset generation → edit →
  composition, with a live "Backlot" storyboard, approval gates, cost estimates, provider scoring and
  self-review (ffprobe, frame sampling, audio levels, subtitle checks).
- 13 pipelines (`library/openmontage/pipeline_defs/`): animated-explainer, animation, avatar-spokesperson,
  character-animation, cinematic, clip-factory, documentary-montage, hybrid, localization-dub,
  podcast-repurpose, screen-demo, talking-head (+ framework-smoke).
- Craft guides worth reading even without the app (`library/openmontage/skills/`):
  creative/commercial-product-video, short-form, long-form, storytelling, typography, sound-design,
  video-gen-prompting, broll-planning, cinematic, video-editing; meta/taste-direction, reviewer,
  creative-intake, checkpoint-protocol, voice-performance-director, video-reference-analyst.
- Vendored as Claude skills: video-understand, video-download, ai-video-gen, ltx2, acestep,
  playwright-recording, manim-composer, manimce-best-practices, visual-style, elevenlabs,
  video-translate, avatar-video, create-video, lottie-bodymovin, framer-motion, flux-best-practices, gsap-react.
- Install the app: `bash tools/setup.sh openmontage` (clones to ~/OpenMontage, `make setup`). Keys go in its
  `.env` (FAL_KEY, ELEVENLABS_API_KEY, …) — from environment secrets, never committed.
- Starting from a reference: "Here's a Short I love. Make something like this about X." → it analyses pacing,
  hook, structure; proposes 2–3 concepts with cost before generating.
