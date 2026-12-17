"""Procedural modern villa — Blender (bpy 5) Cycles render. Usage:
  python villa.py OUT_DIR [--frames N] [--start S] [--res W H] [--samples N] [--still F]
Concrete cantilevered slabs, floor-to-ceiling glass, timber slat screen, pool, warm interior light, dusk sky.
Camera: slow dolly+orbit (frames 1..N). Deterministic. Own geometry/materials only (no third-party assets)."""
import bpy, math, sys, os
from mathutils import Vector
a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
out = a[0]
def opt(k, d, n=1, f=float):
    if k in a:
        i = a.index(k); v = [f(x) for x in a[i + 1:i + 1 + n]]
        return v if n > 1 else v[0]
    return d
N = int(opt("--frames", 96)); W, H = opt("--res", (1080, 1920), 2, int); SAMP = int(opt("--samples", 48)); START = int(opt("--start", 1)); STILL = opt("--still", None)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = SAMP; sc.cycles.use_denoising = True
sc.cycles.max_bounces = 6; sc.render.resolution_x, sc.render.resolution_y = W, H; sc.render.resolution_percentage = 100
sc.frame_start, sc.frame_end = 1, N; sc.render.fps = 24
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Punchy"; sc.view_settings.exposure = 0.4
def mat(name, col, rough=0.5, metal=0, emit=None, es=0, trans=0, ior=1.45):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = col; b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    if trans: b.inputs["Transmission Weight"].default_value = trans; b.inputs["IOR"].default_value = ior
    if emit: b.inputs["Emission Color"].default_value = emit; b.inputs["Emission Strength"].default_value = es
    return m
conc = mat("concrete", (0.46, 0.45, 0.43, 1), 0.82); dark = mat("dark", (0.02, 0.022, 0.026, 1), 0.35, 0.6)
wood = mat("wood", (0.33, 0.17, 0.07, 1), 0.55); glass = mat("glass", (0.75, 0.88, 0.95, 1), 0.02, 0, trans=1.0)
warm = mat("warm", (1, 0.62, 0.28, 1), 0.5, emit=(1, 0.55, 0.2, 1), es=1.1); grass = mat("grass", (0.035, 0.055, 0.03, 1), 0.95)
water = mat("water", (0.05, 0.45, 0.6, 1), 0.02, 0, emit=(0.1, 0.7, 0.9, 1), es=1.0); stone = mat("stone", (0.6, 0.57, 0.52, 1), 0.7)
tree = mat("tree", (0.012, 0.03, 0.012, 1), 0.9)
def box(n, loc, size, m):
    bpy.ops.mesh.primitive_cube_add(location=loc); o = bpy.context.object; o.name = n; o.scale = [s / 2 for s in size]; o.data.materials.append(m); return o
