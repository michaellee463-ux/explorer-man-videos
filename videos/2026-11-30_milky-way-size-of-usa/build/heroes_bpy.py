"""Blender (Cycles CPU) hero stills for the Milky Way = USA Short: red blood cell, flu virus, golf ball.
python3 heroes_bpy.py  -> assets/rbc.png, assets/virus.png, assets/golf.png (RGBA, 900x900, object centred)"""
import bpy, math, os, random
from mathutils import Vector
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'assets'); os.makedirs(OUT, exist_ok=True)

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 48; sc.cycles.use_denoising = True
    sc.render.resolution_x = sc.render.resolution_y = 900; sc.render.film_transparent = True
    sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'
    sc.view_settings.view_transform = 'Filmic' if 'Filmic' in [i.identifier for i in sc.view_settings.bl_rna.properties['view_transform'].enum_items] else 'AgX'
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (0.02, 0.025, 0.05, 1); w.node_tree.nodes['Background'].inputs[1].default_value = 0.6
    return sc

def cam(sc, loc, look=(0, 0, 0), ortho=None):
    c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); sc.collection.objects.link(o); sc.camera = o
    o.location = loc; d = Vector(look) - Vector(loc); o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    if ortho: c.type = 'ORTHO'; c.ortho_scale = ortho

def light(sc, kind, loc, energy, size=1.0, col=(1, 1, 1)):
    l = bpy.data.lights.new('l', kind); l.energy = energy; l.color = col
    if kind == 'AREA': l.size = size
    o = bpy.data.objects.new('l', l); sc.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector((0, 0, 0)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()

def mat(name, col, rough=0.4, sss=0.0, coat=0.0, emit=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough
    if sss: b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (1.0, 0.25, 0.15)
    if coat: b.inputs['Coat Weight'].default_value = coat
    if emit: b.inputs['Emission Color'].default_value = (*emit[0], 1); b.inputs['Emission Strength'].default_value = emit[1]
    return m

def shade_smooth(o):
    for p in o.data.polygons: p.use_smooth = True

def rbc():
    sc = reset()
    bpy.ops.mesh.primitive_uv_sphere_add(segments=160, ring_count=80, radius=1.0); o = bpy.context.object
    for v in o.data.vertices:   # biconcave disc (Evans-Fung shape), diameter 2, max thickness ~0.37
        x, y, z = v.co; r2 = min(1.0, x * x + y * y)
        h = 0.5 * math.sqrt(max(0.0, 1 - r2)) * (0.207 + 2.003 * r2 - 1.123 * r2 * r2)
        v.co.z = math.copysign(h, z) if abs(z) > 1e-6 else 0.0
    shade_smooth(o); o.data.materials.append(mat('rbc', (0.62, 0.03, 0.04), 0.35, sss=0.35, coat=0.3))
    o.rotation_euler = (math.radians(-55), 0, 0)
    cam(sc, (0, -6.2, 0.0), ortho=2.35)
    light(sc, 'AREA', (-3, -4, 4), 900, 3); light(sc, 'AREA', (4, -2, -1), 250, 2, (1.0, 0.8, 0.8)); light(sc, 'AREA', (0, 4, 2), 400, 3)
    sc.render.filepath = os.path.join(OUT, 'rbc.png'); bpy.ops.render.render(write_still=True)

def virus():
    sc = reset(); random.seed(4)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5, radius=0.80); core = bpy.context.object
    m_env = mat('env', (0.55, 0.42, 0.75), 0.55, sss=0.2); core.data.materials.append(m_env); shade_smooth(core)
    m_ha = mat('ha', (0.95, 0.62, 0.25), 0.45); m_na = mat('na', (0.30, 0.85, 0.80), 0.45)
    n = 340; ga = math.pi * (3 - math.sqrt(5))
    for i in range(n):  # spikes: haemagglutinin (rods) and neuraminidase (mushroom heads), ~10:1 like real flu
        y = 1 - 2 * (i + 0.5) / n; r = math.sqrt(1 - y * y); th = ga * i
        d = Vector((math.cos(th) * r, y, math.sin(th) * r)); L = 0.17 + random.uniform(-0.01, 0.01)
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.022, depth=L, location=d * (0.80 + L / 2))
        s = bpy.context.object; s.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
        isna = (i % 9 == 0); s.data.materials.append(m_na if isna else m_ha)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=0.05 if isna else 0.036, location=d * (0.80 + L))
        h = bpy.context.object; h.data.materials.append(m_na if isna else m_ha); shade_smooth(h)
    cam(sc, (0, -6, 0.6), ortho=2.4)
    light(sc, 'AREA', (-3, -4, 4), 1000, 3); light(sc, 'AREA', (4, 0, -2), 300, 2, (0.7, 0.9, 1.0)); light(sc, 'AREA', (0, 4, 3), 500, 3)
    sc.render.filepath = os.path.join(OUT, 'virus.png'); bpy.ops.render.render(write_still=True)

def golf():
    sc = reset()
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=7, radius=1.0); o = bpy.context.object; shade_smooth(o)
    m = mat('golf', (0.93, 0.93, 0.91), 0.28, coat=0.6); nt = m.node_tree; b = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord'); vor = nt.nodes.new('ShaderNodeTexVoronoi')
    vor.feature = 'F1'; vor.inputs['Scale'].default_value = 15.0; vor.inputs['Randomness'].default_value = 0.35
    nt.links.new(tc.outputs['Object'], vor.inputs['Vector'])
    ramp = nt.nodes.new('ShaderNodeMapRange'); ramp.inputs['From Min'].default_value = 0.0; ramp.inputs['From Max'].default_value = 0.42; ramp.clamp = True
    nt.links.new(vor.outputs['Distance'], ramp.inputs['Value'])
    bump = nt.nodes.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = 0.6; bump.inputs['Distance'].default_value = 0.03
    nt.links.new(ramp.outputs['Result'], bump.inputs['Height']); nt.links.new(bump.outputs['Normal'], b.inputs['Normal'])
    o.data.materials.append(m)
    cam(sc, (0, -6, 1.0), ortho=2.3)
    light(sc, 'AREA', (-3, -4, 4), 900, 3); light(sc, 'AREA', (4, -1, 0), 200, 2, (0.9, 0.95, 1.0)); light(sc, 'AREA', (1, 4, 3), 500, 3)
    sc.render.filepath = os.path.join(OUT, 'golf.png'); bpy.ops.render.render(write_still=True)

if __name__ == '__main__':
    import sys
    for f in (sys.argv[1:] or ['rbc', 'virus', 'golf']): globals()[f](); print('done', f, flush=True)
