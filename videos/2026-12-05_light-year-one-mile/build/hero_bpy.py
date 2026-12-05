"""Blender (Cycles CPU) hero stills, illustration only (sizes/labels are drawn by the compositor):
ruler.png  — macro shot of a steel ruler, 0 to 1 inch in focus (the 'Sun to Earth = 1 inch' stage)
road.png   — a straight road at dusk running to the horizon with a mile-marker sign (the 'light-year = 1 mile' stage)"""
import bpy, math, os
from mathutils import Vector
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'assets'); os.makedirs(OUT, exist_ok=True)
INCH = 0.0254

def reset(samples=48):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = samples
    try: sc.cycles.use_denoising = True
    except Exception: pass
    sc.render.resolution_x, sc.render.resolution_y = 540, 960; sc.render.resolution_percentage = 100
    sc.render.image_settings.file_format = 'PNG'; sc.view_settings.view_transform = 'AgX'
    return sc
def mat(name, col, rough=0.5, metal=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal; return m
def emit(name, col, strength):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.remove(nt.nodes['Principled BSDF'])
    e = nt.nodes.new('ShaderNodeEmission'); e.inputs['Color'].default_value = (*col, 1); e.inputs['Strength'].default_value = strength
    nt.links.new(e.outputs[0], nt.nodes['Material Output'].inputs[0]); return m
def box(loc, size, m):
    bpy.ops.mesh.primitive_cube_add(location=loc); o = bpy.context.object; o.scale = (size[0] / 2, size[1] / 2, size[2] / 2); o.data.materials.append(m); return o
def txt(s, loc, size, m, rot=(0, 0, 0)):
    bpy.ops.object.text_add(location=loc, rotation=rot); o = bpy.context.object; o.data.body = s; o.data.size = size
    o.data.align_x = 'CENTER'; o.data.extrude = size * 0.02; o.data.materials.append(m); return o
def cam(loc, target, lens, dof=None):
    c = bpy.data.cameras.new('c'); c.lens = lens; o = bpy.data.objects.new('c', c); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.camera = o
    if dof: c.dof.use_dof = True; c.dof.focus_distance = (Vector(target) - Vector(loc)).length; c.dof.aperture_fstop = dof
    return o
def light(kind, loc, energy, col=(1, 1, 1), size=0.2, target=(0, 0, 0)):
    l = bpy.data.lights.new('l', kind); l.energy = energy; l.color = col
    if kind == 'AREA': l.size = size
    o = bpy.data.objects.new('l', l); bpy.context.scene.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
def world(top, bottom, strength=1.0):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; nt = w.node_tree
    tc = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Generated'], sep.inputs[0])
    cr = nt.nodes.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].position = 0.5; e[0].color = (*bottom, 1); e[1].position = 0.62; e[1].color = (*top, 1)
    nt.links.new(sep.outputs['Z'], cr.inputs['Fac']); bg = nt.nodes['Background']; nt.links.new(cr.outputs['Color'], bg.inputs['Color']); bg.inputs['Strength'].default_value = strength
def render(name): bpy.context.scene.render.filepath = os.path.join(OUT, name); bpy.ops.render.render(write_still=True)

# ------------------------------------------------------------------ 1. ruler macro
sc = reset(48); world((0.004, 0.006, 0.02), (0.002, 0.003, 0.01), 1.0)
table = mat('table', (0.004, 0.005, 0.01), 0.6); box((0.05, 0.0, -0.002), (0.6, 0.4, 0.004), table)
steel = mat('steel', (0.62, 0.64, 0.68), 0.28, 1.0); ink = mat('ink', (0.01, 0.01, 0.012), 0.6)
L = 6 * INCH; box((L / 2 - 0.006, 0.012, 0.0006), (L + 0.03, 0.03, 0.0012), steel)
for i in range(0, 16 * 6 + 1):
    x = i * INCH / 16; h = 0.012 if i % 16 == 0 else (0.008 if i % 8 == 0 else (0.0055 if i % 4 == 0 else (0.0042 if i % 2 == 0 else 0.0030)))
    box((x, 0.027 - h / 2, 0.00122), (0.00035 if i % 16 else 0.0005, h, 0.00004), ink)
for n in range(0, 7): txt(str(n), (n * INCH, 0.0095, 0.00122), 0.0065, ink)
light('AREA', (0.09, -0.02, 0.10), 1.6, (1.0, 0.92, 0.82), 0.25, (0.03, 0.01, 0))
light('AREA', (0.2, 0.3, 0.05), 0.8, (0.55, 0.7, 1.0), 0.3, (0.03, 0.01, 0))
cam((0.0127, -0.035, 0.105), (0.0127, 0.017, 0.0), 42, dof=5.6)
render('ruler.png')

import sys
if 'ruler' in sys.argv: raise SystemExit
# ------------------------------------------------------------------ 2. road at dusk with a mile marker
sc = reset(40); world((0.05, 0.07, 0.16), (0.55, 0.30, 0.18), 1.2)
ground = mat('ground', (0.03, 0.035, 0.03), 0.95); box((0, 600, -0.05), (3000, 3000, 0.1), ground)
asphalt = mat('asphalt', (0.035, 0.035, 0.04), 0.7); box((0, 600, 0.001), (7.4, 3000, 0.002), asphalt)
paint = mat('paint', (0.9, 0.75, 0.2), 0.5); white = mat('white', (0.85, 0.85, 0.85), 0.5)
for j in range(0, 400): box((0, 2 + j * 9, 0.003), (0.15, 3.0, 0.002), paint)
for s in (-3.5, 3.5): box((s, 600, 0.003), (0.12, 3000, 0.002), white)
green = mat('green', (0.0, 0.22, 0.08), 0.4); post = mat('post', (0.5, 0.5, 0.52), 0.4, 1.0); refl = emit('refl', (0.95, 0.95, 0.95), 1.2)
box((5.2, 14, 1.0), (0.08, 0.08, 2.0), post); box((5.2, 14, 2.35), (0.9, 0.06, 1.2), green)
txt('MILE', (5.2, 13.96, 2.55), 0.26, refl, (math.radians(90), 0, 0)); txt('1', (5.2, 13.96, 1.92), 0.5, refl, (math.radians(90), 0, 0))
for j in range(1, 60):   # distant poles for depth
    box((-5.4, j * 40, 0.6), (0.06, 0.06, 1.2), post)
light('SUN', (0, 0, 10), 1.2, (1.0, 0.6, 0.4), target=(0, 40, 0)).rotation_euler = (math.radians(84), 0, math.radians(180))
cam((1.2, -6, 1.6), (0.3, 60, 1.2), 26)
render('road.png')
print('ok')
