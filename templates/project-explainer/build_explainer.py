#!/usr/bin/env python3
"""Project explainer builder — ONE spec -> HyperFrames projects in 9:16, 4:5, 1:1 and 16:9 (or any subset).
Uses the company's OWN assets (floor plans, renders, 3D views/turntables, photos) and presents each the way a pro would:
  plan   -> paper/blueprint stage, wipe-reveal, camera travels room to room with highlight + name/area chip
  render -> never blindly cropped: cover if aspect close, CONTAIN over blurred backdrop if not, SCAN (pan) if very wide; focus-point push
  video  -> turntables / walkthroughs, framed like a render
  compare-> before/after wipe        title/spec/cta -> typographic scenes on a textured environment
Minimal brand bug (wordmark or name, ~60% opacity, safe-zone aware). Captions auto-timed from each shot's `say` (placeholder) or real words.json.
Usage: python3 build_explainer.py spec.json --out OUT [--aspects 9x16,4x5,1x1,16x9] [--assets DIR]
Spec reference: README.md. Every build prints warnings (low-res upscaling, aspect mismatch) — read them."""
import argparse, json, math, re, shutil, subprocess, sys, zlib
from pathlib import Path
from PIL import Image

REPO = Path(__file__).resolve().parents[2]
ASP = {"9x16": (1080, 1920), "4x5": (1080, 1350), "1x1": (1080, 1080), "16x9": (1920, 1080)}
OV = 0.45  # scene overlap (seconds)

# ---------------------------------------------------------------- layout (design for 9:16 safe zone first, then expand)
def layout(a, mode):
    W, H = ASP[a]; u = min(W, H) / 1080
    L = {"9x16": dict(stage=(54, 250, 972, 880), text=(70, 1170, 940, 230), cap=(0, 1430, 1080), bug=(64, 168),
                      ftext=(70, 930, 940, 440), fcap=(0, 1430, 1080)),
         "4x5": dict(stage=(40, 130, 1000, 640), text=(60, 800, 960, 220), cap=(0, 1050, 1080), bug=(60, 56),
                     ftext=(60, 700, 960, 300), fcap=(0, 1050, 1080)),
         "1x1": dict(stage=(40, 120, 1000, 560), text=(60, 705, 960, 170), cap=(0, 900, 1080), bug=(60, 48),
                     ftext=(60, 560, 960, 300), fcap=(0, 900, 1080)),
         "16x9": dict(stage=(72, 72, 1190, 936), text=(1320, 170, 530, 560), cap=(1300, 800, 570), bug=(1320, 72),
                      ftext=(110, 600, 1000, 300), fcap=(260, 900, 1400))}[a]
    L.update(W=W, H=H, u=u, portrait=H >= W)
    return L

def pick(v, aspect):
    """a spec value may be per-aspect: {"default": x, "16x9": y}"""
    return (v.get(aspect, v.get("default")) if isinstance(v, dict) else v)

def rich(s):
    s = (s or "").replace("&", "&amp;").replace("<", "&lt;")
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", s)

def plain(s): return re.sub(r"\*", "", s or "")

# ---------------------------------------------------------------- assets
class Assets:
    def __init__(self, src, out):
        self.src, self.out, self.map, self.warn = Path(src), Path(out), {}, []
        (self.out / "assets").mkdir(parents=True, exist_ok=True)
    def img(self, name, cap=3000, crop=None, page=1):
        key = name + (json.dumps(crop) if crop else "") + (f"#p{page}" if page != 1 else "")
        if key in self.map: return self.map[key]
        p = self.src / name
        if not p.exists(): sys.exit(f"missing asset: {p}")
        if p.suffix.lower() == ".pdf":  # vector sheet -> raster at 200 dpi (first page; 400 dpi so room zoom-ins stay sharp)
            base = self.out / "assets" / (p.stem + "_pdf"); subprocess.run(["pdftoppm", "-r", "400", "-f", str(page), "-l", str(page), "-png", "-singlefile", str(p), str(base)], check=True); p = Path(str(base) + ".png")
        pdf_tmp = p if p.suffix.lower() == ".png" and p.name.endswith("_pdf.png") else None
        im = Image.open(p)
        if crop:  # normalised [x,y,w,h]: cut away title blocks, burned-in labels, empty ground
            W0, H0 = im.size; x, y, w, h = crop; im = im.crop((round(x * W0), round(y * H0), round((x + w) * W0), round((y + h) * H0)))
        iw, ih = im.size
        if pdf_tmp is not None: im.load(); pdf_tmp.unlink()
        ext = Path(name).suffix.lower()
        dst = self.out / "assets" / re.sub(r"[^A-Za-z0-9_.-]", "_", p.stem + ("_c%d" % (zlib.crc32(key.encode()) % 9999) if (crop or page != 1) else "") + (".png" if (im.mode in ("RGBA", "LA", "P") and ext == ".png") or ext == ".pdf" else ".jpg"))
        s = min(1.0, cap / max(iw, ih))
        if im.mode not in ("RGB", "RGBA"): im = im.convert("RGB")
        if s < 1: im = im.resize((round(iw * s), round(ih * s)), Image.LANCZOS)
        if dst.suffix == ".jpg": im.convert("RGB").save(dst, quality=90)
        else: im.save(dst)
        gray = im.convert("L").resize((64, 64)); lum = sum(gray.tobytes()) / 4096
        self.map[key] = dict(file="assets/" + dst.name, w=iw, h=ih, lum=lum)
        return self.map[key]
    def video(self, name):
        p = self.src / name
        if not p.exists(): sys.exit(f"missing asset: {p}")
        r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout.strip().split(",")
        d = self.out / "assets" / p.name; shutil.copy(p, d)
        return dict(file="assets/" + p.name, w=int(r[0]), h=int(r[1]))

