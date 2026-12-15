#!/usr/bin/env python3
"""Technical QC for a finished video. Writes <file>.qc.md and <file>.qc.png (contact sheet).

  python3 tools/qc.py out/ad.mp4 --platform reels [--lufs -14] [--tp -1] [--out-dir qc/]

Checks (see knowledge/11-qc-delivery.md): codec/profile/pix_fmt, resolution & aspect vs platform,
constant frame rate, colour tags, loudness (integrated, true peak, LRA), black frames, frozen
frames, silence, faststart, A/V duration match. Safe-zone guides are drawn on the contact sheet
from ffmpeg-skill's platform table. Exit code: 0 = PASS/WARN only, 1 = at least one FAIL.
Stdlib + ffmpeg/ffprobe only.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "ffmpeg-skill" / "scripts"))
try:
    from _platforms import PLATFORMS  # type: ignore
except Exception:  # ffmpeg-skill not vendored: minimal fallback
    PLATFORMS = {}


def sh(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True)


def probe(path: Path) -> dict:
    r = sh(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)])
    if r.returncode:
        sys.exit(f"ffprobe failed: {r.stderr.strip()}")
    return json.loads(r.stdout)


def loudness(path: Path) -> dict:
    r = sh(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-map", "0:a:0?", "-af",
            "loudnorm=I=-14:TP=-1:LRA=11:print_format=json", "-f", "null", "-"])
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr, re.S)
    if not m:
        return {}
    d = json.loads(m.group(0))
    return {"I": float(d["input_i"]), "TP": float(d["input_tp"]), "LRA": float(d["input_lra"])}


def _open_ended(starts: list[str], durs: list[str], total: float) -> list[tuple[float, float]]:
    """freezedetect/silencedetect print no end when the event runs to EOF: close it at EOF."""
    out = [(float(a), float(d)) for a, d in zip(starts, durs)]
    if len(starts) > len(durs):
        out.append((float(starts[-1]), max(0.0, total - float(starts[-1]))))
    return out


def detect(path: Path, has_audio: bool, total: float) -> dict:
    # pix_th 0.05 = true video black only. 0.10 flagged dark brand grounds (#15171b, luma ~36/235) as black.
    vf = "blackdetect=d=0.1:pix_th=0.05,freezedetect=n=-60dB:d=0.5"
    cmd = ["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-vf", vf]
    cmd += ["-af", "silencedetect=n=-50dB:d=1"] if has_audio else ["-an"]
    cmd += ["-f", "null", "-"]
    err = sh(cmd).stderr
    black = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", err)
    freeze = re.findall(r"freeze_start: ([\d.]+)", err)
    fdur = re.findall(r"freeze_duration: ([\d.]+)", err)
    sil = re.findall(r"silence_start: ([\d.]+)", err)
    sdur = re.findall(r"silence_duration: ([\d.]+)", err)
    return {"black": [(float(a), float(b)) for a, b in black],
            "freeze": [x for x in _open_ended(freeze, fdur, total) if x[1] >= 0.5],
            "silence": [x for x in _open_ended(sil, sdur, total) if x[1] >= 1.0]}


def faststart(path: Path) -> bool:
    with open(path, "rb") as f:
        head = f.read(1 << 20)
    i_moov, i_mdat = head.find(b"moov"), head.find(b"mdat")
    return i_moov != -1 and (i_mdat == -1 or i_moov < i_mdat)


def contact_sheet(path: Path, out: Path, dur: float, w: int, h: int, safe: dict | None) -> None:
    n = 12
    fps = n / max(dur, 0.1)
    tile_w = 360 if w >= h else 216
    tile_h = int(round(tile_w * h / w / 2) * 2)
    vf = f"fps={fps:.5f},scale={tile_w}:{tile_h}"
    if safe:
        t, b, l, r = (safe.get(k, 0) for k in ("top", "bottom", "left", "right"))
        x, y = int(l * tile_w), int(t * tile_h)
        bw, bh = int(tile_w * (1 - l - r)), int(tile_h * (1 - t - b))
        vf += f",drawbox=x={x}:y={y}:w={bw}:h={bh}:color=yellow@0.8:t=2"
    vf += ",tile=4x3:padding=6:margin=6:color=0x202020"
    sh(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(path), "-vf", vf,
        "-frames:v", "1", str(out)])


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", type=Path)
    ap.add_argument("--platform", help="tiktok, reels, shorts, youtube, x, linkedin, ... (ffmpeg-skill table)")
    ap.add_argument("--lufs", type=float, help="target integrated loudness (default: platform or -14)")
    ap.add_argument("--tp", type=float, help="max true peak dBTP (default: platform or -1)")
    ap.add_argument("--duration", type=float, help="expected duration in seconds (±0.1 s)")
    ap.add_argument("--out-dir", type=Path, help="where to write the report (default: next to the file)")
    a = ap.parse_args()

    plat = PLATFORMS.get(a.platform or "", {})
    if a.platform and not plat:
        print(f"unknown platform '{a.platform}'. Known: {', '.join(sorted(PLATFORMS))}", file=sys.stderr)
    spec = plat.get("spec", {})
    target_i = a.lufs if a.lufs is not None else spec.get("lufs", -14)
    tol_i = spec.get("lufs_tol", 1.0)
    target_tp = a.tp if a.tp is not None else spec.get("tp", -1.0)

    info = probe(a.file)
    v = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    au = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    dur = float(info["format"].get("duration", 0))
    rows: list[tuple[str, str, str]] = []  # (status, check, detail)

    def add(ok: bool | None, name: str, detail: str, warn: bool = False):
        rows.append(("PASS" if ok else ("WARN" if warn or ok is None else "FAIL"), name, detail))

    if not v:
        add(False, "video stream", "none")
    else:
        w, h = int(v["width"]), int(v["height"])
        ar = Fraction(w, h)
        add(v["codec_name"] in (spec.get("codecs") or ["h264", "hevc"]), "codec",
            f"{v['codec_name']} {v.get('profile', '')}")
        add(v.get("pix_fmt") == "yuv420p", "pixel format", v.get("pix_fmt", "?"), warn=True)
        if plat.get("frame"):
            fw, fh = plat["frame"]["w"], plat["frame"]["h"]
            aspects = spec.get("aspects", [])
            ar_s = f"{ar.numerator}:{ar.denominator}"
            add((w, h) == (fw, fh) or ar_s in aspects, "frame / aspect",
                f"{w}x{h} ({ar_s}); platform {fw}x{fh}, accepts {', '.join(aspects)}")
            add(min(w, h) >= spec.get("min_height", 0), "resolution",
                f"short side {min(w, h)} px (min {spec.get('min_height')})")
        else:
            add(True, "frame", f"{w}x{h}")
        r_fr, avg_fr = v.get("r_frame_rate", "0/1"), v.get("avg_frame_rate", "0/1")
        fps = float(Fraction(avg_fr)) if avg_fr != "0/0" else 0
        cfr = abs(float(Fraction(r_fr)) - fps) < 0.01 if r_fr != "0/0" else False
        add(cfr, "frame rate", f"{fps:.3f} fps ({'constant' if cfr else 'VARIABLE r=' + r_fr})", warn=True)
        if spec.get("fps_max"):
            add(fps <= spec["fps_max"] + 0.01, "fps limit", f"≤ {spec['fps_max']}")
        tags = [v.get("color_primaries"), v.get("color_transfer"), v.get("color_space")]
        add(all(t == "bt709" for t in tags), "colour tags", " / ".join(str(t) for t in tags), warn=True)

    if spec.get("max_duration"):
        add(dur <= spec["max_duration"], "duration limit", f"{dur:.2f} s (platform guide ≤ {spec['max_duration']} s)", warn=True)
    if a.duration:
        add(abs(dur - a.duration) <= 0.1, "duration", f"{dur:.3f} s (expected {a.duration})")

    if au:
        add(au["codec_name"] in ("aac", "opus", "pcm_s16le", "pcm_s24le"), "audio codec",
            f"{au['codec_name']} {au.get('sample_rate')} Hz {au.get('channels')} ch")
        add(au.get("sample_rate") == "48000", "sample rate", au.get("sample_rate", "?"), warn=True)
        add(au.get("channels") == 2, "channels", f"{au.get('channels')} (stereo expected for delivery)", warn=True)
        L = loudness(a.file)
        if L:
            add(abs(L["I"] - target_i) <= tol_i, "integrated loudness",
                f"{L['I']:.1f} LUFS (target {target_i} ±{tol_i})")
            add(L["TP"] <= target_tp + 0.1, "true peak", f"{L['TP']:.1f} dBTP (max {target_tp})")
            rows.append(("INFO", "loudness range", f"{L['LRA']:.1f} LU"))
        if v:
            vd, ad = float(v.get("duration", dur)), float(au.get("duration", dur))
            add(abs(vd - ad) <= 1 / max(fps, 1) + 0.03, "A/V duration", f"video {vd:.3f} s, audio {ad:.3f} s", warn=True)
    else:
        add(None, "audio", "no audio stream (fine only for silent deliverables)")

    d = detect(a.file, bool(au), dur)
    add(not d["black"], "black frames", ", ".join(f"{s:.2f}–{e:.2f}s" for s, e in d["black"]) or "none", warn=True)
    add(not d["freeze"], "frozen frames", ", ".join(f"{s:.2f}s +{x:.2f}s" for s, x in d["freeze"]) or "none", warn=True)
    if au:
        add(not d["silence"], "silence ≥1 s", ", ".join(f"{s:.2f}s +{x:.2f}s" for s, x in d["silence"]) or "none", warn=True)
    if a.file.suffix.lower() in (".mp4", ".mov", ".m4v"):
        add(faststart(a.file), "faststart", "moov before mdat" if faststart(a.file) else "moov at end: remux with -movflags +faststart", warn=True)

    out_dir = a.out_dir or a.file.parent
    out_dir.mkdir(parents=True, exist_ok=True)
    sheet = out_dir / (a.file.name + ".qc.png")
    if v:
        contact_sheet(a.file, sheet, dur, int(v["width"]), int(v["height"]), plat.get("safe"))
    fails = sum(1 for r in rows if r[0] == "FAIL")
    warns = sum(1 for r in rows if r[0] == "WARN")
    verdict = "FAIL" if fails else ("PASS with warnings" if warns else "PASS")
    md = [f"# QC — {a.file.name}", "",
          f"**{verdict}** · platform: {plat.get('title', a.platform or 'none')} · duration {dur:.2f} s · "
          f"size {int(info['format'].get('size', 0)) / 1e6:.1f} MB", "",
          "| Status | Check | Detail |", "| --- | --- | --- |"]
    md += [f"| {s} | {c} | {dt} |" for s, c, dt in rows]
    md += ["", f"Contact sheet (yellow = platform safe area): `{sheet.name}`", "",
           "Creative QC still required: knowledge/11-qc-delivery.md §2."]
    report = out_dir / (a.file.name + ".qc.md")
    report.write_text("\n".join(md) + "\n")
    print("\n".join(md))
    print(f"\nwrote {report}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
