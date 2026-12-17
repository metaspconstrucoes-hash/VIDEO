#!/usr/bin/env python3
"""Motion Kit builder: spec.json (+ theme) -> a ready HyperFrames project (HTML + GSAP, one paused timeline).

  python3 toolkit/build.py toolkit/specs/construction-promo.json /tmp/out/construction-promo
  node .claude/skills/hyperframes/scripts/plugin-cli.mjs check|snapshot|render   (run inside the output dir)

Niche-independent: look comes from toolkit/themes/<theme>.json (+ spec.theme overrides), content from the spec.
Scene types: hook, cards, feature, stat, chat, morph, cta.  Formats: 9x16, 1x1, 4x5, 16x9.
Laws baked in (knowledge/05, 15, .claude/rules/motion.md): centred on the canvas axis, big type, one hero per beat,
fromTo-only tweens, blur-dissolve seams with overlap, word-wave captions, something moving every second.
"""
import argparse, html, json, os, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FORMATS = {"9x16": (1080, 1920), "1x1": (1080, 1080), "4x5": (1080, 1350), "16x9": (1920, 1080)}
SCENE_TYPES = ("hook", "cards", "feature", "stat", "chat", "morph", "cta")


def esc(s):
    return html.escape(str(s), quote=True)


def die(msg):
    sys.exit("build.py: " + msg)


def load_json(p):
    with open(p, encoding="utf-8") as fh:
        return json.load(fh)


def theme_of(spec):
    name = spec.get("theme", "construction")
    p = os.path.join(HERE, "themes", name + ".json")
    if not os.path.exists(p):
        die("unknown theme '%s' (have: %s)" % (name, ", ".join(sorted(x[:-5] for x in os.listdir(os.path.join(HERE, "themes")) if x.endswith(".json") and not x.startswith("_")))))
    t = load_json(p)
    t.update(spec.get("theme_overrides", {}))
    return t


def words_html(text, cls="w"):
    return " ".join('<span class="%s">%s</span>' % (cls, esc(w)) for w in str(text).split())


class Ctx:
    def __init__(self, spec, theme, outdir, specdir):
        self.spec, self.t, self.out, self.specdir = spec, theme, outdir, specdir
        fmt = spec.get("format", "9x16")
        if fmt not in FORMATS:
            die("format must be one of %s" % list(FORMATS))
        self.W, self.H = FORMATS[fmt]
        self.land = self.W > self.H
        self.CW = int(round(min(self.W * 0.667, 1000))) if not self.land else 1000
        self.X0 = (self.W - self.CW) // 2
        self.T0 = int(round(self.H * (float(spec.get('top', 0.20 if spec.get('captions') else 0.25)) if not self.land else 0.2)))
        self.u = min(self.W, self.H) / 1080.0  # type scale unit
        self.ds = float(theme.get('display_scale', 1.0))  # condensed display fonts (Bebas/Oswald) need larger size
        self.ov = float(spec.get("overlap", 0.25))
        self.images = {}

    def img(self, p):
        """copy an image into assets/img, return the relative src"""
        if not p:
            return ""
        src = p if os.path.isabs(p) else os.path.normpath(os.path.join(self.specdir, p))
        if not os.path.exists(src):
            alt = os.path.normpath(os.path.join(HERE, "..", p))
            if os.path.exists(alt):
                src = alt
            else:
                die("image not found: %s" % p)
        name = os.path.basename(src)
        os.makedirs(os.path.join(self.out, "assets", "img"), exist_ok=True)
        dst = os.path.join(self.out, "assets", "img", name)
        if not os.path.exists(dst):
            shutil.copy(src, dst)
        return "assets/img/" + name


# ---------------------------------------------------------------- scene builders: return (html, js)
# `sid` = scene dom id, `T` = scene start (global s), `D` = duration. JS uses the global timeline `tl` and Kit.