def fit_img(a, fw, fh, zoom, tag, warn, mode="auto"):
    """Decide how an asset of size (w,h) is shown in a frame fw×fh. Returns geometry in frame px."""
    iw, ih = a["w"], a["h"]; ra, rf = iw / ih, fw / fh
    if mode == "auto":
        if abs(math.log(ra / rf)) < math.log(1.18): mode = "cover"
        elif ra > rf * 1.55 and (fh / ih * iw - fw) > 0.35 * fw: mode = "scan"
        else: mode = "contain"
    if mode == "cover": sc = max(fw / iw, fh / ih)
    elif mode == "scan": sc = fh / ih * 1.04
    else: sc = min(fw / iw, fh / ih)
    if sc * zoom > 1.6: warn.append(f"{tag}: {a['file']} upscaled x{sc*zoom:.2f} (source {iw}x{ih}) — ask for a higher-res export")
    bw, bh = iw * sc, ih * sc
    return dict(mode=mode, bw=bw, bh=bh, left=(fw - bw) / 2, top=(fh - bh) / 2)

# ---------------------------------------------------------------- build one aspect
def build(spec, aspect, out, assets_dir):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    A = Assets(assets_dir, out); warn = A.warn
    th = dict(ink="#f2f6fb", muted="#9fb0c6", accent="#6cc4f5", accent2="#4b86de", ground="#050911", mid="#14223d", paper="#ece7dc", env="studio")
    th.update(spec.get("theme", {}))
    shots = spec["shots"]; br = spec.get("brand", {})
    lay_cache = {}
    def lay(layout_mode="split"):
        return layout(aspect, layout_mode)
    L = lay(); W, H, u = L["W"], L["H"], L["u"]
    # timeline
    t = 0.0; S = []
    for i, sh in enumerate(shots):
        d = float(sh.get("dur", 4)); S.append(dict(i=i, s=round(t, 3), d=d, sh=sh)); t += d - OV
    total = round(S[-1]["s"] + S[-1]["d"], 2)
    html, js = [], []
    cap_words = []

    def textblock(i, sh, box, align="left", head_max=1.0, extra_cls="", tail=""):
        x, y, w, h = box
        k, hd, sb = sh.get("kicker"), sh.get("head"), sh.get("sub")
        parts = [f'<div class="tx {extra_cls}" id="t{i}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;text-align:{align}">']
        if k: parts.append(f'<div class="k" id="k{i}">{rich(k)}</div>')
        if hd: parts.append(f'<div class="hm"><div class="h" id="h{i}">{rich(hd)}</div></div>')
        if sb and not spec.get("captions", {}).get("hide_sub", False): parts.append(f'<div class="s" id="s{i}">{rich(sb)}</div>')
        parts.append(tail); parts.append("</div>")
        j = []
        hh = h * (0.62 if sb else 0.8) if k else h * (0.7 if sb else 0.95)
        hh *= 0.86
        if tail: hh = max(60 * u, hh - 130 * u)
        if hd: j.append(f'Fit.text("#h{i}",{{w:{w},h:{round(hh)},min:{round(34*u)},max:{round(112*u*head_max)},lines:3}});')
        if sb: j.append(f'Fit.text("#s{i}",{{w:{w},h:{round(h*0.34)},min:{round(20*u)},max:{round(34*u)},lines:4}});')
        return "".join(parts), "\n".join(j)

    def text_anim(i, sh, at):
        j = []
        if sh.get("kicker"): j.append(f'tl.fromTo("#k{i}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.6,ease:E.out}},{at+.25});')
        if sh.get("head"): j.append(f'tl.fromTo("#h{i}",{{yPercent:112}},{{yPercent:0,duration:.95,ease:E.out}},{at+.35});')
        if sh.get("sub"): j.append(f'tl.fromTo("#s{i}",{{opacity:0,y:18}},{{opacity:1,y:0,duration:.7,ease:E.out}},{at+.75});')
        return "\n".join(j)

    def scene_out(i, s, d):
        # fade the whole scene (and its media) during the overlap; the next scene is already revealing on a higher track
        return f'tl.fromTo("#sc{i}",{{opacity:1}},{{opacity:0,duration:{OV},ease:E.in,immediateRender:false}},{round(s+d-OV,3)});'

    for S_ in S:
        i, s, d, sh = S_["i"], S_["s"], S_["d"], S_["sh"]; typ = sh["type"]
        lm = pick(sh.get("layout"), aspect) or ("full" if typ in ("render", "video") and spec.get("default_full", False) else "split")
        if typ in ("title", "spec", "cta"): lm = "none"
        Lm = lay(lm); sx, sy, sw, shh = (0, 0, W, H) if lm == "full" else Lm["stage"]
        tbox = Lm["ftext"] if lm == "full" else Lm["text"]
        ghost = f'<div class="ghost" style="{"right:30px;top:40px" if Lm["portrait"] else "right:40px;bottom:20px"};font-size:{round(560*u)}px">{i+1:02d}</div>' if typ in ("title", "spec", "cta") and spec.get("ghost_numbers", True) else ""
        base = f'<div id="sc{i}" class="scene clip" data-start="{s}" data-duration="{d}" data-track-index="{i+1}">'
        reveal_prop = "inset(100% 0 0 0)" if Lm["portrait"] else "inset(0 100% 0 0)"
        if typ in ("render", "photo", "plan", "compare", "video"):
            cm0 = ""
            frame_extra = f'<div class="fr" id="fr{i}" style="left:{sx}px;top:{sy}px;width:{sw}px;height:{shh}px"></div>' if lm != "full" else ""
            cm = ""
            if lm != "full":
                for cx, cy, cr in [(sx, sy, "tl"), (sx + sw, sy, "tr"), (sx, sy + shh, "bl"), (sx + sw, sy + shh, "br")]:
                    cm += f'<i class="cm {cr}" style="left:{cx}px;top:{cy}px"></i>'
            if sh.get("badge") and lm == "full": cm += f'<div class="badge" style="right:{round(72*u)}px;top:{round(84*u)}px">{rich(sh["badge"])}</div>'
            if sh.get("badge") and lm != "full": cm += f'<div class="badge" style="right:{W-sx-sw}px;top:{sy-round(38*u)}px">{rich(sh["badge"])}</div>'
            stage_open = f'<div class="stage" id="st{i}" style="left:{sx}px;top:{sy}px;width:{sw}px;height:{shh}px">'
        if typ in ("render", "photo"):
            a = A.img(sh["src"], crop=pick(sh.get("crop"), aspect)); zoom = float(sh.get("zoom", 1.16)); g = fit_img(a, sw, shh, zoom if sh.get("move", "push") != "none" else 1, f"shot{i}", warn, sh.get("fit") or ("cover" if lm == "full" else "auto"))
            fx, fy = sh.get("focus", [0.5, 0.5]); move = sh.get("move", "push")
            back = f'<img class="bk" src="{a["file"]}" style="width:{sw}px;height:{shh}px;object-fit:cover">' if g["mode"] == "contain" else ""
            html.append(base + frame_extra + cm + stage_open + back + f'<div class="mv" id="mv{i}" style="left:{g["left"]:.1f}px;top:{g["top"]:.1f}px;width:{g["bw"]:.1f}px;height:{g["bh"]:.1f}px;transform-origin:{fx*100:.1f}% {fy*100:.1f}%"><img src="{a["file"]}"></div>')
            if lm == "full": html.append('<div class="scrim"></div>')
            html.append("</div>")
            tb, tf = textblock(i, sh, tbox); html.append(tb + "</div>")
            j = [tf, f'tl.fromTo("#st{i}",{{clipPath:"{reveal_prop}"}},{{clipPath:"inset(0% 0 0 0)",duration:1.0,ease:E.inOut}},{s});']
            if g["mode"] == "scan":
                span = g["bw"] - sw; dirn = -1 if sh.get("dir", "ltr") == "ltr" else 1
                x0, x1 = (span / 2, -span / 2) if dirn < 0 else (-span / 2, span / 2)  # .mv is centred (left = (fw-bw)/2): pan around the centre, edge to edge
                j.append(f'tl.fromTo("#mv{i}",{{x:{x0:.1f},scale:1.0,transformOrigin:"{'100% 50%' if dirn < 0 else '0% 50%'}"}},{{x:{x1:.1f},scale:1.03,duration:{d-0.2},ease:"power1.inOut",transformOrigin:"{'100% 50%' if dirn < 0 else '0% 50%'}"}},{s+.1});')  # origin on the trailing edge: the 3 % push never exposes the image edge
            else:
                z0, z1 = (1.0, zoom) if move == "push" else (zoom, 1.0) if move == "pull" else (1.0, 1.0)
                if g["mode"] == "contain": z1 = min(z1, 1.1); z0 = min(z0, 1.1)
                j.append(f'tl.fromTo("#mv{i}",{{scale:{z0},x:{-14 if move=="drift" else 0}}},{{scale:{z1},x:{14 if move=="drift" else 0},duration:{d-0.1},ease:"power1.inOut"}},{s});')
            j.append(f'tl.fromTo("#fr{i}",{{opacity:0}},{{opacity:1,duration:.6,ease:E.out}},{s+.6});') if lm != "full" else None
            j.append(f'tl.fromTo("#sc{i} .cm",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.5,ease:E.out,stagger:.06}},{s+.7});') if lm != "full" else None
            j.append(text_anim(i, sh, s)); j.append(scene_out(i, s, d)); js.append("\n".join(x for x in j if x))
        elif typ == "plan":
            a = A.img(sh["src"], cap=5400, crop=pick(sh.get("crop"), aspect), page=sh.get("page", 1)); dark = a["lum"] < 110
            pad = 0.06; fwp, fhp = sw * (1 - 2 * pad), shh * (1 - 2 * pad)
            g = fit_img(a, fwp, fhp, 1.0, f"plan{i}", warn, "contain"); L0, T0 = (sw - g["bw"]) / 2, (shh - g["bh"]) / 2
            rooms = sh.get("rooms", []); bw, bh = g["bw"], g["bh"]
            bg = "#0b1f3a" if dark else th["paper"]; mult = "" if dark else "mix-blend-mode:multiply;"
            gridc = "rgba(110,170,255,.16)" if dark else "rgba(60,50,30,.07)"
            hl = ""
            tour = []
            for ri, r in enumerate(rooms):
                rx, ry, rw, rh = r["rect"]
                s_ = max(1.25, min(3.4, min(sw * 0.8 / (rw * bw), shh * 0.66 / (rh * bh))))
                cx, cy = (rx + rw / 2) * bw, (ry + rh / 2) * bh
                x = sw / 2 - L0 - s_ * cx; y = shh * 0.44 - T0 - s_ * cy
                if bw * s_ < 0 : pass
                hl += f'<div class="hl" id="hl{i}_{ri}" style="left:{rx*bw:.1f}px;top:{ry*bh:.1f}px;width:{rw*bw:.1f}px;height:{rh*bh:.1f}px;border-width:{3/s_:.2f}px;border-radius:{4/s_:.1f}px"></div>'
                if sw * 0.8 < rw * bw * s_ * 0.98: warn.append(f"plan{i}: room '{r.get('name')}' rect large vs frame")
                tour.append((ri, r, round(s_, 3), round(x, 1), round(y, 1)))
                if s_ * 1.0 * (bw / a["w"]) > 1.6: warn.append(f"plan{i}: room '{r.get('name')}' zoom x{s_:.1f} upscales plan (source {a['w']}x{a['h']}) — ask for a vector/PDF or higher-res plan")
            chips = "".join(f'<div class="chip" id="ch{i}_{ri}"><b>{rich(r.get("name",""))}</b><span>{rich(r.get("area",""))}</span></div>' for ri, r, *_ in tour)
            plan_stage = f'<div class="stage" id="st{i}" style="left:{sx}px;top:{sy}px;width:{sw}px;height:{shh}px;background:{bg};background-image:linear-gradient({gridc} 1px,transparent 1px),linear-gradient(90deg,{gridc} 1px,transparent 1px);background-size:{round(48*u)}px {round(48*u)}px">'
            html.append(base + frame_extra + cm + plan_stage
                        + f'<div class="pw" id="pw{i}" style="left:{L0:.1f}px;top:{T0:.1f}px;width:{bw:.1f}px;height:{bh:.1f}px;transform-origin:0 0"><img src="{a["file"]}" style="{mult}">{hl}</div><div class="scan" id="scan{i}"></div>{chips}</div>')
            tb, tf = textblock(i, sh, tbox); html.append(tb + "</div>")
            j = [tf, f'tl.fromTo("#st{i}",{{clipPath:"{reveal_prop}"}},{{clipPath:"inset(0% 0 0 0)",duration:1.0,ease:E.inOut}},{s});']
            j.append(f'tl.fromTo("#pw{i} img",{{opacity:0,filter:"blur(8px)"}},{{opacity:1,filter:"blur(0px)",duration:.9,ease:E.out}},{s+.5});')
            j.append(f'tl.fromTo("#scan{i}",{{x:0,opacity:.9}},{{x:{sw},opacity:0,duration:1.1,ease:"power2.inOut"}},{s+.45});')
            j.append(f'tl.fromTo("#fr{i}",{{opacity:0}},{{opacity:1,duration:.6,ease:E.out}},{s+.6});' if lm != "full" else "")
            j.append(f'tl.fromTo("#sc{i} .cm",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.5,ease:E.out,stagger:.06}},{s+.7});')
            n = max(1, len(tour)); t0 = s + 1.7; avail = max(1.0, d - 1.7 - 1.0); per = avail / n
            for k_, (ri, r, s_, x, y) in enumerate(tour):
                ta = round(t0 + k_ * per, 3); tr = round(min(0.95, per * 0.5), 3)
                prev = "{scale:1,x:0,y:0}" if k_ == 0 else f"{{scale:{tour[k_-1][2]},x:{tour[k_-1][3]},y:{tour[k_-1][4]}}}"
                j.append(f'tl.fromTo("#pw{i}",{prev},{{scale:{s_},x:{x},y:{y},duration:{tr},ease:E.inOut,immediateRender:{"true" if k_==0 else "false"}}},{ta});')
                j.append(f'tl.fromTo("#hl{i}_{ri}",{{opacity:0}},{{opacity:1,duration:.35,ease:E.out}},{round(ta+tr*0.7,3)});')
                j.append(f'tl.fromTo("#ch{i}_{ri}",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.45,ease:E.out}},{round(ta+tr*0.75,3)});')
                nxt = round(ta + per - 0.05, 3)
                j.append(f'tl.fromTo("#ch{i}_{ri}",{{opacity:1}},{{opacity:0,duration:.25,ease:E.in,immediateRender:false}},{round(nxt-0.1,3)});')
                j.append(f'tl.fromTo("#hl{i}_{ri}",{{opacity:1}},{{opacity:0,duration:.25,ease:E.in,immediateRender:false}},{round(nxt-0.1,3)});')
            if tour:
                j.append(f'tl.fromTo("#pw{i}",{{scale:{tour[-1][2]},x:{tour[-1][3]},y:{tour[-1][4]}}},{{scale:1,x:0,y:0,duration:.9,ease:E.inOut,immediateRender:false}},{round(t0+n*per,3)});')
            j.append(text_anim(i, sh, s)); j.append(scene_out(i, s, d)); js.append("\n".join(x for x in j if x))
        elif typ == "compare":
            a1, a2 = A.img(sh["before"], crop=pick(sh.get("crop"), aspect)), A.img(sh["after"], crop=pick(sh.get("crop"), aspect)); g1 = fit_img(a1, sw, shh, 1, f"before{i}", warn, "cover"); g2 = fit_img(a2, sw, shh, 1, f"after{i}", warn, "cover")
            def im(a, g, idn, extra=""): return f'<div id="{idn}" class="mv" style="left:{g["left"]:.1f}px;top:{g["top"]:.1f}px;width:{g["bw"]:.1f}px;height:{g["bh"]:.1f}px;{extra}"><img src="{a["file"]}"></div>'
            html.append(base + frame_extra + cm + stage_open + im(a1, g1, f"cb{i}") + f'<div id="ca{i}" style="position:absolute;inset:0;overflow:hidden">' + im(a2, g2, f"ca_in{i}") + '</div>'
                        + f'<div id="cl{i}" class="cline"></div><div class="tag l">{rich(sh.get("before_label","Antes"))}</div><div class="tag r">{rich(sh.get("after_label","Depois"))}</div></div>')
            tb, tf = textblock(i, sh, tbox); html.append(tb + "</div>")
            j = [tf, f'tl.fromTo("#st{i}",{{clipPath:"{reveal_prop}"}},{{clipPath:"inset(0% 0 0 0)",duration:1.0,ease:E.inOut}},{s});',
                 f'tl.fromTo("#ca{i}",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:{max(1.6,d-2.4)},ease:"power2.inOut"}},{s+1.3});',
                 f'tl.fromTo("#cl{i}",{{x:0}},{{x:{sw},duration:{max(1.6,d-2.4)},ease:"power2.inOut"}},{s+1.3});',
                 f'tl.fromTo("#fr{i}",{{opacity:0}},{{opacity:1,duration:.6}},{s+.6});', text_anim(i, sh, s), scene_out(i, s, d)]
            js.append("\n".join(j))
        elif typ == "video":
            v = A.video(sh["src"]); g = fit_img(dict(w=v["w"], h=v["h"], file=v["file"]), sw, shh, 1, f"video{i}", warn, sh.get("fit", "contain"))
            fit_css = "cover" if g["mode"] == "cover" else "contain"
            html.append(f'<video id="vd{i}" class="clip" data-start="{s}" data-duration="{d}" data-track-index="{i+20}" src="{v["file"]}" muted playsinline style="position:absolute;left:{sx}px;top:{sy}px;width:{sw}px;height:{shh}px;object-fit:{fit_css};background:{th["ground"]}"></video>')
            html.append(base + frame_extra + cm)
            tb, tf = textblock(i, sh, tbox); html.append(tb + "</div>")
            j = [tf, f'tl.fromTo("#vd{i}",{{clipPath:"{reveal_prop}"}},{{clipPath:"inset(0% 0 0 0)",duration:1.0,ease:E.inOut}},{s});',
                 f'tl.fromTo("#vd{i}",{{opacity:1}},{{opacity:0,duration:{OV},ease:E.in,immediateRender:false}},{round(s+d-OV,3)});',
                 f'tl.fromTo("#fr{i}",{{opacity:0}},{{opacity:1,duration:.6}},{s+.6});', text_anim(i, sh, s), scene_out(i, s, d)]
            js.append("\n".join(j))
        elif typ == "title":
            bgi = ""
            if sh.get("src"):
                a = A.img(sh["src"], crop=pick(sh.get("crop"), aspect)); g = fit_img(a, W, H, 1.1, f"title{i}", warn, "cover")
                bgi = f'<div class="tbg" id="tb{i}" style="left:{g["left"]:.0f}px;top:{g["top"]:.0f}px;width:{g["bw"]:.0f}px;height:{g["bh"]:.0f}px"><img src="{a["file"]}"></div><div class="scrim full"></div>'
            bx = (L["text"][0] if not L["portrait"] else 70, 0, W - 140 if L["portrait"] else 1100, 0)
            ty = H * (0.36 if L["portrait"] else 0.30); tw = W - 140 if L["portrait"] else 1180
            box = (70 if L["portrait"] else 110, round(ty), tw, round(H * (0.34 if L["portrait"] else 0.42)))
            tb, tf = textblock(i, sh, box, extra_cls="big", head_max=1.5); html.append(base + bgi + ghost + tb + '<div class="rule" id="ru' + str(i) + f'" style="left:{box[0]}px;top:{box[1]-30}px"></div></div>')
            j = [tf, f'tl.fromTo("#sc{i}",{{opacity:0}},{{opacity:1,duration:.5,ease:"none"}},{s});', f'tl.fromTo("#ru{i}",{{scaleX:0}},{{scaleX:1,duration:1.1,ease:E.out,transformOrigin:"0 50%"}},{s+.1});', text_anim(i, sh, s)]
            if bgi: j.append(f'tl.fromTo("#tb{i}",{{scale:1.0}},{{scale:1.1,duration:{d},ease:"power1.inOut"}},{s});')
            if i == len(S) - 1 and not sh.get("fade_out", False): pass
            else: j.append(scene_out(i, s, d))
            js.append("\n".join(j))
        elif typ == "spec":
            items = sh["items"]; n = len(items)
            gx, gy, gw, gh = (80, H * 0.34, W - 160, H * 0.5) if L["portrait"] else (110, H * 0.32, W - 220, H * 0.4)
            cols = 1 if (L["portrait"] and n > 2) else n if not L["portrait"] else n
            cell = ""
            vsz = round((130 if L["portrait"] else 150) * u * (0.8 if n > 3 else 1))
            for k_, it in enumerate(items):
                cell += f'<div class="stat" id="stt{i}_{k_}"><div class="n" id="n{i}_{k_}" style="font-size:{vsz}px">0</div><div class="lb">{rich(it.get("label",""))}</div></div>'
            tb, tf = textblock(i, sh, (gx, round(H * 0.16 if L["portrait"] else H * 0.12), gw, round(H * 0.14)))
            direction = "column" if (L["portrait"] and n > 2) else "row"
            html.append(base + ghost + tb + f'<div class="stats" style="left:{gx}px;top:{round(gy)}px;width:{gw}px;flex-direction:{direction}">{cell}</div></div>')
            j = [tf, f'tl.fromTo("#sc{i}",{{opacity:0}},{{opacity:1,duration:.5,ease:"none"}},{s});', text_anim(i, sh, s)]
            for k_, it in enumerate(items):
                at = round(s + 0.8 + k_ * 0.28, 3)
                j.append(f'tl.fromTo("#stt{i}_{k_}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.7,ease:E.out}},{at});')
                j.append(f'Kit.count(tl,"#n{i}_{k_}",{at},1.3,{{to:{it["value"]},dec:{it.get("dec",0)},suffix:{json.dumps(it.get("suffix",""))},prefix:{json.dumps(it.get("prefix",""))},sep:{json.dumps(it.get("sep"," "))}}});')
            j.append(scene_out(i, s, d)); js.append("\n".join(j))
        elif typ == "cta":
            box = (70 if L["portrait"] else 110, round(H * (0.40 if L["portrait"] else 0.26)), W - 140 if L["portrait"] else 1200, round(H * (0.28 if L["portrait"] else 0.34)))
            pill = f'<div class="pill" id="pl{i}">{rich(sh.get("contact","WhatsApp"))}</div>'
            tb, tf = textblock(i, sh, box, extra_cls="big", head_max=1.2, tail=pill)
            html.append(base + ghost + tb + "</div>")
            j = [tf, f'tl.fromTo("#sc{i}",{{opacity:0}},{{opacity:1,duration:.5,ease:"none"}},{s});', text_anim(i, sh, s), f'tl.fromTo("#pl{i}",{{opacity:0,y:26,scale:.96}},{{opacity:1,y:0,scale:1,duration:.7,ease:E.pop}},{s+1.2});',
                 # a CTA that sits for many seconds must not freeze: slow push on the headline + a calm breathing pulse on the pill (finite, deterministic)
                 f'tl.fromTo("#h{i}",{{scale:1}},{{scale:1.035,duration:{max(1.0,d-1.8):.2f},ease:"sine.inOut",transformOrigin:"0% 50%",immediateRender:false}},{s+1.8});']
            pulses = int(max(0, d - 3.2) // 2.4)
            for pz in range(pulses):
                j.append(f'tl.fromTo("#pl{i}",{{scale:1}},{{scale:1.045,duration:1.2,ease:"sine.inOut",yoyo:true,repeat:1,transformOrigin:"0% 50%",immediateRender:false}},{round(s+2.4+pz*2.4,2)});')
            js.append("\n".join(j))
        else:
            sys.exit(f"unknown shot type {typ}")
        # captions (placeholder timing from `say`, or exact words from spec["words"])
        say = sh.get("say")
        if say and not spec.get("words"):
            toks = say.split(); w_ = [len(re.sub(r"\W", "", x)) + 2 for x in toks]; tot = sum(w_); t_a, t_b = s + 0.9, s + d - OV - 0.15; acc = t_a
            for tk, wl in zip(toks, w_):
                dur = (t_b - t_a) * wl / tot; cap_words.append(dict(t=plain(tk), s=round(acc, 3), e=round(acc + dur * 0.9, 3), emph=tk.startswith("*") or tk.endswith("*"))); acc += dur
    if spec.get("words"): cap_words = spec["words"]

    # ---------------------------------------------------------------- brand bug (minimal)
    bx, by = L["bug"]; mode = br.get("mode", "wordmark")
    bug_in = ""
    if mode in ("wordmark", "both"):
        lw = REPO / "memory/brands/metasp/logo-wordmark-light.png"; shutil.copy(br.get("wordmark") and Path(br["wordmark"]) or lw, out / "assets/brand-wordmark.png")
        bug_in += f'<img src="assets/brand-wordmark.png" style="height:{round(34*u)}px">'
    if mode in ("mark", "both"):
        lm_ = REPO / "memory/brands/metasp/logo-mark.png"; shutil.copy(br.get("mark") and Path(br["mark"]) or lm_, out / "assets/brand-mark.png")
        bug_in = f'<img src="assets/brand-mark.png" style="height:{round(34*u)}px">' + bug_in
    if mode == "name": bug_in += f'<span class="bn">{rich(br.get("name","METASP CONSTRUÇÕES"))}</span>'
    if br.get("handle"): bug_in += f'<span class="bh">{rich(br["handle"])}</span>'
    bug = f'<div id="bug" style="left:{bx}px;top:{by}px;font-size:{round(18*u)}px">{bug_in}</div>'

    # ---------------------------------------------------------------- captions
    cap = spec.get("captions", {}); cap_on = bool(cap_words) and cap.get("on", True)
    cx, cy, cw = L["cap"]
    cap_html = f'<div id="capLayer" style="position:absolute;left:{cx}px;top:0;width:{cw}px;height:{H}px;z-index:40;pointer-events:none"></div>' if cap_on else ""
    cap_js = ""
    if cap_on:
        csize = round({"9x16": 88, "4x5": 72, "1x1": 64, "16x9": 66}[aspect] * cap.get("scale", 1.0))
        cap_js = f'Captions.build(tl,"#capLayer",{json.dumps(cap_words, ensure_ascii=False)},{{style:{json.dumps(cap.get("style","pop"))},fontPreset:{json.dumps(cap.get("font","clean"))},W:{cw},H:{H},y:{cy},size:{csize},maxWords:{cap.get("max_words",3)},maxChars:{cap.get("max_chars",20)},accent:{json.dumps(th["accent"])},ink:{json.dumps(th["ink"])},boxW:.92}});'

    # ---------------------------------------------------------------- assemble
    fonts = [("sora-latin-wght-normal.woff2", "Sora", "100 800", "normal"), ("manrope-latin-wght-normal.woff2", "Manrope", "200 800", "normal"), ("jetbrains-mono-latin-500-normal.woff2", "JetBrains Mono", "500", "normal"),
             ("instrument-serif-latin-400-italic.woff2", "Instrument Serif", "400", "italic")]
    # caption font presets (toolkit/motion/captions.js FONTS) -> the font files they need; without @font-face the caption silently falls back to a system face
    CAPF = {"impact": [("anton-latin-400-normal.woff2", "Anton", "400", "normal")], "grotesk": [("inter-latin-wght-normal.woff2", "Inter", "100 900", "normal")],
            "editorial": [("instrument-serif-latin-400-normal.woff2", "Instrument Serif", "400", "normal")], "serif": [("fraunces-latin-700-normal.woff2", "Fraunces", "700", "normal")],
            "clean": [("dm-sans-latin-800-normal.woff2", "DM Sans", "800", "normal")], "mont": [("montserrat-latin-900-normal.woff2", "Montserrat", "900", "normal")],
            "didone": [("cormorant-garamond-latin-700-normal.woff2", "Cormorant Garamond", "700", "normal")], "display": [("bebas-neue-latin-400-normal.woff2", "Bebas Neue", "400", "normal")],
            "round": [("poppins-latin-800-normal.woff2", "Poppins", "800", "normal")], "bricolage": [("bricolage-grotesque-latin-800-normal.woff2", "Bricolage Grotesque", "800", "normal")]}
    fonts += CAPF.get(cap.get("font", "clean"), [])
    (out / "assets/fonts").mkdir(parents=True, exist_ok=True)
    ff = ""
    for fn, fam, wt, st in fonts:
        shutil.copy(REPO / "toolkit/fonts" / fn, out / "assets/fonts" / fn)
        ff += f"@font-face{{font-family:'{fam}';font-weight:{wt};font-style:{st};font-display:block;src:url('assets/fonts/{fn}') format('woff2')}}\n"
    for f in ("kit", "env", "fit", "captions"): shutil.copy(REPO / f"toolkit/motion/{f}.js", out / f"{f}.js")
    shutil.copy(REPO / "templates/showcase/blueprint/hyperframes.json", out / "hyperframes.json")
    css = (Path(__file__).parent / "explainer.css").read_text()
    for k_, v in dict(W=W, H=H, INK=th["ink"], MUTED=th["muted"], ACC=th["accent"], ACC2=th["accent2"], GROUND=th["ground"], U=u, PAPER=th["paper"]).items(): css = css.replace("{{" + k_ + "}}", str(k_ == "U" and u or v))
    env_pal = json.dumps(dict(base=th["ground"], mid=th["mid"]))
    doc = f'''<!doctype html>
<html lang="pt-AO"><head><meta charset="UTF-8"/><meta name="viewport" content="width={W}, height={H}"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<script src="kit.js"></script><script src="env.js"></script><script src="fit.js"></script><script src="captions.js"></script>
<style>{ff}{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="{W}" data-height="{H}">
<div id="envbg" style="position:absolute;inset:0;z-index:0;isolation:isolate"></div>
{chr(10).join(html)}
{bug}{cap_html}
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }}); const E = Kit.eases; E.pop = E.pop || "back.out(1.5)";
const H0 = Env.build("#envbg", {json.dumps(th["env"])}, {{ seed: {spec.get("seed",7)}, W: {W}, H: {H}, palette: {env_pal} }}); Env.drift(tl, H0, 0, {total}, {{ amount: 0.8 }});
Fx.vignette("#root", {{ strength: 0.55 }}); Fx.grain("#root", {{ opacity: 0.07, tl, at: 0, dur: {total} }}); Fx.grade("#root", {json.dumps(spec.get("grade","filmic"))});
tl.fromTo("#bug", {{ opacity: 0 }}, {{ opacity: 0.7, duration: 0.9, ease: E.out }}, 0.9);
{chr(10).join(js)}
{cap_js}
window.__timelines["main"] = tl;
</script></body></html>'''
    (out / "index.html").write_text(doc)
    return total, warn

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("spec"); ap.add_argument("--out", required=True)
    ap.add_argument("--aspects", default="9x16,4x5,1x1,16x9"); ap.add_argument("--assets")
    a = ap.parse_args(); spec = json.loads(Path(a.spec).read_text()); assets = a.assets or str(Path(a.spec).parent / spec.get("assets_dir", "assets"))
    for asp in a.aspects.split(","):
        tot, warn = build(spec, asp, Path(a.out) / asp, assets)
        print(f"[{asp}] {ASP[asp][0]}x{ASP[asp][1]}  {tot}s  -> {Path(a.out)/asp}/index.html")
        for w_ in warn: print("   WARN", w_)
main()
