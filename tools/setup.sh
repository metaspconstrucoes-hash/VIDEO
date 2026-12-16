#!/usr/bin/env bash
# Install what the Video Agent's tools need, on demand.
#   bash tools/setup.sh check          # what is present / missing (default)
#   bash tools/setup.sh core           # python libs used by our tools + cinematic-film + earshot (base)
#   bash tools/setup.sh cinematic      # skia-python, numpy, pillow, scipy (+ espeak-ng if apt works)
#   bash tools/setup.sh earshot        # earshot base (CPU synthesis, ~350 MB)
#   bash tools/setup.sh earshot-listen # + CPU torch + listening models (~2.2 GB)
#   bash tools/setup.sh hyperframes    # warms the hyperframes CLI in the npm cache
#   bash tools/setup.sh openmontage    # clones OpenMontage to ~/OpenMontage and runs its setup
#   bash tools/setup.sh videolingo     # clones VideoLingo to ~/VideoLingo (models download on first run)
#   bash tools/setup.sh autoclip       # autoclip-mcp via uv
# Idempotent. Never writes keys anywhere: API keys come from environment secrets.
set -euo pipefail
cd "$(dirname "$0")/.."
PIP="python3 -m pip install --quiet --disable-pip-version-check"

have() { command -v "$1" >/dev/null 2>&1; }
ok()   { printf '  \033[32m✔\033[0m %s\n' "$*"; }
no()   { printf '  \033[31m✘\033[0m %s\n' "$*"; }

check() {
  echo "Binaries:"
  for b in ffmpeg ffprobe node npm npx bun python3 uv espeak-ng yt-dlp; do have "$b" && ok "$b $(command -v "$b")" || no "$b"; done
  echo "Python modules:"
  for m in skia numpy PIL scipy earshot pyloudnorm; do python3 -c "import $m" 2>/dev/null && ok "$m" || no "$m"; done
  echo "Apps:"
  [ -d "$HOME/OpenMontage" ] && ok "OpenMontage ~/OpenMontage" || no "OpenMontage (bash tools/setup.sh openmontage)"
  [ -d "$HOME/VideoLingo" ] && ok "VideoLingo ~/VideoLingo" || no "VideoLingo (bash tools/setup.sh videolingo)"
  echo "Keys present (names only):"
  for k in ELEVENLABS_API_KEY HEYGEN_API_KEY FAL_KEY GEMINI_API_KEY BFL_API_KEY OPENVERSE_TOKEN; do
    [ -n "${!k:-}" ] && ok "$k" || no "$k"
  done
}

apt_install() {  # apt needs `update` first in a fresh container, or packages are "Unable to locate"
  local SUDO=""; [ "$(id -u)" = 0 ] || SUDO=sudo
  $SUDO apt-get update -qq >/dev/null 2>&1 || true
  $SUDO apt-get install -y -qq "$@" >/dev/null 2>&1
}

cinematic() {
  $PIP skia-python numpy pillow scipy
  # skia-python links libEGL/libGL at import time: without them "ImportError: libEGL.so.1"
  python3 -c "import skia" 2>/dev/null || apt_install libegl1 libgl1 || no "libegl1/libgl1: install manually"
  have espeak-ng || { apt_install espeak-ng && ok "espeak-ng" || no "espeak-ng (scratch VO): install manually"; }
  python3 .claude/skills/cinematic-film/scripts/check_setup.py || true
}

earshot()        { $PIP "earshot @ git+https://github.com/Leonxlnx/earshot"; python3 -m earshot doctor || true; }
earshot_listen() { $PIP torch --index-url https://download.pytorch.org/whl/cpu; $PIP "earshot[listen,mcp] @ git+https://github.com/Leonxlnx/earshot"; python3 -m earshot doctor --fetch || true; }
hyperframes()    { npx --yes hyperframes --version; }
openmontage() {
  [ -d "$HOME/OpenMontage" ] || git clone --depth 1 https://github.com/OpenMontageInc/OpenMontage "$HOME/OpenMontage"
  (cd "$HOME/OpenMontage" && make setup)
}
videolingo() {
  [ -d "$HOME/VideoLingo" ] || git clone --depth 1 https://github.com/Huanshere/VideoLingo "$HOME/VideoLingo"
  echo "Start: cd ~/VideoLingo && uv run start.py --api   (first run installs deps and models)"
}
autoclip() { uv tool install autoclip-mcp || $PIP autoclip-mcp; }

case "${1:-check}" in
  check) check ;;
  core) cinematic; earshot ;;
  cinematic) cinematic ;;
  earshot) earshot ;;
  earshot-listen) earshot_listen ;;
  hyperframes) hyperframes ;;
  openmontage) openmontage ;;
  videolingo) videolingo ;;
  autoclip) autoclip ;;
  *) echo "unknown target: $1"; exit 2 ;;
esac
