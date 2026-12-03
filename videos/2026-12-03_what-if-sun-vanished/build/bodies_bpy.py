"""Blender (Cycles CPU) hero stills, procedural materials, transparent background:
sun.png (emissive photosphere with granulation + limb darkening), earth_day.png (lit from the left),
earth_night.png (same globe, Sun gone: faint starlight only + city lights), moon_day/moon_night.png, saturn.png (with rings, lit).
Illustrations: body SIZES in the video are set by the compositor, not here."""
import bpy, math, os, sys
from mathutils import Vector
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'assets'); os.makedirs(OUT, exist_ok=True)

def reset(res=900, samples=48):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = samples; sc.cycles.use_denoising = False
    sc.render.resolution_x = sc.render.resolution_y = res; sc.render.film_transparent = True
    sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'
    sc.view_settings.view_transform = 'Standard'
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[1].default_value = 0.0
    c = bpy.data.cameras.new('c'); c.type = 'ORTHO'; c.ortho_scale = 2.3; co = bpy.data.objects.new('c', c); sc.collection.objects.link(co); sc.camera = co
    co.location = (0, -10, 0); co.rotation_euler = (math.radians(90), 0, 0)
    return sc

def N(nt, t): return nt.nodes.new(t)
def sphere(r=1.0):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=192, ring_count=96, radius=r); o = bpy.context.object
    for p in o.data.polygons: p.use_smooth = True
    return o
def sun_light(direction, energy=4.0, col=(1, 0.97, 0.92)):
    l = bpy.data.lights.new('s', 'SUN'); l.energy = energy; l.color = col; l.angle = math.radians(0.6)
    o = bpy.data.objects.new('s', l); bpy.context.scene.collection.objects.link(o)
    o.rotation_euler = Vector(direction).normalized().to_track_quat('-Z', 'Y').to_euler(); return o
def render(name):
    bpy.context.scene.render.filepath = os.path.join(OUT, name); bpy.ops.render.render(write_still=True)

def ramp(nt, stops, src):
    cr = N(nt, 'ShaderNodeValToRGB'); e = cr.color_ramp.elements
    e[0].position, e[0].color = stops[0][0], (*stops[0][1], 1); e[1].position, e[1].color = stops[-1][0], (*stops[-1][1], 1)
    for p, c in stops[1:-1]: x = e.new(p); x.color = (*c, 1)
    nt.links.new(src, cr.inputs['Fac']); return cr

which = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else ['sun', 'earth', 'moon', 'saturn']

