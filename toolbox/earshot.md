# earshot — sound effects (and ears) for agents

- Source: github.com/Leonxlnx/earshot (MIT, Leon Lin). Three short links pointed here. Skills: `earshot`, `real-sound`.
- `earshot make "<words>"` renders a new take from a catalogue of 922 designs in 384 families (UI, foley,
  ambience, game, drums, film/motion effects); `earshot build` makes missing sounds from recorded parts via
  JSON recipes (99 in the cookbook); listening extra describes/compares/ranks audio and reviews a film's
  soundtrack second by second; film sound bank (252 SFX as code), kits, `forge`, `fit`. MCP server with 20 tools.
- `real-sound` skill: premium soundtracks from REAL licensed recordings — cue list from the picture, sourcing
  (Freesound/Mixkit/composer libraries) with licence checks, music edit at bar lines, deterministic JSON mixer,
  measured QA (clicks, masking, harshness, sync, loudness), critique, mastering, credits, mux.
- Install: `pip install "earshot @ git+https://github.com/Leonxlnx/earshot"` (CPU, ~350 MB). Listening:
  `pip install torch --index-url https://download.pytorch.org/whl/cpu` then `earshot[listen,mcp]` (~2.2 GB models).
  The PyPI name `earshot` is another project — install from GitHub.
- Use the listening extra whenever you must judge audio you cannot hear. Never describe a sound you haven't measured or listened to.
