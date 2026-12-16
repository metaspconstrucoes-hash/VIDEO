#!/usr/bin/env python3
"""Download every audio source listed in sources.json into src/ (licences forbid committing the raw files)."""
import json, os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__)); os.makedirs(os.path.join(here, "src"), exist_ok=True)
for key, s in json.load(open(os.path.join(here, "sources.json"))).items():
    ext = os.path.splitext(s["url"])[1]; out = os.path.join(here, "src", key + ext)
    if not os.path.exists(out) or os.path.getsize(out) == 0:
        subprocess.run(["curl", "-sS", "-f", "-m", "120", "-o", out, s["url"]], check=True)
    print("ok", key, os.path.getsize(out))