# ---------------- SUN
if 'sun' in which:
    reset(1000, 24); s = sphere(); m = bpy.data.materials.new('sun'); m.use_nodes = True; nt = m.node_tree
    nt.nodes.remove(nt.nodes['Principled BSDF']); em = N(nt, 'ShaderNodeEmission'); nt.links.new(em.outputs[0], nt.nodes['Material Output'].inputs[0])
    tc = N(nt, 'ShaderNodeTexCoord'); vo = N(nt, 'ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 60; nt.links.new(tc.outputs['Object'], vo.inputs['Vector'])
    no = N(nt, 'ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 5; no.inputs['Detail'].default_value = 8; nt.links.new(tc.outputs['Object'], no.inputs['Vector'])
    mx = N(nt, 'ShaderNodeMath'); mx.operation = 'MULTIPLY_ADD'; nt.links.new(vo.outputs['Distance'], mx.inputs[0]); mx.inputs[1].default_value = 0.6; nt.links.new(no.outputs['Fac'], mx.inputs[2])
    cr = ramp(nt, [(0.35, (1.0, 0.42, 0.05)), (0.65, (1.0, 0.78, 0.35)), (1.0, (1.0, 0.95, 0.75))], mx.outputs['Value'])
    # limb darkening: facing ratio
    lw = N(nt, 'ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = 0.5
    inv = N(nt, 'ShaderNodeMath'); inv.operation = 'POWER'; nt.links.new(lw.outputs['Facing'], inv.inputs[0]); inv.inputs[1].default_value = 1.0
    one = N(nt, 'ShaderNodeMath'); one.operation = 'SUBTRACT'; one.inputs[0].default_value = 1.0; nt.links.new(inv.outputs[0], one.inputs[1])
    st = N(nt, 'ShaderNodeMath'); st.operation = 'MULTIPLY'; nt.links.new(one.outputs[0], st.inputs[0]); st.inputs[1].default_value = 1.25
    mix = N(nt, 'ShaderNodeMix'); mix.data_type = 'RGBA'; nt.links.new(one.outputs[0], mix.inputs['Factor']); mix.inputs[6].default_value = (0.75, 0.18, 0.01, 1); nt.links.new(cr.outputs['Color'], mix.inputs[7])
    nt.links.new(mix.outputs[2], em.inputs['Color']); nt.links.new(st.outputs[0], em.inputs['Strength'])
    s.data.materials.append(m); render('sun.png')

# ---------------- EARTH (day and night)
def earth_material(night=False):
    m = bpy.data.materials.new('e'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    tc = N(nt, 'ShaderNodeTexCoord'); no = N(nt, 'ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 1.5; no.inputs['Detail'].default_value = 10; no.inputs['Roughness'].default_value = 0.6
    nt.links.new(tc.outputs['Object'], no.inputs['Vector'])
    land = ramp(nt, [(0.49, (0.010, 0.045, 0.16)), (0.515, (0.03, 0.10, 0.26)), (0.53, (0.09, 0.20, 0.06)), (0.60, (0.30, 0.26, 0.12)), (0.68, (0.55, 0.50, 0.40))], no.outputs['Fac'])
    # polar caps
    sep = N(nt, 'ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sep.inputs[0])
    ab = N(nt, 'ShaderNodeMath'); ab.operation = 'ABSOLUTE'; nt.links.new(sep.outputs['Z'], ab.inputs[0])
    pc = ramp(nt, [(0.86, (0, 0, 0)), (0.92, (1, 1, 1))], ab.outputs[0])
    m1 = N(nt, 'ShaderNodeMix'); m1.data_type = 'RGBA'; nt.links.new(pc.outputs['Color'], m1.inputs['Factor']); nt.links.new(land.outputs['Color'], m1.inputs[6]); m1.inputs[7].default_value = (0.92, 0.95, 1, 1)
    cn = N(nt, 'ShaderNodeTexNoise'); cn.inputs['Scale'].default_value = 4.2; cn.inputs['Detail'].default_value = 7; nt.links.new(tc.outputs['Object'], cn.inputs['Vector'])
    cc = ramp(nt, [(0.55, (0, 0, 0)), (0.72, (1, 1, 1))], cn.outputs['Fac'])
    m2 = N(nt, 'ShaderNodeMix'); m2.data_type = 'RGBA'; nt.links.new(cc.outputs['Color'], m2.inputs['Factor']); nt.links.new(m1.outputs[2], m2.inputs[6]); m2.inputs[7].default_value = (0.95, 0.96, 0.98, 1)
    nt.links.new(m2.outputs[2], b.inputs['Base Color']); b.inputs['Roughness'].default_value = 0.6
    if night:  # city lights on land only (land mask from the same noise), faint
        lm = ramp(nt, [(0.53, (0, 0, 0)), (0.56, (1, 1, 1))], no.outputs['Fac'])
        cl = N(nt, 'ShaderNodeTexNoise'); cl.inputs['Scale'].default_value = 60; cl.inputs['Detail'].default_value = 2; nt.links.new(tc.outputs['Object'], cl.inputs['Vector'])
        cm = ramp(nt, [(0.62, (0, 0, 0)), (0.70, (1.0, 0.72, 0.35))], cl.outputs['Fac'])
        mm = N(nt, 'ShaderNodeMix'); mm.data_type = 'RGBA'; mm.blend_type = 'MULTIPLY'; mm.inputs['Factor'].default_value = 1; nt.links.new(lm.outputs['Color'], mm.inputs[6]); nt.links.new(cm.outputs['Color'], mm.inputs[7])
        nt.links.new(mm.outputs[2], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 1.2
    return m

if 'earth' in which:
    for night in (False, True):
        reset(900, 96); e = sphere(); e.data.materials.append(earth_material(night)); e.rotation_euler = (math.radians(23), 0, math.radians(30))
        # thin atmosphere shell
        a = sphere(1.025); am = bpy.data.materials.new('a'); am.use_nodes = True; nt = am.node_tree; nt.nodes.remove(nt.nodes['Principled BSDF'])
        vol = N(nt, 'ShaderNodeVolumeScatter'); vol.inputs['Color'].default_value = (0.35, 0.6, 1.0, 1); vol.inputs['Density'].default_value = 1.6
        nt.links.new(vol.outputs[0], nt.nodes['Material Output'].inputs['Volume']); a.data.materials.append(am)
        if night: sun_light((1, 0.4, -0.2), 0.12, (0.55, 0.68, 1.0))   # faint starlight only
        else: sun_light((1, 0.6, -0.1), 4.5)                            # lit from the upper left (Sun to the left)
        render('earth_night.png' if night else 'earth_day.png')

if 'moon' in which:
    for night in (False, True):
        reset(600, 64); mo = sphere(); m = bpy.data.materials.new('m'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
        tc = N(nt, 'ShaderNodeTexCoord'); no = N(nt, 'ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 3; no.inputs['Detail'].default_value = 12; nt.links.new(tc.outputs['Object'], no.inputs['Vector'])
        vo = N(nt, 'ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 9; nt.links.new(tc.outputs['Object'], vo.inputs['Vector'])
        mx = N(nt, 'ShaderNodeMath'); mx.operation = 'MULTIPLY_ADD'; nt.links.new(vo.outputs['Distance'], mx.inputs[0]); mx.inputs[1].default_value = 0.35; nt.links.new(no.outputs['Fac'], mx.inputs[2])
        cr = ramp(nt, [(0.45, (0.18, 0.18, 0.19)), (0.75, (0.62, 0.61, 0.6))], mx.outputs['Value']); nt.links.new(cr.outputs['Color'], b.inputs['Base Color'])
        bm = N(nt, 'ShaderNodeBump'); bm.inputs['Strength'].default_value = 0.4; nt.links.new(mx.outputs['Value'], bm.inputs['Height']); nt.links.new(bm.outputs['Normal'], b.inputs['Normal'])
        b.inputs['Roughness'].default_value = 0.95; mo.data.materials.append(m)
        sun_light((1, 0.6, -0.1), 0.03 if night else 4.0, (0.6, 0.7, 1.0) if night else (1, 0.97, 0.92))
        render('moon_night.png' if night else 'moon_day.png')

if 'saturn' in which:
    reset(1400, 96); bpy.context.scene.camera.data.ortho_scale = 5.0
    sa = sphere(); sa.scale = (1, 1, 0.902)  # oblate
    m = bpy.data.materials.new('s'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    tc = N(nt, 'ShaderNodeTexCoord'); sep = N(nt, 'ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sep.inputs[0])
    no = N(nt, 'ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 3; no.inputs['Detail'].default_value = 4; nt.links.new(tc.outputs['Object'], no.inputs['Vector'])
    ad = N(nt, 'ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; nt.links.new(no.outputs['Fac'], ad.inputs[0]); ad.inputs[1].default_value = 0.06; nt.links.new(sep.outputs['Z'], ad.inputs[2])
    wv = N(nt, 'ShaderNodeTexWave'); wv.wave_type = 'BANDS'; wv.bands_direction = 'Z'; wv.inputs['Scale'].default_value = 1.4; wv.inputs['Distortion'].default_value = 2; nt.links.new(tc.outputs['Object'], wv.inputs['Vector'])
    cr = ramp(nt, [(0.0, (0.62, 0.50, 0.32)), (0.35, (0.86, 0.76, 0.56)), (0.6, (0.74, 0.62, 0.42)), (1.0, (0.92, 0.84, 0.66))], wv.outputs['Fac'])
    nt.links.new(cr.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = 0.7; sa.data.materials.append(m)
    # rings: annulus 1.24–2.27 Saturn radii (D ring inner edge .. A ring outer edge ≈ 1.11–2.27; main rings C..A ≈ 1.24–2.27)
    me = bpy.data.meshes.new('ring'); n = 256; vs = []; fs = []
    for i in range(n):
        a = 2 * math.pi * i / n; vs += [(1.24 * math.cos(a), 1.24 * math.sin(a), 0), (2.27 * math.cos(a), 2.27 * math.sin(a), 0)]
        j = (i + 1) % n; fs.append((2 * i, 2 * i + 1, 2 * j + 1, 2 * j))
    me.from_pydata(vs, [], fs); me.update(); r = bpy.data.objects.new('ring', me); bpy.context.scene.collection.objects.link(r)
    rm = bpy.data.materials.new('r'); rm.use_nodes = True; nt = rm.node_tree; b = nt.nodes['Principled BSDF']
    tc = N(nt, 'ShaderNodeTexCoord'); ln = N(nt, 'ShaderNodeVectorMath'); ln.operation = 'LENGTH'; nt.links.new(tc.outputs['Object'], ln.inputs[0])
    cr = ramp(nt, [(p / 2.5, c) for p, c in [(1.24, (0.25, 0.22, 0.18)), (1.52, (0.45, 0.40, 0.32)), (1.53, (0.90, 0.82, 0.66)), (1.95, (0.80, 0.72, 0.58)), (1.96, (0.03, 0.03, 0.03)), (2.02, (0.03, 0.03, 0.03)), (2.03, (0.70, 0.64, 0.52)), (2.27, (0.62, 0.56, 0.46))]], ln.outputs['Value'])
    # map 1.24..2.27 -> ramp positions: use Map Range so ramp positions are absolute radii/2.5
    mr = N(nt, 'ShaderNodeMapRange'); mr.inputs['From Min'].default_value = 0; mr.inputs['From Max'].default_value = 2.5; nt.links.new(ln.outputs['Value'], mr.inputs['Value'])
    nt.links.new(mr.outputs['Result'], cr.inputs['Fac'])
    al = N(nt, 'ShaderNodeMapRange'); al.inputs['From Min'].default_value = 0.0; al.inputs['From Max'].default_value = 1.0; nt.links.new(cr.outputs['Alpha'], al.inputs['Value'])
    sepc = N(nt, 'ShaderNodeSeparateColor'); nt.links.new(cr.outputs['Color'], sepc.inputs[0])
    am = N(nt, 'ShaderNodeMath'); am.operation = 'MULTIPLY'; nt.links.new(sepc.outputs[0], am.inputs[0]); am.inputs[1].default_value = 1.3
    nt.links.new(cr.outputs['Color'], b.inputs['Base Color']); nt.links.new(am.outputs[0], b.inputs['Alpha']); b.inputs['Roughness'].default_value = 0.9
    rm.blend_method = 'BLEND' if hasattr(rm, 'blend_method') else None
    r.data.materials.append(rm)
    for o in (sa, r): o.rotation_euler = (math.radians(24), math.radians(-12), 0)
    sun_light((1, 0.75, -0.3), 4.5)
    render('saturn.png')
print('DONE')
