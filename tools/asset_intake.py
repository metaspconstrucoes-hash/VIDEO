#!/usr/bin/env python3
"""Asset intake — scan a folder of the company's project assets (floor plans, renders, 3D views, photos, turntable videos),
classify them, measure how far each can be pushed (zoom/crop) for every delivery aspect, and write assets_manifest.json + a readable report.
usage: python3 tools/asset_intake.py FOLDER [--out assets_manifest.json]
Classification = filename hints (planta/plan/floor/layout -> plan; render/3d/perspectiva/vista -> render; foto/obra/photo -> photo) + pixels
(plans are mostly near-white/low-saturation; 3D renders are saturated). It only SUGGESTS: edit the manifest if wrong.
The manifest is what you hand to templates/project-explainer (shot `src`, plan `rooms`)."""
import argparse, json, subprocess, sys
from pathlib import Path
from PIL import Image
ASP = {"9x16": (1080, 1920), "4x5": (1080, 1350), "1x1": (1080, 1080), "16x9": (1920, 1080)}
STAGE = {"9x16": (972, 880), "4x5": (1000, 640), "1x1": (1000, 560), "16x9": (1190, 936)}  # same as build_explainer layouts
HINT = [("plan", ("planta", "plan", "floor", "layout", "piso", "implanta")), ("render", ("render", "3d", "persp", "vista", "fachada", "interior")), ("photo", ("foto", "photo", "obra", "site", "img_", "dsc"))]
def classify(p, im):
    n = p.stem.lower()
    for k, keys in HINT:
        if any(x in n for x in keys): return k, "filename"
    g = im.convert("L").resize((48, 48)); px = list(g.getdata()); white = sum(1 for v in px if v > 225) / len(px)
    hsv = im.convert("RGB").resize((48, 48)).convert("HSV"); sat = sum(v[1] for v in hsv.getdata()) / 2304
    if white > 0.55 and sat < 40: return "plan", "pixels (mostly white, low saturation)"
    return "render", "pixels (default)"
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("folder"); ap.add_argument("--out", default="assets_manifest.json"); a = ap.parse_args()
    items = []; folder = Path(a.folder)
    for p in sorted(folder.rglob("*")):
        e = p.suffix.lower()
        if e in (".jpg", ".jpeg", ".png", ".webp", ".tif", ".tiff"):
            im = Image.open(p); w, h = im.size; kind, why = classify(p, im); it = dict(file=str(p.relative_to(folder)), kind=kind, why=why, w=w, h=h, aspect=round(w / h, 3), mp=round(w * h / 1e6, 1))
        elif e in (".mp4", ".mov", ".webm", ".mkv"):
            r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,duration", "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout.strip().split(",")
            w, h = int(r[0]), int(r[1]); it = dict(file=str(p.relative_to(folder)), kind="video", why="extension", w=w, h=h, aspect=round(w / h, 3), seconds=round(float(r[2]), 1) if len(r) > 2 and r[2] not in ("", "N/A") else None)
        elif e == ".pdf": it = dict(file=str(p.relative_to(folder)), kind="pdf", why="extension: rasterise at 300 dpi (pdftoppm -r 300 -png) or ask for vector/DWG export"); w = h = None
        else: continue
        if w:
            it["max_zoom"] = {}
            for asp, (sw, sh) in STAGE.items():
                cover = max(sw / w, sh / h); fit = min(sw / w, sh / h)
                base = fit if abs(w / h / (sw / sh) - 1) > .18 else cover
                it["max_zoom"][asp] = round(1.5 / base, 2)  # zoom factor before the source is upscaled >1.5x
            it["full_bleed_upscale"] = {asp: round(max(W / w, H / h), 2) for asp, (W, H) in ASP.items()}
            low = min(it["max_zoom"].values()) < 1.15; fb = [k for k, v in it["full_bleed_upscale"].items() if v > 1.5]
            it["note"] = "OK" if not low and not fb else ("LOW-RES: " + ("framed zoom limited; " if low else "") + (("full-bleed upscales >1.5x in " + ",".join(fb) + "; ") if fb else "") + "ask for a bigger export (plans: PDF/vector; renders: ≥3000 px long side) or keep it framed, not full-bleed")
        items.append(it)
    Path(a.out).write_text(json.dumps(dict(folder=str(folder), items=items), indent=1, ensure_ascii=False))
    print(f"{len(items)} assets -> {a.out}")
    for it in items: print(f"  {it['kind']:7} {it['file']:40} {it.get('w')}x{it.get('h')}  {it.get('note','')}  [{it['why']}]")
if __name__ == "__main__": main()
