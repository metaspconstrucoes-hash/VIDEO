"""mograph3d.py — transparent-background 3D motion elements for compositing in HyperFrames/AE-style edits (Blender 5 / bpy, Cycles CPU).
  python mograph3d.py SCENE OUT_DIR [--frames 60] [--res 720 720] [--samples 24] [--color R G B] [--text "KZ"] [--still F]
SCENE: coin | bars | text3d | device | check | cards
Output: OUT_DIR/f_0001.png … RGBA (film transparent). Encode: see templates/showcase/README.md (VP9 alpha WebM).
Every animation value is computed per frame by our own easing (deterministic), not Blender's interpolation. Look: soft studio light, clearcoat/gold/glass materials, bevels on every edge (no razor-sharp CG edges).
Own geometry only; fonts: Blender's bundled Bfont unless --font path (OFL woff2 is NOT loadable by Blender: convert to ttf first)."""
import bpy, math, sys, os
from mathutils import Vector, Euler
a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
SCENE, OUT = a[0], a[1]
def opt(k, d, n=1, f=float):
    if k in a:
        i = a.index(k); v = [f(x) for x in a[i + 1:i + 1 + n]]
        return v if n > 1 else v[0]
    return d
N = int(opt("--frames", 60)); W, H = opt("--res", (720, 720), 2, int); SAMP = int(opt("--samples", 24)); STILL = opt("--still", None)
FLOOR = opt("--floor", None); TINT = tuple(opt("--color", (0.30, 0.45, 1.0), 3)) + (1,); TEXT = a[a.index("--text") + 1] if "--text" in a else "KZ"
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = SAMP; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 5
sc.render.resolution_x, sc.render.resolution_y = W, H; sc.render.film_transparent = True; sc.render.fps = 24; sc.frame_start, sc.frame_end = 1, N
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGBA"; sc.render.image_settings.color_depth = "8"
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Punchy"
# ---------- easing (ours) ----------
def bez(x1, y1, x2, y2):
    cx, bx = 3 * x1, 3 * (x2 - x1) - 3 * x1; ax = 1 - cx - bx; cy, by = 3 * y1, 3 * (y2 - y1) - 3 * y1; ay = 1 - cy - by
    def f(x):
        x = min(1, max(0, x)); lo, hi = 0.0, 1.0
        for _ in range(30):
            t = (lo + hi) / 2
            if ((ax * t + bx) * t + cx) * t < x: lo = t
            else: hi = t
        return ((ay * t + by) * t + cy) * t
    return f
OUTQ = bez(.22, 1, .36, 1); INOUT = bez(.76, 0, .24, 1); SETTLE = bez(0, .75, 0, .99)
def seg(t, a_, b_): return min(1, max(0, (t - a_) / (b_ - a_)))
def key(o, path, fr, v, idx=None):
    if idx is None: setattr(o, path, v); o.keyframe_insert(path, frame=fr)
    else:
        cur = list(getattr(o, path)); cur[idx] = v; setattr(o, path, cur); o.keyframe_insert(path, frame=fr, index=idx)
