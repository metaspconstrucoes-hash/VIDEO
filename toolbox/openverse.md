# Openverse API — licensed audio & images

- API: https://api.openverse.org/v1/ (WordPress/Openverse). Searches CC-licensed and public-domain media from
  Freesound, Jamendo, Wikimedia and more, each item with licence, creator and attribution text.
- Our client: `tools/openverse_sfx.py search "<words>"` / `get <id> --out <dir>` (writes a `.licence.json` sidecar).
  Default licences: cc0, pdm, by (commercial-safe; BY needs attribution).
- Tested 2026-12-15: anonymous rate limit is tiny (429 with a ~7 h wait after a few calls); `category=sound_effect`
  returns nothing for Freesound items; files download from cdn.freesound.org (now allow-listed).
- For volume: register an app (`POST /v1/auth_tokens/register/`), store client id/secret as environment secrets,
  export `OPENVERSE_TOKEN`. Never commit them.