def sc_hook(c, s, sid, T, D):
    u, W, H, t = c.u, c.W, c.H, c.t
    bg = c.img(s.get("bg"))
    h1 = int(round((108 if not c.land else 96) * u * c.ds))
    top = int(H * (0.27 if not c.land else 0.24))
    parts = []
    if bg:
        parts.append('<div id="%s_bg" class="bgimg"><img src="%s" alt=""/></div><div class="shade"></div>' % (sid, bg))
    parts.append('<div class="stack" style="top:%dpx">' % top)
    if s.get("kicker"):
        parts.append('<div id="%s_k" class="kicker">%s</div>' % (sid, esc(s["kicker"])))
    parts.append('<div id="%s_h" class="h1" style="font-size:%dpx">%s</div>' % (sid, h1, words_html(s.get("headline", ""))))
    if s.get("sub"):
        parts.append('<div id="%s_s" class="sub">%s</div>' % (sid, esc(s["sub"])))
    parts.append("</div>")
    js = []
    if bg:
        js.append('Kit.push(tl,"#%s_bg",%.3f,%.3f,{from:1.0,to:1.09});' % (sid, T, D))
    k = T + 0.12
    if s.get("kicker"):
        js.append('Kit.up(tl,"#%s_k",%.3f,{y:20,d:0.45});' % (sid, k))
        k += 0.18
    js.append('Kit.words(tl,"#%s_h",%.3f,{});' % (sid, k))
    if s.get("sub"):
        js.append('Kit.up(tl,"#%s_s",%.3f,{y:24,d:0.5});' % (sid, k + 0.35))
    return "".join(parts), "\n".join(js)


def sc_cards(c, s, sid, T, D):
    u, W, H = c.u, c.W, c.H
    items = s.get("items", [])
    if not items:
        die("cards scene needs items")
    th = int(round((150 if not c.land else 108) * u * (1 if len(items) <= 4 else 0.82)))
    gap = int(round(th * 0.19))
    top = c.T0 + (int(th * 1.0) if s.get("title") else 0)
    parts = []
    if s.get("title"):
        parts.append('<div id="%s_t" class="title" style="left:0;width:%dpx;top:%dpx">%s</div>' % (sid, W, c.T0 - int(th * 0.2), esc(s["title"])))
    js = []
    if s.get("title"):
        js.append('Kit.up(tl,"#%s_t",%.3f,{y:24,d:0.5});' % (sid, T + 0.1))
    hl = s.get("highlight")
    for i, it in enumerate(items):
        label = it if isinstance(it, str) else it.get("label", "")
        y = top + i * (th + gap)
        fill = '<div id="%s_f%d" class="tilefill"></div>' % (sid, i) if hl == i else ""
        parts.append('<div id="%s_c%d" class="tile" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx;border-radius:%dpx">%s<i></i><b style="font-size:%dpx">%s</b></div>'
                     % (sid, i, c.X0, y, c.CW, th, int(th * 0.21), fill, int(th * 0.41), esc(label)))
        js.append('Kit.up(tl,"#%s_c%d",%.3f,{y:44,scale:0.94,d:0.5});' % (sid, i, T + 0.25 + i * 0.075))
    if hl is not None and 0 <= hl < len(items):
        th_t = T + 0.25 + len(items) * 0.075 + 0.5 + float(s.get("highlight_delay", 0.6))
        th_t = min(th_t, T + D - 0.8)
        js.append('tl.fromTo("#%s_f%d",{opacity:0},{opacity:1,duration:0.3,ease:"power2.out",immediateRender:false},%.3f);' % (sid, hl, th_t))
        js.append('Kit.press(tl,"#%s_c%d",%.3f,0.97);' % (sid, hl, th_t))
    return "".join(parts), "\n".join(js)


