# Toolbox — what each tool is for, and when to pick it

Every tool the owner provided, resolved to its source, read, and placed. Status column = what is
true in this repo/container today. "Installed on demand" = `bash tools/setup.sh <name>`.

| Tool | Kind | Best at | Pick it when | Avoid when | Licence | Status here | Page |
| --- | --- | --- | --- | --- | --- | --- | --- |
| HyperFrames (HeyGen) | HTML/GSAP → MP4 renderer + 15 skills + ~450 registry blocks | Motion graphics, launch films, kinetic type, captions, charts, remakes | Default for any code-made video | You need live-action editing only | Apache-2.0 | Skills vendored; CLI via `npx hyperframes` | [hyperframes.md](hyperframes.md) |
| Remotion | React → MP4 renderer + 14 official skills | Data-driven/templated video, React teams, Elements library | Project already React; batch per-record renders | Company > 3 employees without a licence | Remotion License | Skills vendored; installed per project | [remotion.md](remotion.md) |
| ffmpeg-skill | FFmpeg toolkit (40+ scripts) | Cut, reframe, captions, loudness, platform export, checks | Any real footage / any delivery | — | MIT | Vendored with scripts (stdlib, works now) | [ffmpeg-skill.md](ffmpeg-skill.md) |
| Cinematic Skill | Python/Skia film engine | Narrated documentary on one designed world, VO-timed | History, founder story, "Vox-style", archive photos | Live-action footage pieces | MIT | Vendored; `pip install -r` on demand | [cinematic-skill.md](cinematic-skill.md) |
| OpenMontage | Full agentic production system (13 pipelines) | End-to-end from idea → research → assets → render, with approval gates | Big multi-provider productions; reference-video remakes; podcast repurpose | Quick single edits | AGPL-3.0 | 17 skills + library vendored; app installed on demand | [openmontage.md](openmontage.md) |
| earshot | Offline SFX synthesis + listening | UI sounds, foley, ambience, motion SFX; "hearing" audio for the agent | No recording at hand; need to judge audio | You need a specific real recording | MIT | Skills vendored; `pip` on demand | [earshot.md](earshot.md) |
| Real SFX (Clipwing) | Real-recording sound design | Frame-exact SFX on motion videos, 78 CC0 UI sounds bundled | Motion graphic/promo needs real SFX | — | none upstream (private use) | Vendored | [real-sfx.md](real-sfx.md) |
| Openverse API | Search CC/PD audio & images | Licensed SFX/music/images with attribution | A specific sound, licence recorded | Bulk (rate-limited anonymous) | API terms; per-item CC | `tools/openverse_sfx.py` | [openverse.md](openverse.md) |
| Mixkit | Licensed real music + SFX (free) | Real recordings and one music track for ads/social | Any ad that needs real sound fast | — | Mixkit Free licences (no redistribution, no TV for music) | `projects/metasp-reels-001/hf/assets/audio/fetch.py` | [mixkit.md](mixkit.md) |
| VideoLingo | Subtitle + translation + dubbing app | Netflix-grade subs, translation with terminology, dubbing | Localising a video (PT-BR/EN/ES…) | Lip-sync needed (use HeyGen translate) | Apache-2.0 | Installed on demand (`uv run start.py --api`) | [videolingo.md](videolingo.md) |
| AutoClip | Long video → clips app + MCP | Podcasts/interviews/streams → shorts with reframing, captions, covers | Repurposing long form at scale | Designed ads | MIT | Skills vendored; `uvx autoclip-mcp` | [autoclip.md](autoclip.md) |
| Motion Skills (iArt) | 10 motion skills | Principles, art direction, explainers, charts, lower thirds, b-roll | Directing or drawing motion in canvas/Remotion | — | MIT | Vendored | [motion-skills.md](motion-skills.md) |
| reanimate | Reverse-engineer animations | Clone a web/video animation frame by frame and prove the match | "Make it move like this" | Login-gated pages, YouTube direct | MIT | Vendored; needs Bun (present) | [reanimate.md](reanimate.md) |
| MotionVideo | Gallery + Moves vocabulary + MCP | 1,061 real prompts, 120 named techniques | Ideation, references, vocabulary | — | Free gallery; Pro prompts excluded | `prompts/motionvideo/` | [motionvideo.md](motionvideo.md) |
| awesome-opus5-5-videos | Prompt collection | 703 prompts behind viral code videos | Ideation, prompt patterns | — | MIT | `prompts/awesome-opus5-5/` | [awesome-opus5.md](awesome-opus5.md) |

## Decision flow

1. **Is there footage?** → `ffmpeg-skill` (+ `video-understand` to see it, `talking-head-b-roll` for graphics on top).
2. **Is it designed motion (type, UI, charts, product)?** → HyperFrames (default) or Remotion (React/templated).
3. **Is it a narrated story over images?** → `cinematic-film`.
4. **Is it one long video into many shorts?** → AutoClip.
5. **Is it another language?** → VideoLingo (subs/dub) or `video-translate` (lip-sync, paid).
6. **Copy a reference's feel?** → `reverse-any-video` / `reanimate` / `style-sampling`.
7. **Then always:** sound pass (`real-sound`/`real-sfx`/`earshot`) → captions → `tools/qc.py` → delivery.
