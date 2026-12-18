#!/usr/bin/env python3
"""Make SYNTHETIC stand-ins for the company's real assets so the builder can be tested without client files.
usage: make_demo_assets.py OUT_DIR [render_image]   (render_image = any photo/render; default: a generated gradient)"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
# --- floor plan 3000x2000, white ground, black walls, room names (rects normalised for the spec)
W, H = 3000, 2000; im = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(im)
try: f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 54)
except Exception: f = ImageFont.load_default()
rooms = {"Sala": (120, 120, 1300, 900), "Cozinha": (1420, 120, 800, 900), "Quarto 1": (2320, 120, 560, 900), "Suite": (120, 1120, 900, 760), "WC": (1120, 1120, 420, 760), "Quarto 2": (1640, 1120, 640, 760), "Varanda": (2380, 1120, 500, 760)}
for n, (x, y, w, h) in rooms.items():
    d.rectangle([x, y, x + w, y + h], outline="black", width=14); d.text((x + 30, y + 30), n, fill="#333", font=f)
d.rectangle([100, 100, W - 100, H - 100], outline="black", width=26)
for x in range(300, 2800, 400): d.line([x, 1010, x + 160, 1010], fill="white", width=20)  # door gaps
im.save(out / "plan.png")
print("rooms normalised:", {n: [round(x / W, 3), round(y / H, 3), round(w / W, 3), round(h / H, 3)] for n, (x, y, w, h) in rooms.items()})
# --- renders
src = Image.open(sys.argv[2]).convert("RGB") if len(sys.argv) > 2 else Image.linear_gradient("L").resize((1600, 900)).convert("RGB")
src.save(out / "render_a.jpg", quality=90)
w, h = src.size; src.crop((0, int(h * .3), w, int(h * .3) + int(w / 2.6))).resize((2600, 1000)).save(out / "pano.jpg", quality=90) if h * 2.6 < w * 1 + 1e9 else None
src.filter(ImageFilter.GaussianBlur(2)).save(out / "render_b.jpg", quality=90)
print("ok", out)