def sc_feature(c, s, sid, T, D):
    u, W, H = c.u, c.W, c.H
    ch = int(min(c.CW * 0.85, H * 0.42))
    img = c.img(s.get("image"))
    parts = ['<div id="%s_card" class="hero" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx"><div id="%s_img" class="heroimg"><img src="%s" alt=""/></div>' % (sid, c.X0, c.T0, c.CW, ch, sid, img)]
    if s.get("tag"):
        parts.append('<div id="%s_tag" class="tag" style="font-size:%dpx">%s</div>' % (sid, int(40 * u), esc(s["tag"])))
    parts.append("</div>")
    y = c.T0 + ch + int(48 * u)
    if s.get("title"):
        parts.append('<div id="%s_ti" class="title" style="left:0;width:%dpx;top:%dpx">%s</div>' % (sid, W, y, esc(s["title"])))
        y += int(110 * u)
    chips = s.get("chips", [])
    if chips:
        parts.append('<div id="%s_ch" class="chips" style="top:%dpx;width:%dpx;left:%dpx">%s</div>' % (sid, y, c.CW, c.X0, "".join('<span class="chip">%s</span>' % esc(x) for x in chips)))
    js = ['Kit.up(tl,"#%s_card",%.3f,{y:70,scale:0.95,d:0.65});' % (sid, T + 0.15),
          'Kit.push(tl,"#%s_img",%.3f,%.3f,{from:1.0,to:1.1,x1:-14});' % (sid, T + 0.15, D - 0.15)]
    if s.get("tag"):
        js.append('tl.fromTo("#%s_tag",{opacity:0,scale:0.7,y:14},{opacity:1,scale:1,y:0,duration:0.4,ease:Kit.eases.pop},%.3f);' % (sid, T + 0.85))
    if s.get("title"):
        js.append('Kit.up(tl,"#%s_ti",%.3f,{y:24,d:0.5});' % (sid, T + 1.0))
    if chips:
        js.append('Kit.up(tl,"#%s_ch .chip",%.3f,{y:18,d:0.4,stagger:0.08});' % (sid, T + 1.25))
    return "".join(parts), "\n".join(js)


def sc_stat(c, s, sid, T, D):
    u, W, H = c.u, c.W, c.H
    fs = int(min(W, H) * (0.26 if not c.land else 0.3))
    top = int(H * (0.30 if not c.land else 0.22))
    val = float(s.get("value", 0))
    dec = int(s.get("decimals", 0))
    parts = ['<div class="stack" style="top:%dpx">' % top]
    if s.get("kicker"):
        parts.append('<div id="%s_k" class="kicker">%s</div>' % (sid, esc(s["kicker"])))
    parts.append('<div id="%s_n" class="bignum" style="font-size:%dpx">0</div>' % (sid, fs))
    parts.append('<div id="%s_l" class="title" style="position:static">%s</div>' % (sid, esc(s.get("label", ""))))
    if s.get("note"):
        parts.append('<div id="%s_o" class="sub">%s</div>' % (sid, esc(s["note"])))
    parts.append("</div>")
    js = []
    if s.get("kicker"):
        js.append('Kit.up(tl,"#%s_k",%.3f,{y:20,d:0.45});' % (sid, T + 0.1))
    js.append('tl.fromTo("#%s_n",{opacity:0,scale:0.9},{opacity:1,scale:1,duration:0.45,ease:Kit.eases.out},%.3f);' % (sid, T + 0.2))
    js.append('Kit.count(tl,"#%s_n",%.3f,%.3f,{from:0,to:%s,dec:%d,prefix:%s,suffix:%s});' % (
        sid, T + 0.25, min(1.4, D * 0.5), json.dumps(val), dec, json.dumps(s.get("prefix", "")), json.dumps(s.get("suffix", ""))))
    js.append('Kit.up(tl,"#%s_l",%.3f,{y:26,d:0.5});' % (sid, T + 0.7))
    if s.get("note"):
        js.append('Kit.up(tl,"#%s_o",%.3f,{y:20,d:0.5});' % (sid, T + 1.0))
    return "".join(parts), "\n".join(js)


