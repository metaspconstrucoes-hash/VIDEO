# 10 — AI generation: video, image, voice, music

## 1. When to generate vs. when to code vs. when to shoot

| Need | Best route |
| --- | --- |
| Typography, UI, charts, diagrams, logos, precise brand layout | **Code** (HyperFrames/Remotion) — deterministic, editable, exact |
| Real product, real people, real building, testimonials | **Shoot** (or the client's footage) — truth and trust |
| Impossible/expensive shots, atmospheric b-roll, concept visualisation, storyboards | **Generate** (AI video/image) |
| Archive/documentary | Public-domain photos + code camera (`cinematic-film`) |

Never generate a fake testimonial, a fake real person, or footage that misrepresents the actual product or
building. Label AI-generated material where platform rules or law require it.

## 2. The video prompt formula (works across Veo, Kling, Sora, Runway, Seedance, LTX)

`[shot size + angle] of [subject + specific details], [action — one verb, present tense],
in [location + time of day], [lighting], [camera movement], [lens/look], [mood/colour], [duration/pace]`

Example: "Low-angle wide shot of a newly finished white residential tower with glass balconies, a crane
lowering the last beam, at golden hour, warm side light with long shadows, slow drone rise revealing the
city behind, 24 mm lens, crisp commercial look with warm highlights, 5 seconds, steady."

Rules
- One action per clip. Chain clips in the edit, not in one prompt.
- Name the camera move explicitly (see `03-cinematography.md`); otherwise the model drifts.
- Image-to-video with a style frame gives brand consistency; text-to-video for exploration.
- Generate 4–8 takes, select like a DP: hands, faces, text, physics, perspective lines (buildings bend!).
- AI text in frame is unreliable: add all text in code/post.
- Keep a prompt log in `projects/<slug>/prompts.md` (model, seed, settings, take chosen) for reproducibility.

## 3. Image generation (style frames, stills, plates)

FLUX (`flux-best-practices`, `bfl-api`): structured prompts, hex colours for brand palettes, multi-reference
for consistency. Generate at the delivery aspect. Upscale before animating.

## 4. Voice

ElevenLabs (`elevenlabs`) for final VO: pick voice by casting brief (age, warmth, authority, accent — PT-BR
native voices for Brazil). Stability ~0.4–0.6 for natural ads. Local espeak-ng/`say`/piper only for scratch timing.

## 5. Music

ACE-Step (`acestep`, local GPU) or ElevenLabs Music: prompt with genre + BPM + mood + instrumentation +
structure ("intro 4 bars, build, drop at 0:08, button ending at 0:15"). Check commercial-use terms of each model.

## 6. Prompt libraries in this repo

- `prompts/awesome-opus5-5/` — 703 prompts behind viral code-made videos (motion graphics, explainers, 3D, games).
- `prompts/motionvideo/GALLERY.md` — 1,061 gallery entries with the creator's prompt, model, stack, colours.
- `prompts/motionvideo/MOVES.md` — 120 named techniques (public explanations).
- `prompts/INDEX.md` — how to search them (`tools/prompt_search.py`).

## 7. Providers & keys

Gateways used by vendored skills: HeyGen (`HEYGEN_API_KEY`), fal.ai (`FAL_KEY`), Google (`GEMINI_API_KEY`),
ElevenLabs (`ELEVENLABS_API_KEY`), BFL (`BFL_API_KEY`), Azure Speech. Keys are added by the owner as cloud
environment secrets — never written in the repo. Estimate cost before generating; log spend in the project log.
