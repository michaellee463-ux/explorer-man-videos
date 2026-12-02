"""Blender (Cycles CPU) hero stills for the cut-the-universe long-form.
Each object is rendered with an orthographic camera so its true diameter spans exactly FILL of the image width.
Usage: blender -b --factory-startup -P assets_bpy.py -- <name>   (name in sun earth rbc virus proton)"""
import bpy, bmesh, math, os, sys, random
from mathutils import Vector
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'assets'); os.makedirs(OUT, exist_ok=True)
NAME = sys.argv[sys.argv.index('--') + 1]
RES = 1000; FILL = 0.8          # object diameter = 80% of image width
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 64; sc.cycles.use_denoising = False
sc.render.resolution_x = sc.render.resolution_y = RES; sc.render.film_transparent = True
sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'
sc.view_settings.view_transform = 'AgX' if 'AgX' in [i.identifier for i in sc.view_settings.bl_rna.properties['view_transform'].enum_items] else 'Filmic'
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (0.02, 0.025, 0.05, 1); w.node_tree.nodes['Background'].inputs[1].default_value = 0.25
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
cam.data.type = 'ORTHO'; cam.data.ortho_scale = 2.0 / FILL; cam.location = (0, -10, 0); cam.rotation_euler = (math.radians(90), 0, 0)
def N(nt, t): return nt.nodes.new(t)
def light(kind, loc, energy, size=1.0, color=(1, 1, 1)):
    l = bpy.data.objects.new(kind, bpy.data.lights.new(kind, kind)); sc.collection.objects.link(l)
    l.location = loc; l.data.energy = energy; l.data.color = color
    if kind == 'AREA': l.data.size = size
    l.rotation_euler = (Vector((0, 0, 0)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    return l
def sphere(r=1.0, seg=128):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=r); o = bpy.context.object
    for p in o.data.polygons: p.use_smooth = True
    return o
def mat(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; return m, m.node_tree, m.node_tree.nodes['Principled BSDF']

if NAME == 'sun':
    o = sphere(); m, nt, b = mat('sun'); nt.nodes.remove(b)
    em = N(nt, 'ShaderNodeEmission'); tc = N(nt, 'ShaderNodeTexCoord'); no = N(nt, 'ShaderNodeTexNoise')
    no.inputs['Scale'].default_value = 14; no.inputs['Detail'].default_value = 12; no.inputs['Roughness'].default_value = 0.7
    nt.links.new(tc.outputs['Object'], no.inputs['Vector'])
    cr = N(nt, 'ShaderNodeValToRGB'); e = cr.color_ramp.elements
    e[0].position = 0.38; e[0].color = (1.0, 0.18, 0.0, 1); e[1].position = 0.68; e[1].color = (1.0, 0.72, 0.2, 1)
    nt.links.new(no.outputs['Fac'], cr.inputs['Fac'])
    # limb darkening: facing ratio
    lw = N(nt, 'ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = 0.35
    mx = N(nt, 'ShaderNodeMix'); mx.data_type = 'RGBA'; nt.links.new(lw.outputs['Facing'], mx.inputs['Factor'])
    nt.links.new(cr.outputs['Color'], mx.inputs[6]); mx.inputs[7].default_value = (0.55, 0.08, 0.0, 1)
    nt.links.new(mx.outputs[2], em.inputs['Color']); em.inputs['Strength'].default_value = 1.6
    nt.links.new(em.outputs[0], nt.nodes['Material Output'].inputs['Surface']); o.data.materials.append(m)
elif NAME == 'earth':
    o = sphere(seg=256); o.rotation_euler = (math.radians(23), 0, math.radians(40))
    m, nt, b = mat('earth'); tc = N(nt, 'ShaderNodeTexCoord'); no = N(nt, 'ShaderNodeTexNoise')
    no.inputs['Scale'].default_value = 1.6; no.inputs['Detail'].default_value = 9; no.inputs['Roughness'].default_value = 0.62
    nt.links.new(tc.outputs['Object'], no.inputs['Vector'])
    cr = N(nt, 'ShaderNodeValToRGB'); e = cr.color_ramp.elements
    e[0].position = 0.50; e[0].color = (0.012, 0.05, 0.16, 1); e[1].position = 0.535; e[1].color = (0.10, 0.22, 0.07, 1)
    x = e.new(0.60); x.color = (0.30, 0.27, 0.13, 1); x = e.new(0.515); x.color = (0.03, 0.12, 0.28, 1)
    nt.links.new(no.outputs['Fac'], cr.inputs['Fac'])
    cn = N(nt, 'ShaderNodeTexNoise'); cn.inputs['Scale'].default_value = 4.5; cn.inputs['Detail'].default_value = 6; nt.links.new(tc.outputs['Object'], cn.inputs['Vector'])
    cc = N(nt, 'ShaderNodeValToRGB'); cc.color_ramp.elements[0].position = 0.55; cc.color_ramp.elements[0].color = (0, 0, 0, 1); cc.color_ramp.elements[1].position = 0.72; cc.color_ramp.elements[1].color = (1, 1, 1, 1)
    nt.links.new(cn.outputs['Fac'], cc.inputs['Fac'])
    mx = N(nt, 'ShaderNodeMix'); mx.data_type = 'RGBA'; nt.links.new(cc.outputs['Color'], mx.inputs['Factor'])
    nt.links.new(cr.outputs['Color'], mx.inputs[6]); mx.inputs[7].default_value = (0.9, 0.92, 0.95, 1)
    nt.links.new(mx.outputs[2], b.inputs['Base Color']); b.inputs['Roughness'].default_value = 0.55; o.data.materials.append(m)
    # thin atmosphere shell
    a = sphere(1.015); am, ant, ab = mat('atm'); ant.nodes.remove(ab)
    vs = N(ant, 'ShaderNodeVolumeScatter'); vs.inputs['Density'].default_value = 1.2; vs.inputs['Color'].default_value = (0.35, 0.6, 1.0, 1)
    ant.links.new(vs.outputs[0], ant.nodes['Material Output'].inputs['Volume']); a.data.materials.append(am)
    light('SUN', (-6, -5, 3), 4.5)
elif NAME == 'rbc':
    # biconcave disc (Evans & Fung shape), diameter 2 units, viewed at an angle
    bpy.ops.mesh.primitive_circle_add(vertices=128, radius=1.0, fill_type='NOTHING'); o = bpy.context.object
    bm = bmesh.new(); R = 1.0; rings = 48; segs = 128
    verts_top = []; verts_bot = []
    for i in range(rings + 1):
        r = R * i / rings; x = r / R
        h = 0.5 * math.sqrt(max(0.0, 1 - x * x)) * (0.0518 + 2.0026 * x * x - 4.491 * x ** 4) / 0.95 * 1.25
        rowt = []; rowb = []
        for j in range(segs):
            t = 2 * math.pi * j / segs
            rowt.append(bm.verts.new((r * math.cos(t), r * math.sin(t), max(h, 0.012))))
            rowb.append(bm.verts.new((r * math.cos(t), r * math.sin(t), -max(h, 0.012))))
        verts_top.append(rowt); verts_bot.append(rowb)
    for rows, flip in ((verts_top, False), (verts_bot, True)):
        for i in range(rings):
            for j in range(segs):
                q = [rows[i][j], rows[i][(j + 1) % segs], rows[i + 1][(j + 1) % segs], rows[i + 1][j]]
                try: bm.faces.new(q[::-1] if flip else q)
                except ValueError: pass
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    me = bpy.data.meshes.new('rbc'); bm.to_mesh(me); bm.free()
    bpy.data.objects.remove(o); o = bpy.data.objects.new('rbc', me); sc.collection.objects.link(o)
    for p in me.polygons: p.use_smooth = True
    o.rotation_euler = (math.radians(55), 0, math.radians(15))
    m, nt, b = mat('rbc'); b.inputs['Base Color'].default_value = (0.55, 0.02, 0.03, 1); b.inputs['Roughness'].default_value = 0.35
    b.inputs['Subsurface Weight'].default_value = 0.6; b.inputs['Subsurface Radius'].default_value = (0.6, 0.1, 0.1)
    o.data.materials.append(m)
    light('AREA', (-3, -4, 4), 900, 4); light('AREA', (4, -2, -2), 250, 4, (1, 0.8, 0.8))
elif NAME == 'virus':
    o = sphere(0.78); m, nt, b = mat('vir'); b.inputs['Base Color'].default_value = (0.55, 0.25, 0.7, 1); b.inputs['Roughness'].default_value = 0.5
    o.data.materials.append(m)
    sm, snt, sb = mat('spike'); sb.inputs['Base Color'].default_value = (1.0, 0.55, 0.15, 1); sb.inputs['Roughness'].default_value = 0.4
    rnd = random.Random(3); n = 260; ga = math.pi * (3 - math.sqrt(5))
    for i in range(n):
        y = 1 - 2 * (i + 0.5) / n; rr = math.sqrt(1 - y * y); th = ga * i
        d = Vector((rr * math.cos(th), y, rr * math.sin(th)))
        L = 0.2 + rnd.uniform(-0.015, 0.015)
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.018, depth=L, location=d * (0.78 + L / 2))
        c = bpy.context.object; c.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); c.data.materials.append(sm)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=10, ring_count=6, radius=0.045 if i % 7 else 0.06, location=d * (0.78 + L))
        h = bpy.context.object; h.data.materials.append(sm)
    light('AREA', (-3, -4, 4), 900, 4); light('AREA', (4, -3, -1), 300, 4, (0.7, 0.8, 1))