def sc_chat(c, s, sid, T, D):
    u, W, H = c.u, c.W, c.H
    msgs = s.get("messages", [])
    if not msgs:
        die("chat scene needs messages")
    fs = int(46 * u)
    bh = int(fs * 2.1)
    gap = int(24 * u)
    parts = ['<div class="chatcol" style="left:%dpx;top:%dpx;width:%dpx">' % (c.X0, c.T0, c.CW)]
    js = []
    t = T + 0.3
    for i, m in enumerate(msgs):
        side = "in" if m.get("from", "in") == "in" else "out"
        txt = m.get("text", "")
        parts.append('<div class="row %s" style="min-height:%dpx;margin-bottom:%dpx">' % (side, bh, gap))
        if side == "in":
            parts.append('<div id="%s_d%d" class="bubble in dots"><span></span><span></span><span></span></div>' % (sid, i))
        parts.append('<div id="%s_m%d" class="bubble %s" style="font-size:%dpx">%s</div></div>' % (sid, i, side, fs, esc(txt)))
        if side == "in":
            js.append('tl.fromTo("#%s_d%d",{opacity:0,scale:0.6},{opacity:1,scale:1,duration:0.25,ease:Kit.eases.pop},%.3f);' % (sid, i, t))
            js.append('tl.fromTo("#%s_d%d",{opacity:1},{opacity:0,duration:0.12,ease:"none",immediateRender:false},%.3f);' % (sid, i, t + 0.75))
            t += 0.75
        js.append('tl.fromTo("#%s_m%d",{opacity:0,scale:0.6,y:24},{opacity:1,scale:1,y:0,duration:0.38,ease:Kit.eases.pop},%.3f);' % (sid, i, t))
        t += float(m.get("gap", 0.9))
    parts.append("</div>")
    return "".join(parts), "\n".join(js)