# ---------- materials ----------
def mat(name, col, rough=.3, metal=0, coat=0, trans=0, emit=None, es=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = col; b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    b.inputs["Coat Weight"].default_value = coat; b.inputs["Coat Roughness"].default_value = 0.05
    if trans: b.inputs["Transmission Weight"].default_value = trans; b.inputs["IOR"].default_value = 1.45
    if emit: b.inputs["Emission Color"].default_value = emit; b.inputs["Emission Strength"].default_value = es
    return m
def bevel(o, w=0.03, seg=4):
    m = o.modifiers.new("b", "BEVEL"); m.width = w; m.segments = seg; m.limit_method = "ANGLE"
    for p in o.data.polygons: p.use_smooth = True
def rbox(name, loc, size, m, r=0.08):
    bpy.ops.mesh.primitive_cube_add(location=loc); o = bpy.context.object; o.name = name; o.scale = [s / 2 for s in size]; o.data.materials.append(m)
    bpy.ops.object.transform_apply(scale=True); bevel(o, r, 6); return o
def text3d(s, size, ext, m, loc=(0, 0, 0), font=None):
    bpy.ops.object.text_add(location=loc); o = bpy.context.object; o.data.body = s; o.data.size = size; o.data.extrude = ext; o.data.bevel_depth = ext * .35; o.data.bevel_resolution = 4
    o.data.align_x = "CENTER"; o.data.align_y = "CENTER"; o.data.materials.append(m)
    if font: o.data.font = bpy.data.fonts.load(font)
    return o
GOLD = mat("gold", (1.0, .72, .25, 1), .22, 1.0); INK = mat("ink", (.02, .025, .04, 1), .25, 0, coat=1); WHITE = mat("white", (.9, .92, .96, 1), .35, 0, coat=.6)
BRAND = mat("brand", TINT, .28, 0, coat=1.0); GLASS = mat("glass", (.85, .93, 1, 1), .04, 0, trans=1.0)
def studio():
    """premium look: dark-to-light gradient world (reflections), 3 emissive softbox cards invisible to the camera but visible in reflections,
    key/rim area lights, optional shadow-catcher floor (soft grounded shadows land in the alpha)."""
    w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; nt = w.node_tree; nt.nodes.clear()
    tc = nt.nodes.new("ShaderNodeTexCoord"); sp = nt.nodes.new("ShaderNodeSeparateXYZ"); mr = nt.nodes.new("ShaderNodeMapRange"); ramp = nt.nodes.new("ShaderNodeValToRGB"); bg = nt.nodes.new("ShaderNodeBackground"); out = nt.nodes.new("ShaderNodeOutputWorld")
    mr.inputs[1].default_value = -1; mr.inputs[2].default_value = 1
    ramp.color_ramp.elements[0].color = (0.015, 0.02, 0.04, 1); ramp.color_ramp.elements[1].color = (0.55, 0.62, 0.8, 1)
    nt.links.new(tc.outputs["Generated"], sp.inputs[0]); nt.links.new(sp.outputs[2], mr.inputs[0]); nt.links.new(mr.outputs[0], ramp.inputs[0]); nt.links.new(ramp.outputs[0], bg.inputs[0]); nt.links.new(bg.outputs[0], out.inputs[0]); bg.inputs[1].default_value = 1.0
    def card(name, loc, size, strength, col):
        bpy.ops.mesh.primitive_plane_add(location=loc); p = bpy.context.object; p.name = name; p.scale = (size[0] / 2, size[1] / 2, 1)
        p.rotation_euler = (Vector((0, 0, .3)) - Vector(loc)).to_track_quat("Z", "Y").to_euler(); m = mat(name, col, 1, emit=col, es=strength); p.data.materials.append(m); p.visible_camera = False; p.visible_shadow = False
    card("sb_key", (5, -6, 5), (5, 3.5), 14, (1, .95, .88, 1)); card("sb_rim", (-7, 2, 3), (1.6, 7), 22, (.55, .72, 1, 1)); card("sb_top", (0, -2, 9), (8, 3), 8, (1, 1, 1, 1))
    for nm, loc, e, sz, col in [("key", (4, -5, 6), 500, 5, (1, .96, .9)), ("rim", (-6, 3, 4), 400, 4, (.6, .75, 1))]:
        bpy.ops.object.light_add(type="AREA", location=loc); l = bpy.context.object; l.data.energy = e; l.data.size = sz; l.data.color = col
        l.rotation_euler = (Vector((0, 0, .5)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    if FLOOR is not None:
        bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, FLOOR)); f = bpy.context.object; f.is_shadow_catcher = True
    sc.render.use_motion_blur = True; sc.render.motion_blur_position = "CENTER"; sc.render.motion_blur_shutter = 0.45
def camera(loc, tgt=(0, 0, 0), lens=60):
    bpy.ops.object.camera_add(location=loc); c = bpy.context.object; sc.camera = c; c.data.lens = lens
    c.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); c.data.dof.use_dof = True; c.data.dof.focus_distance = (Vector(loc) - Vector(tgt)).length; c.data.dof.aperture_fstop = 9.0; return c
def rig_for(*objs):
    r = bpy.data.objects.new("rig", None); sc.collection.objects.link(r)
    for o in objs:
        if o.type == "MESH":
            bpy.ops.object.select_all(action='DESELECT'); bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
        o.parent = r
    return r