elif NAME == 'proton':
    # ILLUSTRATION: three quarks in a glowing gluon cloud (not a real picture; quarks have no measured size)
    cl = sphere(1.0); m, nt, b = mat('cloud'); nt.nodes.remove(b)
    vs = N(nt, 'ShaderNodeEmission'); vs.inputs['Color'].default_value = (1.0, 0.35, 0.08, 1)
    lw = N(nt, 'ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = 0.6
    tr = N(nt, 'ShaderNodeBsdfTransparent'); mix = N(nt, 'ShaderNodeMixShader')
    inv = N(nt, 'ShaderNodeMath'); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1.0
    nt.links.new(lw.outputs['Facing'], inv.inputs[1])
    pw = N(nt, 'ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 1.6; nt.links.new(inv.outputs[0], pw.inputs[0])
    sc_ = N(nt, 'ShaderNodeMath'); sc_.operation = 'MULTIPLY'; sc_.inputs[1].default_value = 0.35; nt.links.new(pw.outputs[0], sc_.inputs[0])
    nt.links.new(sc_.outputs[0], mix.inputs[0]); nt.links.new(tr.outputs[0], mix.inputs[1]); nt.links.new(vs.outputs[0], mix.inputs[2])
    vs.inputs['Strength'].default_value = 1.2
    nt.links.new(mix.outputs[0], nt.nodes['Material Output'].inputs['Surface']); cl.data.materials.append(m)
    for (x, z, col) in ((-0.32, -0.2, (1, 0.15, 0.15)), (0.33, -0.18, (0.15, 1, 0.3)), (0.0, 0.36, (0.2, 0.4, 1))):
        q = sphere(0.17, 48); q.location = (x, -0.2, z)
        qm, qnt, qb = mat('q'); qb.inputs['Base Color'].default_value = col + (1,); qb.inputs['Emission Color'].default_value = col + (1,)
        qb.inputs['Emission Strength'].default_value = 0.5; q.data.materials.append(qm)
    light('AREA', (-3, -4, 4), 400, 4)
if NAME == 'proton': sc.view_settings.view_transform = 'Standard'
if NAME in ('sun',):
    pass
sc.render.filepath = os.path.join(OUT, NAME + '.png'); bpy.ops.render.render(write_still=True)
print('WROTE', sc.render.filepath)
