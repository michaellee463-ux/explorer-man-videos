"""Blender (Cycles CPU) hero stills for the planet swap Short, procedural materials, transparent background.
Illustrations: surface detail and colours are artistic; on-screen SIZES are set by the compositor from compute_output.txt.
Saturn: equatorial radius = 1, main rings to the A-ring outer edge 2.2695 radii (136,775 / 60,268 km), tilted about the horizontal axis only so the sprite's width = ring span."""
import bpy, math, os, sys
from mathutils import Vector
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'assets'); os.makedirs(OUT, exist_ok=True)
def reset(res=900, samples=40, scale=2.1):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = samples; sc.cycles.use_denoising = False
    sc.render.resolution_x = sc.render.resolution_y = res; sc.render.film_transparent = True
    sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'; sc.view_settings.view_transform = 'Standard'
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[1].default_value = 0.0
    c = bpy.data.cameras.new('c'); c.type = 'ORTHO'; c.ortho_scale = scale; co = bpy.data.objects.new('c', c); sc.collection.objects.link(co); sc.camera = co
    co.location = (0, -10, 0); co.rotation_euler = (math.radians(90), 0, 0); return sc
def N(nt, t): return nt.nodes.new(t)
def sphere(r=1.0):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=192, ring_count=96, radius=r); o = bpy.context.object
    for p in o.data.polygons: p.use_smooth = True
    return o
def light(direction=(0.45, 1, -0.3), energy=4.2):
    l = bpy.data.lights.new('s', 'SUN'); l.energy = energy; l.angle = math.radians(0.6)
    o = bpy.data.objects.new('s', l); bpy.context.scene.collection.objects.link(o)
    o.rotation_euler = Vector(direction).normalized().to_track_quat('-Z', 'Y').to_euler()
def render(name): bpy.context.scene.render.filepath = os.path.join(OUT, name); bpy.ops.render.render(write_still=True)
def ramp(nt, stops, src):
    cr = N(nt, 'ShaderNodeValToRGB'); e = cr.color_ramp.elements
    e[0].position, e[0].color = stops[0][0], (*stops[0][1], 1); e[1].position, e[1].color = stops[-1][0], (*stops[-1][1], 1)
    for p, c in stops[1:-1]: x = e.new(p); x.color = (*c, 1)
    nt.links.new(src, cr.inputs['Fac']); return cr