def sc_morph(c, s, sid, T, D):
    u, W, H = c.u, c.W, c.H
    ch = int(c.CW * 0.62)
    cx, cy = W // 2, c.T0 + ch // 2 + int(80 * u)
    pill = int(150 * u)
    parts = ['<div id="%s_box" class="morphbox" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx;border-radius:%dpx;margin-left:%dpx;margin-top:%dpx">' % (
        sid, cx, cy, pill, pill, pill // 2, -pill // 2, -pill // 2)]
    parts.append('<div id="%s_in" class="morphin"><div class="mt" style="font-size:%dpx">%s</div><div class="ms" style="font-size:%dpx">%s</div>' % (
        sid, int(70 * u), esc(s.get("title", "")), int(40 * u), esc(s.get("sub", ""))))
    if s.get("button"):
        parts.append('<div id="%s_b" class="btn" style="font-size:%dpx">%s</div>' % (sid, int(42 * u), esc(s["button"])))
    parts.append("</div></div>")
    t1 = T + 0.4
    js = ['tl.fromTo("#%s_box",{opacity:0,scale:0.4},{opacity:1,scale:1,duration:0.5,ease:Kit.eases.pop},%.3f);' % (sid, T + 0.1),
          'Kit.morph(tl,"#%s_box",%.3f,{width:%d,height:%d,borderRadius:%d,marginLeft:%d,marginTop:%d},{width:%d,height:%d,borderRadius:%d,marginLeft:%d,marginTop:%d},0.6);' % (
              sid, t1 + 0.35, pill, pill, pill // 2, -pill // 2, -pill // 2, c.CW, ch, int(46 * u), -c.CW // 2, -ch // 2),
          'tl.fromTo("#%s_in",{opacity:0,y:20},{opacity:1,y:0,duration:0.45,ease:Kit.eases.out},%.3f);' % (sid, t1 + 0.75)]
    if s.get("button"):
        js.append('Kit.press(tl,"#%s_b",%.3f,0.93);' % (sid, t1 + 1.9))
    return "".join(parts), "\n".join(js)


def sc_cta(c, s, sid, T, D):
    u, W, H = c.u, c.W, c.H
    logo = c.img(s.get("logo") or c.spec.get("logo"))
    top = int(H * (0.25 if not c.land else 0.12))
    parts = ['<div class="stack" style="top:%dpx">' % top]
    if logo:
        lw = int(300 * u)
        parts.append('<div id="%s_lg" class="logo" style="width:%dpx"><img src="%s" alt=""/></div>' % (sid, lw, logo))
    parts.append('<div id="%s_h" class="h1" style="font-size:%dpx">%s</div>' % (sid, int(92 * u * c.ds), words_html(s.get("headline", ""))))
    if s.get("button"):
        parts.append('<div class="btnwrap"><div id="%s_r" class="ringel"></div><div id="%s_b" class="btn" style="font-size:%dpx">%s</div></div>' % (sid, sid, int(52 * u), esc(s["button"])))
    if s.get("contact"):
        parts.append('<div id="%s_c" class="contact">%s</div>' % (sid, esc(s["contact"])))
    parts.append("</div>")
    js = []
    k = T + 0.1
    if logo:
        js.append('tl.fromTo("#%s_lg",{opacity:0,scale:0.85},{opacity:1,scale:1,duration:0.6,ease:Kit.eases.out},%.3f);' % (sid, k))
        k += 0.35
    js.append('Kit.words(tl,"#%s_h",%.3f,{});' % (sid, k))
    if s.get("button"):
        js.append('Kit.up(tl,"#%s_b",%.3f,{y:30,d:0.5});' % (sid, k + 0.55))
        cl = min(T + D - 0.9, k + 1.6)
        js.append('Kit.press(tl,"#%s_b",%.3f,0.94);Kit.ring(tl,"#%s_r",%.3f);' % (sid, cl, sid, cl))
    if s.get("contact"):
        js.append('Kit.up(tl,"#%s_c",%.3f,{y:20,d:0.5});' % (sid, k + 0.9))
    js.append('Kit.push(tl,"#%s .stack",%.3f,%.3f,{from:1.0,to:1.04});' % (sid, T, D))
    return "".join(parts), "\n".join(js)


BUILDERS = dict(hook=sc_hook, cards=sc_cards, feature=sc_feature, stat=sc_stat, chat=sc_chat, morph=sc_morph, cta=sc_cta)


# ---------------------------------------------------------------- css
def css(c):
    t, W, H, u = c.t, c.W, c.H, c.u
    light = t.get("mode") == "light"
    a1, a2, a3 = t["accent"]
    ink, dim = t["ink"], t["ink_dim"]
    cap_fs = int(60 * u)
    cap_top = int(H * 0.651) if not c.land else H - int(190 * u)
    fonts = load_json(os.path.join(HERE, "fonts", "fonts.json"))
    ff = ""
    for fam in {t["font_display"], t["font_body"]}:
        if fam not in fonts:
            die("font '%s' not in toolkit/fonts/fonts.json (have %s)" % (fam, list(fonts)))
        for fn in fonts[fam]["files"]:
            ff += "@font-face{font-family:'%s';font-style:normal;font-weight:%s;font-display:block;src:url('assets/fonts/%s') format('woff2');}\n" % (fam, fonts[fam]["weight"], fn)
    cardbg = t["card"]
    return ff + """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:%(W)dpx;height:%(H)dpx;overflow:hidden;background:%(bg)s}
#root{position:relative;width:%(W)dpx;height:%(H)dpx;background:%(bgcss)s;overflow:hidden;font-family:'%(fb)s',sans-serif;color:%(ink)s}
.scene{position:absolute;inset:0;overflow:hidden}
.bgimg{position:absolute;left:-6%%;top:-6%%;width:112%%;height:112%%;transform-origin:50%% 40%%}
.bgimg img{width:100%%;height:100%%;object-fit:cover;display:block}
.shade{position:absolute;inset:0;background:%(shade)s}
.stack{position:absolute;left:%(x0)dpx;width:%(cw)dpx;display:flex;flex-direction:column;align-items:center;text-align:center;gap:%(gap)dpx;transform-origin:50%% 30%%}
.kicker{font-family:'%(fd)s',sans-serif;font-weight:700;font-size:%(kfs)dpx;letter-spacing:.18em;text-transform:uppercase;color:%(a1)s}
.h1{font-family:'%(fd)s',sans-serif;font-weight:%(dw)s;letter-spacing:-.02em;line-height:1.04;color:%(ink)s}
.h1 .w,.w{display:inline-block}
.sub{font-family:'%(fb)s',sans-serif;font-weight:600;font-size:%(sfs)dpx;color:%(dim)s;line-height:1.3}
.title{position:absolute;text-align:center;font-family:'%(fd)s',sans-serif;font-weight:700;font-size:%(tfs)dpx;letter-spacing:-.01em;color:%(ink)s}
.bignum{font-family:'%(fd)s',sans-serif;font-weight:%(dw)s;letter-spacing:-.03em;line-height:1;background:linear-gradient(135deg,%(a1)s,%(a2)s 55%%,%(a3)s);-webkit-background-clip:text;background-clip:text;color:transparent}
.tile{position:absolute;display:flex;align-items:center;padding:0 %(pad)dpx;gap:%(tgap)dpx;overflow:hidden;background:%(card)s;border:2px solid %(cborder)s;box-shadow:%(shadow)s}
.tile i{width:%(dot)dpx;height:%(dot)dpx;border-radius:50%%;background:linear-gradient(135deg,%(a1)s,%(a3)s);flex:none;position:relative;z-index:1}
.tile b{font-family:'%(fd)s',sans-serif;font-weight:700;letter-spacing:-.02em;position:relative;z-index:1;color:%(ink)s}
.tilefill{position:absolute;inset:0;background:linear-gradient(90deg,%(a2)s,%(a3)s);opacity:0}
.hero{position:absolute;border-radius:%(rad)dpx;overflow:hidden;background:%(card)s;box-shadow:%(shadow)s,inset 0 0 0 2px %(cborder)s}
.heroimg{position:absolute;inset:0;transform-origin:34%% 58%%}.heroimg img{width:100%%;height:100%%;object-fit:cover;display:block}
.tag{position:absolute;left:28px;bottom:28px;font-family:'%(fd)s',sans-serif;font-weight:700;padding:16px 32px;border-radius:999px;background:linear-gradient(90deg,%(a2)s,%(a3)s);color:#fff;box-shadow:0 10px 30px rgba(0,0,0,.35)}
.chips{position:absolute;display:flex;gap:16px;justify-content:center;flex-wrap:wrap}
.chip{font-family:'%(fb)s',sans-serif;font-weight:800;font-size:%(chfs)dpx;padding:14px 30px;border-radius:999px;background:%(card)s;color:%(dim)s;border:2px solid %(cborder)s}
.chatcol{position:absolute}.row{position:relative;display:flex}.row.in{justify-content:flex-start}.row.out{justify-content:flex-end}
.bubble{font-family:'%(fb)s',sans-serif;font-weight:600;padding:.55em 1em;border-radius:1.1em;max-width:82%%;line-height:1.25}
.bubble.in{background:%(bin)s;color:%(binink)s}.bubble.out{background:linear-gradient(135deg,%(a2)s,%(a3)s);color:#fff}
.bubble.dots{position:absolute;left:0;top:0;display:flex;gap:8px;padding:.9em 1.1em}.bubble.dots span{width:14px;height:14px;border-radius:50%%;background:%(dim)s;opacity:.8}
.morphbox{position:absolute;background:%(card)s;border:2px solid %(cborder)s;box-shadow:%(shadow)s;overflow:hidden;display:flex;align-items:center;justify-content:center}
.morphin{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:%(gap)dpx;text-align:center;padding:0 40px}
.mt{font-family:'%(fd)s',sans-serif;font-weight:700;letter-spacing:-.02em}.ms{font-weight:600;color:%(dim)s}
.btnwrap{position:relative;display:flex;justify-content:center;margin-top:%(gap)dpx}
.btn{font-family:'%(fd)s',sans-serif;font-weight:700;padding:.5em 1.4em;border-radius:999px;background:linear-gradient(90deg,%(a2)s,%(a3)s);color:#fff;box-shadow:0 14px 40px rgba(0,0,0,.35);position:relative}
.ringel{position:absolute;left:50%%;top:50%%;width:200px;height:200px;margin:-100px 0 0 -100px;border-radius:50%%;border:6px solid %(a1)s;opacity:0}
.logo img{width:100%%;display:block}.contact{font-family:'%(fb)s',sans-serif;font-weight:700;font-size:%(sfs)dpx;color:%(dim)s;letter-spacing:.04em}
#caps{position:absolute;left:0;top:0;width:%(W)dpx;height:%(H)dpx;pointer-events:none}
#capshade{position:absolute;left:0;right:0;bottom:0;height:%(shadeh)dpx;background:linear-gradient(180deg,rgba(0,0,0,0),%(capshade)s)}
.cap{position:absolute;left:%(x0)dpx;width:%(cw)dpx;top:%(captop)dpx;text-align:center;font-family:'%(fd)s',sans-serif;font-weight:800;font-size:%(capfs)dpx;line-height:1.12;letter-spacing:-.01em;opacity:0;transform-origin:50%% 100%%;text-shadow:%(capts)s}
.cap .cw{display:inline-block}
""" % dict(W=W, H=H, bg=t["bg"], bgcss=t["bg_css"], fb=t["font_body"], fd=t["font_display"], ink=ink, dim=dim, a1=a1, a2=a2, a3=a3,
           shade=t.get("shade", "linear-gradient(180deg,rgba(5,9,17,.78),rgba(5,9,17,.66) 45%,rgba(5,9,17,.82))"), x0=c.X0, cw=c.CW,
           gap=int(30 * u), kfs=int(34 * u), dw=t.get("display_weight", 800), sfs=int(46 * u), tfs=int(74 * u * c.ds),
           pad=int(40 * u), tgap=int(28 * u), dot=int(26 * u), card=cardbg, cborder=t["card_border"], shadow=t["shadow"], rad=int(t.get("radius", 34) * u),
           chfs=int(34 * u), bin=t.get("bubble_in", "#e5e5ea" if light else "rgba(255,255,255,.12)"), binink=t.get("bubble_in_ink", "#1c1c1e" if light else ink),
           shadeh=int(H * 0.32), capshade=("rgba(255,255,255,.0)" if light else "rgba(5,9,17,.55)"), captop=cap_top, capfs=cap_fs,
           capts=("none" if light else "0 4px 24px rgba(0,0,0,.45)"))


# ---------------------------------------------------------------- captions
def captions(c, caps, total):
    if not caps:
        return "", ""
    parts, js = ['<div id="caps" class="clip" data-start="0" data-duration="%.3f" data-track-index="2"><div id="capshade"></div>' % total], []
    hl = c.t.get("caption_hl", c.t["accent"][0])
    for i, cp in enumerate(caps):
        ws = str(cp["text"]).split()
        s, e = float(cp["start"]), float(cp["end"])
        if "words" in cp:
            ts = [float(x) for x in cp["words"]]
        else:
            w = [max(len(x), 2) for x in ws]
            tot, acc, ts = float(sum(w)), 0.0, []
            span = max(e - s - 0.1, 0.3)
            for x in w:
                ts.append(round(s + 0.05 + span * acc / tot, 3))
                acc += x
        parts.append('<div id="cap%d" class="cap">%s</div>' % (i, " ".join('<span id="cap%d_%d" class="cw">%s</span>' % (i, j, esc(x)) for j, x in enumerate(ws))))
        js.append('Kit.captionLine(tl,"cap%d",%.3f,%.3f,%s,{hl:%s,ink:%s});' % (i, s, e, json.dumps(ts), json.dumps(hl), json.dumps(c.t["ink"])))
    parts.append("</div>")
    return "".join(parts), "\n".join(js)


# ---------------------------------------------------------------- main
def build(spec_path, outdir):
    spec = load_json(spec_path)
    specdir = os.path.dirname(os.path.abspath(spec_path))
    theme = theme_of(spec)
    scenes = spec.get("scenes", [])
    if not scenes:
        die("spec needs scenes")
    os.makedirs(outdir, exist_ok=True)
    c = Ctx(spec, theme, outdir, specdir)
    # fonts
    fdir = os.path.join(outdir, "assets", "fonts")
    os.makedirs(fdir, exist_ok=True)
    fonts = load_json(os.path.join(HERE, "fonts", "fonts.json"))
    for fam in {theme["font_display"], theme["font_body"]}:
        for fn in fonts[fam]["files"]:
            shutil.copy(os.path.join(HERE, "fonts", fn), fdir)
    shutil.copy(os.path.join(HERE, "motion", "kit.js"), os.path.join(outdir, "kit.js"))

    t, htmls, jss, starts = 0.0, [], [], []
    for i, s in enumerate(scenes):
        ty = s.get("type")
        if ty not in SCENE_TYPES:
            die("scene %d: unknown type '%s' (have %s)" % (i, ty, SCENE_TYPES))
        D = float(s.get("duration", 4))
        T = t
        sid = "s%d" % i
        h, j = BUILDERS[ty](c, s, sid, T, D)
        htmls.append('<div id="%s" class="scene clip" data-start="%.3f" data-duration="%.3f" data-track-index="1">%s</div>' % (sid, T, D, h))
        tr = []
        if i > 0:
            tr.append('Kit.sceneIn(tl,"#%s",%.3f,%.3f);' % (sid, T, c.ov))
        if i < len(scenes) - 1:
            tr.append('Kit.sceneOut(tl,"#%s",%.3f,%.3f);' % (sid, T + D - c.ov, c.ov))
        jss.append("// scene %d (%s)\n%s\n%s" % (i, ty, j, "\n".join(tr)))
        starts.append(T)
        t = T + D - (c.ov if i < len(scenes) - 1 else 0)
    total = round(t, 3)
    ch, cj = captions(c, spec.get("captions", []), total)
    audio = ""
    if spec.get("audio"):
        a = spec["audio"]
        src = a if os.path.isabs(a) else os.path.normpath(os.path.join(specdir, a))
        os.makedirs(os.path.join(outdir, "assets", "audio"), exist_ok=True)
        dst = os.path.join(outdir, "assets", "audio", os.path.basename(src))
        if not os.path.exists(src):
            die("audio not found: %s" % src)
        shutil.copy(src, dst)
        audio = '<audio id="soundtrack" class="clip" src="assets/audio/%s" data-start="0" data-duration="%.3f" data-track-index="5" data-volume="1"></audio>' % (os.path.basename(src), total)
    page = """<!doctype html>
<html lang="%(lang)s"><head><meta charset="UTF-8"/><meta name="viewport" content="width=%(W)d, height=%(H)d"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<script src="kit.js"></script>
<style>%(css)s</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="%(total).3f" data-width="%(W)d" data-height="%(H)d">
%(scenes)s
%(caps)s
%(audio)s
</div>
<script>
window.__timelines = window.__timelines || {};
const tl = gsap.timeline({ paused: true });
%(js)s
%(cj)s
window.__timelines["main"] = tl;
</script></body></html>
""" % dict(lang=spec.get("lang", "pt-AO"), W=c.W, H=c.H, css=css(c), total=total, scenes="\n".join(htmls), caps=ch, audio=audio, js="\n".join(jss), cj=cj)
    with open(os.path.join(outdir, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(page)
    name = spec.get("name", os.path.basename(os.path.normpath(outdir)))
    for fn, content in (("hyperframes.json", {"$schema": "https://hyperframes.heygen.com/schema/hyperframes.json", "registry": "https://raw.githubusercontent.com/heygen-com/hyperframes/main/registry",
                                              "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}, "media": {"autoProxy": True}, "authoringSkill": "hyperframes"}),
                        ("meta.json", {"id": name, "name": name, "createdAt": "2026-12-17T00:00:00.000Z"}),
                        ("package.json", {"name": name, "private": True, "type": "module"})):
        with open(os.path.join(outdir, fn), "w") as fh:
            json.dump(content, fh, indent=1)
    print("built %s  %dx%d  %.2fs  %d scenes  theme=%s" % (outdir, c.W, c.H, total, len(scenes), spec.get("theme", "construction")))
    return total


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("outdir")
    a = ap.parse_args()
    build(a.spec, a.outdir)