if SCENE == "bars" and FLOOR is None: FLOOR = -0.22
studio(); objs = {}
# ---------- scenes ----------
if SCENE == "coin":
    cam = camera((0, -9, 0.6)); bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=1.6, depth=.26, rotation=(math.pi / 2, 0, 0)); c = bpy.context.object; c.data.materials.append(GOLD); bevel(c, .06, 8)
    bpy.ops.mesh.primitive_torus_add(major_radius=1.38, minor_radius=.05, rotation=(math.pi / 2, 0, 0), location=(0, -.14, 0)); rg = bpy.context.object; rg.data.materials.append(GOLD)
    t = text3d(TEXT, 1.2, .06, GOLD, (0, -.15, 0)); t.rotation_euler = (math.pi / 2, 0, 0)
    rig = rig_for(c, rg, t); c = rig
    for f in range(1, N + 1):
        u = (f - 1) / (N - 1); sc.frame_set(f)
        c.rotation_euler = (0, 0, math.radians(-30 + 390 * OUTQ(u) * 1.0)); c.location = (0, 0, .28 * math.sin(u * math.pi * 2) * 0.5 + (1 - SETTLE(seg(u, 0, .4))) * 3); s = .6 + .4 * OUTQ(seg(u, 0, .35)); c.scale = (s, s, s)
        for p in ("rotation_euler", "location", "scale"): c.keyframe_insert(p, frame=f)
elif SCENE == "bars":
    cam = camera((7, -11, 5.2), (0, 0, 1.6), 48); base = rbox("base", (0, 0, -.1), (7.5, 3, .2), WHITE, .08); vals = [.35, .55, .5, .8, 1.0]; bars = []
    for i, v in enumerate(vals):
        b = rbox("bar%d" % i, (-2.6 + i * 1.3, 0, .0), (.9, .9, 1), BRAND if i < 4 else GOLD, .12); b.location.z = 0; bars.append((b, v))
    for f in range(1, N + 1):
        u = (f - 1) / (N - 1); sc.frame_set(f)
        for i, (b, v) in enumerate(bars):
            g = OUTQ(seg(u, .08 + i * .09, .55 + i * .09)); h = max(.001, 3.6 * v * g); b.scale = (1, 1, h); b.location.z = h / 2
            b.keyframe_insert("scale", frame=f); b.keyframe_insert("location", frame=f)
    camera_loc = Vector((7, -11, 5.2))
    for f in range(1, N + 1):
        u = (f - 1) / (N - 1); ang = math.radians(-22 + 30 * INOUT(u)); R = 13.5; cam.location = (R * math.sin(-ang + .75), -R * math.cos(ang + .0), 5.2); cam.rotation_euler = (Vector((0, 0, 1.6)) - cam.location).to_track_quat("-Z", "Y").to_euler()
        cam.keyframe_insert("location", frame=f); cam.keyframe_insert("rotation_euler", frame=f)
elif SCENE == "text3d":
    cam = camera((0, -12, 0), (0, 0, 0), 70); t0 = text3d(TEXT, 2.4, .45, BRAND, (0, 0, 0)); t0.rotation_euler = (math.pi / 2, 0, 0); t = rig_for(t0)
    for f in range(1, N + 1):
        u = (f - 1) / (N - 1); sc.frame_set(f); k = OUTQ(seg(u, 0, .5))
        t.rotation_euler = (math.radians(70 * (1 - k)), 0, math.radians(-35 * (1 - k) + 6 * math.sin(u * math.pi))); t.location = (0, 0, -2 * (1 - k)); t.scale = [.6 + .4 * k] * 3
        for p in ("rotation_euler", "location", "scale"): t.keyframe_insert(p, frame=f)
