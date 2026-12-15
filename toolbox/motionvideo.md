# MotionVideo (motionvideo.xyz) — gallery, Moves, MCP

- Free: gallery of AI-made motion videos with the creator's prompt, model, stack, colours; public Move
  explanations; read-only JSON API (`/api/catalog/`, `/api/moves/`, search, facets) listed in /llms.txt; MCP
  server `https://mcp.motionvideo.xyz/mcp` (catalog tools free, OAuth).
- Pro (paid): copy-ready Move prompts, Template prompts, the MotionVideo skill pack. Terms forbid bulk
  redistribution and using them to train models. **Not stored here; never invent them.**
- In this repo: `prompts/motionvideo/GALLERY.md` (1,061 entries), `catalog.json`, `MOVES.md` (120 moves, 10
  families), refreshed by `python3 tools/fetch_motionvideo.py`. Credit @handle + link when reusing a prompt.
- Claude Code plugin: `claude plugin marketplace add motionvideohq/motionvideo-plugins` → `/plugin install motionvideo@motionvideo`.
