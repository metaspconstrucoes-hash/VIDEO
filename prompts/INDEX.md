# Prompt libraries

1,764 real prompts behind code-made videos, plus 120 named motion techniques. Use them for ideation,
reference and prompt patterns; adapt to the brief; **credit the creator** (@handle + link) when you reuse one.

| Library | Size | Files | Licence |
| --- | --- | --- | --- |
| awesome-opus5-5-videos | 703 prompts (496 full) | `awesome-opus5-5/prompts/*.md`, `awesome-opus5-5/videos.json` | MIT (repo); prompts belong to their authors |
| MotionVideo gallery | 1,061 entries (1,036 with prompt) | `motionvideo/GALLERY.md`, `motionvideo/catalog.json` | Free gallery; prompts belong to their creators |
| MotionVideo Moves | 120 techniques, 10 families | `motionvideo/MOVES.md`, `motionvideo/moves-public.json` | Public explanations only; Pro prompts NOT included |

Search: `python3 tools/prompt_search.py "<words>" [--category kinetic-type] [--tech gsap] [-n 10] [--full]`
Stats: `python3 tools/prompt_search.py --stats` · Refresh MotionVideo: `python3 tools/fetch_motionvideo.py` ·
Refresh awesome-opus5: `python3 tools/vendor_sync.py --only awesome-opus5-5-videos`.

How to turn a gallery prompt into our prompt: keep its intent words and constraints (length, aspect, "go all
out"), replace subject/brand/copy with the brief's, add our doctrine (current direction, transition vocabulary,
safe zones, end card), and log what changed in the project's `prompts.md`.