box("ground", (0, 0, -0.05), (160, 160, 0.1), grass)
box("deck", (0, -6, 0.1), (30, 30, 0.2), stone)
box("pool", (3, -11, 0.19), (12, 4.2, 0.06), water)
box("poolrim", (3, -11, 0.16), (12.8, 5.0, 0.04), conc)
# ground floor: glazed volume under cantilever
box("gf_slab", (0, 0, 0.25), (16, 8, 0.3), conc)
box("gf_glass_front", (0, -3.95, 1.8), (13, 0.06, 3.1), glass)
box("gf_glass_side", (6.45, -0.5, 1.8), (0.06, 6.5, 3.1), glass)
box("gf_back", (0, 3.95, 1.8), (16, 0.3, 3.2), dark)
box("gf_left", (-7.85, 0, 1.8), (0.3, 8, 3.2), conc)
box("gf_interior_glow", (0, 3.7, 1.6), (12.4, 0.1, 2.8), warm)  # warm volume behind the glass reads as lit interior
for i in range(7): box("mull%d" % i, (-6.5 + i * 13 / 6, -3.97, 1.8), (0.08, 0.1, 3.1), dark)
# upper floor: long cantilevered box, timber slats
box("roof1", (-1.5, -1.8, 3.65), (21, 11, 0.45), conc)
box("up_core", (-3, -1.2, 5.3), (12, 6.4, 2.8), dark)
box("up_glass", (3.2, -4.55, 5.3), (7.2, 0.06, 2.6), glass)
box("up_warm", (3.2, -1.0, 5.2), (6.8, 0.1, 2.4), warm)
for i in range(34): box("slat%d" % i, (-8.6 + i * 0.32, -4.6, 5.3), (0.11, 0.18, 2.8), wood)
box("roof2", (-0.5, -1.4, 6.85), (17.5, 9, 0.35), conc)
box("column", (8.2, -5.2, 1.9), (0.35, 0.35, 3.4), conc)
box("column2", (8.2, -8.2, 1.9), (0.35, 0.35, 3.4), conc)
for i in range(4): box("strip%d"%i, (-4.5+i*3, 0.5, 3.0), (0.12, 5, 0.04), mat("strip%d"%i,(1,.8,.6,1),.5,emit=(1,.75,.5,1),es=25))
box("sofa", (-2, 1.2, 0.85), (3.6, 1.1, 0.7), dark); box("table", (1.5, 0.2, 0.75), (1.8, 1.0, 0.1), wood); box("island", (4.2, 2.2, 1.0), (2.6, 0.9, 1.0), conc)
bpy.ops.object.light_add(type="AREA", location=(0, -6, 3)); L = bpy.context.object; L.data.energy = 900; L.data.size = 10; L.data.color = (1, 0.7, 0.45); L.rotation_euler = (math.radians(100), 0, 0)
# trees (simple stacked icospheres) for depth
import random; r = random.Random(7)
for i in range(16):
    x = r.uniform(-30, 30); y = r.uniform(14, 40) * (1 if i % 2 else 1)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, location=(x, y, 4.5), radius=r.uniform(2.6, 4)); o = bpy.context.object; o.scale.z = 1.3; o.data.materials.append(tree)
    box("trunk", (x, y, 1.5), (0.35, 0.35, 3), wood)
# sky: Nishita dusk
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; nt = w.node_tree; nt.nodes.clear()
sk = nt.nodes.new("ShaderNodeTexSky"); sk.sky_type = "MULTIPLE_SCATTERING"; sk.sun_elevation = math.radians(-1.2); sk.sun_rotation = math.radians(210); sk.air_density = 1.6; sk.aerosol_density = 2.0
bg = nt.nodes.new("ShaderNodeBackground"); bg.inputs["Strength"].default_value = 0.55; o = nt.nodes.new("ShaderNodeOutputWorld")
nt.links.new(sk.outputs[0], bg.inputs[0]); nt.links.new(bg.outputs[0], o.inputs[0])
# camera: dolly + orbit, target = villa centre
bpy.ops.object.camera_add(); cam = bpy.context.object; sc.camera = cam; cam.data.lens = 28; cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = 5.6
tgt = Vector((1, -2, 3.0)); cam.data.dof.focus_distance = 22
def pose(t):  # t 0..1
    e = t * t * (3 - 2 * t); ang = math.radians(-32 + 40 * e); R = 25 - 7 * e; z = 1.5 + 1.8 * e
    cam.location = (tgt.x + R * math.sin(ang), tgt.y - R * math.cos(ang), z)
    d = tgt - cam.location; cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    cam.keyframe_insert("location", frame=fr); cam.keyframe_insert("rotation_euler", frame=fr)
for fr in range(1, N + 1): pose((fr - 1) / max(1, N - 1))
os.makedirs(out, exist_ok=True)
sc.render.image_settings.file_format = "PNG"; sc.render.filepath = out + "/f_"
if STILL is not None:
    sc.frame_set(int(STILL)); sc.render.filepath = out + "/still.png"; bpy.ops.render.render(write_still=True)
else:
    sc.frame_start = START; bpy.ops.render.render(animation=True)