elif SCENE == "device":
    cam = camera((0, -13, 0), (0, 0, 0), 62); body = rbox("phone", (0, 0, 0), (2.5, .26, 5.2), INK, .35)
    scr = rbox("screen", (0, -.14, 0), (2.28, .03, 4.96), mat("scr", (.04, .07, .2, 1), .2, 0, emit=(.22, .35, 1, 1), es=1.4), .22)
    items = [("c1", (-.3, -.2, 1.5), (1.7, .06, .9), WHITE), ("c2", (.3, -.2, .3), (1.7, .06, .9), BRAND), ("c3", (-.2, -.2, -.9), (1.7, .06, .9), GOLD)]; cards = []
    for n_, l, s_, m in items: cards.append(rbox(n_, l, s_, m, .1))
    for o in cards + [scr]: o.parent = body
    for f in range(1, N + 1):
        u = (f - 1) / (N - 1); sc.frame_set(f); k = OUTQ(seg(u, 0, .45))
        body.rotation_euler = (math.radians(8), math.radians(-28 + 40 * INOUT(u)), math.radians(-6 + 8 * u)); body.location = (0, 0, -3 * (1 - k)); body.scale = [.7 + .3 * k] * 3
        for p in ("rotation_euler", "location", "scale"): body.keyframe_insert(p, frame=f)
        for i, o in enumerate(cards):
            kk = OUTQ(seg(u, .3 + i * .1, .7 + i * .1)); o.location = (items[i][1][0] + (1 - kk) * 1.5, -.2 - 1.6 * kk * (1 + i * .35), items[i][1][2]); o.scale = (kk, kk, kk) if kk > 0.001 else (.001, .001, .001); o.keyframe_insert("location", frame=f); o.keyframe_insert("scale", frame=f)
elif SCENE == "check":
    cam = camera((0, -11, 0), (0, 0, 0), 62); bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=2.2, depth=.5, rotation=(math.pi / 2, 0, 0)); d = bpy.context.object; d.data.materials.append(BRAND); bevel(d, .12, 8)
    bpy.ops.mesh.primitive_cube_add(); c1 = bpy.context.object; c1.scale = (.22, .2, .9); c1.rotation_euler = (0, math.radians(-45), 0); c1.location = (-.55, -.4, -.2); c1.data.materials.append(WHITE); bevel(c1, .1, 5)
    bpy.ops.object.transform_apply(scale=True, rotation=False)
    bpy.ops.mesh.primitive_cube_add(); c2 = bpy.context.object; c2.scale = (.22, .2, 1.5); c2.rotation_euler = (0, math.radians(45), 0); c2.location = (.45, -.4, .2); c2.data.materials.append(WHITE); bevel(c2, .1, 5)
    bpy.ops.object.transform_apply(scale=True, rotation=False)
    d = rig_for(d, c1, c2)
    for f in range(1, N + 1):
        u = (f - 1) / (N - 1); sc.frame_set(f); k = OUTQ(seg(u, 0, .4)); pop = 1 + .1 * math.sin(seg(u, .35, .6) * math.pi)
        d.scale = [max(.001, k * pop)] * 3; d.rotation_euler = (0, 0, math.radians(-200 * (1 - k))); d.keyframe_insert("scale", frame=f); d.keyframe_insert("rotation_euler", frame=f)
        for o, a0 in ((c1, .35), (c2, .5)): g = OUTQ(seg(u, a0, a0 + .25)); o.scale = (1, 1, max(.001, g)); o.keyframe_insert("scale", frame=f)
elif SCENE == "cards":
    cam = camera((0, -14, 0), (0, 0, 0), 60); cs = []
    for i, m in enumerate([WHITE, BRAND, GOLD, INK]):
        c = rbox("card%d" % i, (0, 0, 0), (3.4, .12, 2.1), m, .12); cs.append(c)
    for f in range(1, N + 1):
        u = (f - 1) / (N - 1); sc.frame_set(f)
        for i, c in enumerate(cs):
            k = OUTQ(seg(u, .05 + i * .12, .6 + i * .12)); sp = INOUT(seg(u, .6, 1.0))
            c.location = (-4 * (1 - k) + 0, 0 - i * .35 * k, (1.5 - i * 1.0) * k + 0 * sp); c.rotation_euler = (math.radians(12 * k), math.radians(-24 * k + 24 * sp), math.radians(-8 + 8 * k + (3 - i) * 4 * sp)); c.scale = [max(.001, k)] * 3
            for p in ("location", "rotation_euler", "scale"): c.keyframe_insert(p, frame=f)
else:
    raise SystemExit("unknown scene " + SCENE)
os.makedirs(OUT, exist_ok=True); sc.render.filepath = OUT + "/f_"
if STILL is not None:
    sc.frame_set(int(STILL)); sc.render.filepath = OUT + "/still.png"; bpy.ops.render.render(write_still=True)
else:
    bpy.ops.render.render(animation=True)