def mat(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; return m, nt, nt.nodes['Principled BSDF'], N(nt, 'ShaderNodeTexCoord')
def noise(nt, tc, scale, detail=8, rough=0.55):
    n = N(nt, 'ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = detail; n.inputs['Roughness'].default_value = rough
    nt.links.new(tc.outputs['Object'], n.inputs['Vector']); return n
def rocky(name, dark, light_, crater=9, bump=0.5):
    m, nt, b, tc = mat(name); no = noise(nt, tc, 3, 12)
    vo = N(nt, 'ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = crater; nt.links.new(tc.outputs['Object'], vo.inputs['Vector'])
    mx = N(nt, 'ShaderNodeMath'); mx.operation = 'MULTIPLY_ADD'; nt.links.new(vo.outputs['Distance'], mx.inputs[0]); mx.inputs[1].default_value = 0.35; nt.links.new(no.outputs['Fac'], mx.inputs[2])
    cr = ramp(nt, [(0.45, dark), (0.78, light_)], mx.outputs['Value']); nt.links.new(cr.outputs['Color'], b.inputs['Base Color'])
    bm = N(nt, 'ShaderNodeBump'); bm.inputs['Strength'].default_value = bump; nt.links.new(mx.outputs['Value'], bm.inputs['Height']); nt.links.new(bm.outputs['Normal'], b.inputs['Normal'])
    b.inputs['Roughness'].default_value = 0.95; return m
def banded(name, stops, scale=1.6, distort=2.5, nscale=3.0, ndetail=4, warp=0.08):
    m, nt, b, tc = mat(name); sep = N(nt, 'ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sep.inputs[0])
    no = noise(nt, tc, nscale, ndetail)
    ad = N(nt, 'ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; nt.links.new(no.outputs['Fac'], ad.inputs[0]); ad.inputs[1].default_value = warp; nt.links.new(sep.outputs['Z'], ad.inputs[2])
    mr = N(nt, 'ShaderNodeMapRange'); mr.inputs['From Min'].default_value = -1.1; mr.inputs['From Max'].default_value = 1.1; nt.links.new(ad.outputs[0], mr.inputs['Value'])
    wv = N(nt, 'ShaderNodeTexWave'); wv.wave_type = 'BANDS'; wv.bands_direction = 'Z'; wv.inputs['Scale'].default_value = scale; wv.inputs['Distortion'].default_value = distort
    wv.inputs['Detail'].default_value = 6; nt.links.new(tc.outputs['Object'], wv.inputs['Vector'])
    mm = N(nt, 'ShaderNodeMath'); mm.operation = 'MULTIPLY_ADD'; nt.links.new(wv.outputs['Fac'], mm.inputs[0]); mm.inputs[1].default_value = 0.35; nt.links.new(mr.outputs['Result'], mm.inputs[2])
    cr = ramp(nt, stops, mm.outputs[0]); nt.links.new(cr.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = 0.75
    return m, nt, b, tc, cr
def planet(name, m, res=900, oblate=1.0, tilt=0):
    s = sphere(); s.scale = (1, 1, oblate); s.data.materials.append(m); s.rotation_euler = (0, math.radians(tilt), 0); light(); render(name)
which = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else ['mercury', 'mars', 'venus', 'neptune', 'uranus', 'jupiter', 'saturn']
if 'mercury' in which: reset(700); planet('mercury.png', rocky('me', (0.20, 0.19, 0.18), (0.62, 0.58, 0.54), 11, 0.6), 700)
if 'mars' in which:
    reset(700); m, nt, b, tc = mat('ma'); no = noise(nt, tc, 2.2, 10)
    cr = ramp(nt, [(0.40, (0.28, 0.09, 0.04)), (0.52, (0.62, 0.25, 0.10)), (0.66, (0.80, 0.44, 0.22))], no.outputs['Fac'])
    sep = N(nt, 'ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sep.inputs[0]); ab = N(nt, 'ShaderNodeMath'); ab.operation = 'ABSOLUTE'; nt.links.new(sep.outputs['Z'], ab.inputs[0])
    pc = ramp(nt, [(0.90, (0, 0, 0)), (0.94, (1, 1, 1))], ab.outputs[0])
    mx = N(nt, 'ShaderNodeMix'); mx.data_type = 'RGBA'; nt.links.new(pc.outputs['Color'], mx.inputs['Factor']); nt.links.new(cr.outputs['Color'], mx.inputs[6]); mx.inputs[7].default_value = (0.95, 0.93, 0.9, 1)
    nt.links.new(mx.outputs[2], b.inputs['Base Color']); b.inputs['Roughness'].default_value = 0.95
    bm = N(nt, 'ShaderNodeBump'); bm.inputs['Strength'].default_value = 0.25; nt.links.new(no.outputs['Fac'], bm.inputs['Height']); nt.links.new(bm.outputs['Normal'], b.inputs['Normal'])
    planet('mars.png', m, 700, 1.0, 25)
if 'venus' in which:
    reset(800); m, nt, b, tc, cr = banded('ve', [(0.2, (0.78, 0.66, 0.45)), (0.55, (0.93, 0.85, 0.66)), (0.9, (0.98, 0.95, 0.85))], 0.9, 6, 2.5, 6, 0.25)
    planet('venus.png', m, 800)
if 'neptune' in which:
    reset(900); m, nt, b, tc, cr = banded('ne', [(0.2, (0.06, 0.16, 0.55)), (0.5, (0.16, 0.34, 0.85)), (0.8, (0.30, 0.50, 0.95))], 1.2, 3, 3, 4, 0.05)
    planet('neptune.png', m, 900, 0.983)
if 'uranus' in which:
    reset(900); m, nt, b, tc, cr = banded('ur', [(0.3, (0.50, 0.78, 0.82)), (0.7, (0.66, 0.88, 0.90))], 0.8, 1, 2, 2, 0.02)
    planet('uranus.png', m, 900, 0.977, 98)
if 'jupiter' in which:
    reset(1000); m, nt, b, tc, cr = banded('ju', [(0.05, (0.36, 0.24, 0.16)), (0.2, (0.78, 0.62, 0.45)), (0.33, (0.55, 0.36, 0.22)), (0.45, (0.92, 0.86, 0.74)), (0.55, (0.62, 0.42, 0.27)), (0.68, (0.95, 0.90, 0.80)), (0.8, (0.70, 0.52, 0.36)), (1.0, (0.42, 0.33, 0.27))], 3.0, 1.6, 6, 8, 0.03)
    # Great Red Spot: oval mask in object space (southern hemisphere)
    sep = N(nt, 'ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sep.inputs[0])
    def sq(src, c, k):
        s_ = N(nt, 'ShaderNodeMath'); s_.operation = 'SUBTRACT'; nt.links.new(src, s_.inputs[0]); s_.inputs[1].default_value = c
        m_ = N(nt, 'ShaderNodeMath'); m_.operation = 'MULTIPLY'; nt.links.new(s_.outputs[0], m_.inputs[0]); m_.inputs[1].default_value = k
        p_ = N(nt, 'ShaderNodeMath'); p_.operation = 'POWER'; nt.links.new(m_.outputs[0], p_.inputs[0]); p_.inputs[1].default_value = 2; return p_.outputs[0]
    a1 = N(nt, 'ShaderNodeMath'); nt.links.new(sq(sep.outputs['X'], 0.25, 6.0), a1.inputs[0]); nt.links.new(sq(sep.outputs['Z'], -0.36, 11.0), a1.inputs[1])
    a2 = N(nt, 'ShaderNodeMath'); nt.links.new(a1.outputs[0], a2.inputs[0]); nt.links.new(sq(sep.outputs['Y'], -0.9, 3.0), a2.inputs[1])
    spot = ramp(nt, [(0.6, (1, 1, 1)), (1.0, (0, 0, 0))], a2.outputs[0])
    mx = N(nt, 'ShaderNodeMix'); mx.data_type = 'RGBA'; nt.links.new(spot.outputs['Color'], mx.inputs['Factor']); nt.links.new(cr.outputs['Color'], mx.inputs[6]); mx.inputs[7].default_value = (0.72, 0.30, 0.16, 1)
    nt.links.new(mx.outputs[2], b.inputs['Base Color'])
    planet('jupiter.png', m, 1000, 0.935)
if 'saturn' in which:
    reset(1300, 40, 4.7); sa = sphere(); sa.scale = (1, 1, 0.902)
    m, nt, b, tc, cr = banded('sa', [(0.1, (0.62, 0.50, 0.32)), (0.4, (0.86, 0.76, 0.56)), (0.6, (0.74, 0.62, 0.42)), (0.9, (0.92, 0.84, 0.66))], 1.4, 2, 3, 4, 0.04)
    sa.data.materials.append(m)
    me = bpy.data.meshes.new('ring'); n = 256; vs = []; fs = []; R0, R1 = 1.239, 2.2695
    for i in range(n):
        a = 2 * math.pi * i / n; vs += [(R0 * math.cos(a), R0 * math.sin(a), 0), (R1 * math.cos(a), R1 * math.sin(a), 0)]
        j = (i + 1) % n; fs.append((2 * i, 2 * i + 1, 2 * j + 1, 2 * j))
    me.from_pydata(vs, [], fs); me.update(); r = bpy.data.objects.new('ring', me); bpy.context.scene.collection.objects.link(r)
    rm = bpy.data.materials.new('r'); rm.use_nodes = True; nt = rm.node_tree; b = nt.nodes['Principled BSDF']
    tc = N(nt, 'ShaderNodeTexCoord'); ln = N(nt, 'ShaderNodeVectorMath'); ln.operation = 'LENGTH'; nt.links.new(tc.outputs['Object'], ln.inputs[0])
    mr = N(nt, 'ShaderNodeMapRange'); mr.inputs['From Min'].default_value = 0; mr.inputs['From Max'].default_value = 2.5; nt.links.new(ln.outputs['Value'], mr.inputs['Value'])
    cr = ramp(nt, [(p / 2.5, c) for p, c in [(1.24, (0.25, 0.22, 0.18)), (1.52, (0.45, 0.40, 0.32)), (1.53, (0.90, 0.82, 0.66)), (1.95, (0.80, 0.72, 0.58)), (1.96, (0.03, 0.03, 0.03)), (2.02, (0.03, 0.03, 0.03)), (2.03, (0.70, 0.64, 0.52)), (2.27, (0.62, 0.56, 0.46))]], mr.outputs['Result'])
    sepc = N(nt, 'ShaderNodeSeparateColor'); nt.links.new(cr.outputs['Color'], sepc.inputs[0])
    am = N(nt, 'ShaderNodeMath'); am.operation = 'MULTIPLY'; nt.links.new(sepc.outputs[0], am.inputs[0]); am.inputs[1].default_value = 1.4
    nt.links.new(cr.outputs['Color'], b.inputs['Base Color']); nt.links.new(am.outputs[0], b.inputs['Alpha']); b.inputs['Roughness'].default_value = 0.9
    r.data.materials.append(rm)
    for o in (sa, r): o.rotation_euler = (math.radians(20), 0, 0)
    light((0.45, 1, -0.5)); render('saturn.png')
print('DONE')
