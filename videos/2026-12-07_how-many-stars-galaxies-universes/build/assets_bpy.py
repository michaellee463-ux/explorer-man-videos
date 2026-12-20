"""Blender (bpy 5.3, Cycles CPU, headless) renders for the Dec 7, 2026 Short. Everything here is an ILLUSTRATION.
Usage: python3 assets_bpy.py <what>   with <what> in: sprites | hero | dive | web | multiverse | timing
Raw scene-linear renders go to /tmp/em_work/raw (not committed); developed images go to build/assets (committed)."""
import bpy, sys, os, json, math, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bl_common as B, galaxy_gen as G, develop as D
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
RAW = '/tmp/em_work/raw'; SEQ = '/tmp/em_work/seq'; OUT = os.path.join(HERE, 'assets')
for d in (RAW, SEQ, OUT): os.makedirs(d, exist_ok=True)
what = sys.argv[1] if len(sys.argv) > 1 else 'timing'

SUN_R, SUN_TH = 0.50, math.radians(-68)                 # Sun marker: about halfway out (Sky at Night; NASA Orion Spur)
SUN = Vector((SUN_R * math.cos(SUN_TH), SUN_R * math.sin(SUN_TH), 0.0))
MW = dict(n_disk=820_000, n_bulge=200_000, hii=3800, arm_width=0.10, arm_frac=0.64, seed=1)

def milky_way(scale=1.0, n_scale=1.0, strength=0.5, near_cam=None, ang=0.0021):
    kw = dict(MW); kw['n_disk'] = int(kw['n_disk'] * n_scale); kw['n_bulge'] = int(kw['n_bulge'] * n_scale); kw['hii'] = int(kw['hii'] * n_scale)
    pos, col, rad, dpos, drad = G.spiral(**kw)
    if near_cam is not None:      # keep stars point-like when the camera ends up among them: cap each star's angular size as seen from there
        dist = np.linalg.norm(pos - np.array(near_cam, np.float32), axis=1); rad = np.minimum(rad, ang * dist).astype(np.float32)
        dd = np.linalg.norm(dpos - np.array(near_cam, np.float32), axis=1); keep = dd > 0.10; dpos, drad = dpos[keep], np.minimum(drad[keep], 0.014 * dd[keep]).astype(np.float32)
    B.points_object('stars', pos, rad * scale, B.additive_material(strength=strength / n_scale), col)
    B.points_object('dust', dpos + np.array([0, 0, 0.004], np.float32), drad * 1.2, B.absorb_material())

def proj(sc, cam, v):
    c = world_to_camera_view(sc, cam, Vector(v)); return [c.x * sc.render.resolution_x, (1 - c.y) * sc.render.resolution_y]

if what == 'timing':
    sc = B.reset(720, 1280, samples=20); milky_way(n_scale=0.6)
    cam = B.camera((SUN.x * 1.02, SUN.y * 1.02, 0.02), look=(0, 0, 0.0), lens=18, up='Z'); cam.data.clip_start = 0.02
    t = time.time(); a = B.render_np(RAW + '/timing'); print('edge-on 720x1280 20spp', time.time() - t, a[..., :3].max())
    D.to_img(D.tonemap(a, exposure=0.5)).save('/tmp/em_work/timing.png')

if what == 'sprites':
    specs = [  # name, generator kwargs, tilt (deg from face-on), spin (deg)
        ('s0', dict(n_disk=160_000, n_bulge=40_000, hii=900, arms=4, seed=11), 0, 0),
        ('s1', dict(n_disk=160_000, n_bulge=40_000, hii=900, arms=4, seed=11), 55, 30),
        ('s2', dict(n_disk=150_000, n_bulge=30_000, hii=1200, arms=2, major=(0, 1), pitch_deg=20, arm_width=0.13, seed=12), 25, 80),
        ('s3', dict(n_disk=150_000, n_bulge=30_000, hii=1200, arms=2, major=(0, 1), pitch_deg=20, arm_width=0.13, seed=12), 68, 200),
        ('s4', dict(n_disk=150_000, n_bulge=60_000, hii=700, arms=2, major=(0, 1), pitch_deg=11, bar_len=0.32, arm_width=0.09, seed=13), 35, 140),
        ('s5', dict(n_disk=170_000, n_bulge=25_000, hii=1500, arms=6, major=(0, 3), pitch_deg=24, arm_width=0.2, arm_frac=0.5, seed=14), 45, 10),
        ('s6', dict(n_disk=150_000, n_bulge=45_000, hii=500, arms=4, seed=15), 86, 60),
        ('s7', dict(n_disk=150_000, n_bulge=70_000, hii=300, arms=3, major=(0,), pitch_deg=16, seed=16), 78, 250),
    ]
    meta = {}
    for name, kw, tilt, spin in specs:
        sc = B.reset(360, 360, samples=40, transparent=False)
        pos, col, rad, dpos, drad = G.spiral(**kw)
        B.points_object('stars', pos, rad * 2.2, B.additive_material(strength=0.42), col)
        B.points_object('dust', dpos + np.array([0, 0, 0.004], np.float32), drad * 1.5, B.absorb_material())
        ti, sp = math.radians(tilt), math.radians(spin)
        B.camera((10 * math.sin(ti) * math.cos(sp), 10 * math.sin(ti) * math.sin(sp), 10 * math.cos(ti)), ortho=2.5, up='Z' if tilt > 5 else 'Y')
        a = B.render_np(f'{RAW}/{name}'); meta[name] = dict(tilt=tilt)
    for name, fn, kw in [('e0', G.elliptical, dict(q=0.95, seed=21)), ('e1', G.elliptical, dict(q=0.6, a=0.42, seed=22)),
                         ('i0', G.irregular, dict(seed=31)), ('i1', G.irregular, dict(seed=32))]:
        sc = B.reset(360, 360, samples=40)
        pos, col, rad = fn(**kw); B.points_object('stars', pos, rad * 2.2, B.additive_material(strength=0.5), col)
        B.camera((0, 0, 10), ortho=2.5 if name[0] == 'e' else 2.0); B.render_np(f'{RAW}/{name}'); meta[name] = dict(tilt=0)
    json.dump(meta, open(OUT + '/sprites.json', 'w'))

if what == 'hero':
    W, H = 1440, 1800
    sc = B.reset(W, H, samples=56); milky_way()
    inc = math.radians(57); dist = 4.3
    cam = B.camera((0, -dist * math.sin(inc), dist * math.cos(inc)), look=(0, 0.02, 0), lens=50, up='Z')
    bpy.context.view_layer.update()
    a = B.render_np(RAW + '/mw_hero')
    info = dict(size=[W, H], sun=proj(sc, cam, SUN), centre=proj(sc, cam, (0, 0, 0)),
                rim=[proj(sc, cam, (math.cos(t), math.sin(t), 0)) for t in np.linspace(0, 2 * math.pi, 73)],
                half=[proj(sc, cam, (0.5 * math.cos(t), 0.5 * math.sin(t), 0)) for t in np.linspace(0, 2 * math.pi, 73)])
    json.dump(info, open(OUT + '/mw_hero.json', 'w'))
    D.to_img(D.tonemap(a, exposure=0.62, bloom=((2, 0.5), (9, 0.35), (36, 0.28)))).save(OUT + '/mw_hero.jpg', quality=93)
    # face-on map (for the Gaia beat)
    sc = B.reset(1500, 1500, samples=48); milky_way(); cam = B.camera((0, 0, 10), ortho=2.3)
    bpy.context.view_layer.update(); a = B.render_np(RAW + '/mw_face')
    json.dump(dict(size=[1500, 1500], sun=proj(sc, cam, SUN), centre=proj(sc, cam, (0, 0, 0)), px_per_unit=1500 / 2.3), open(OUT + '/mw_face.json', 'w'))
    D.to_img(D.tonemap(a, exposure=0.62, bloom=((2, 0.5), (9, 0.35), (36, 0.28)))).save(OUT + '/mw_face.jpg', quality=93)

if what == 'dive':
    NF = int(sys.argv[2]) if len(sys.argv) > 2 else 72
    W, H = 720, 1280
    inc = math.radians(57); dist = 4.3
    p0 = Vector((0, -dist * math.sin(inc), dist * math.cos(inc))); p1 = Vector((SUN.x * 1.04, SUN.y * 1.04, 0.022))
    sc = B.reset(W, H, samples=24); sc.render.use_persistent_data = True; milky_way(n_scale=0.7, near_cam=tuple(p1))
    ONLY = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
    cam = B.camera(p0, look=(0, 0.02, 0), lens=50, up='Z'); cam.data.clip_start = 0.02
    def ease(x): return x * x * (3 - 2 * x)
    for f in range(NF):
        if ONLY and f not in ONLY: continue
        u = f / (NF - 1); e = ease(u)
        # fall along a curve: stay high at first, then swoop down into the disk
        p = p0.lerp(p1, e); p.z = p0.z * (1 - e) ** 1.6 + p1.z
        look = Vector((0, 0.02, 0)).lerp(Vector((0, 0, 0.012)), e)
        cam.location = p; cam.rotation_euler = (look - p).to_track_quat('-Z', 'Y').to_euler(); cam.data.lens = 50 + (17 - 50) * e
        a = B.render_np(f'{RAW}/dive')
        D.to_img(D.tonemap(a, exposure=0.62 - 0.2 * e, bloom=((2, 0.5), (7, 0.35), (26, 0.28)))).save(f'{SEQ}/dive_{f:03d}.jpg', quality=92)
        print('dive frame', f, flush=True)

if what == 'web':
    sc = B.reset(1200, 1200, samples=40)
    pos, col, rad = G.cosmic_web(); B.points_object('web', pos, rad, B.additive_material(strength=0.9), col)
    B.camera((0, -10, 0), ortho=2.25, up='Z'); a = B.render_np(RAW + '/web')
    D.to_img(D.tonemap(a, exposure=0.9, bloom=((2, 0.5), (8, 0.35), (30, 0.3)))).save(OUT + '/web.jpg', quality=93)

if what == 'multiverse':
    W, H = (432, 768) if (len(sys.argv) > 3 and sys.argv[3] == 'test') else (1296, 2304)
    sc = B.reset(W, H, samples=int(sys.argv[2]) if len(sys.argv) > 2 else 72, bounces=10)
    sc.cycles.transmission_bounces = 10; sc.cycles.glossy_bounces = 6; sc.cycles.diffuse_bounces = 1
    try:
        sc.cycles.use_denoising = True; sc.cycles.denoiser = 'OPENIMAGEDENOISE'
    except Exception as e: print('no denoiser', e)
    # world: deep-space gradient with soft coloured clouds so the bubbles have something to reflect
    nt = sc.world.node_tree; bg = nt.nodes['Background']; bg.inputs['Strength'].default_value = 1.0
    tc = nt.nodes.new('ShaderNodeTexCoord'); nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.4; nz.inputs['Detail'].default_value = 6
    cr = nt.nodes.new('ShaderNodeValToRGB'); el = cr.color_ramp.elements
    el[0].position = 0.30; el[0].color = (0.0, 0.0, 0.002, 1); el[1].position = 0.80; el[1].color = (0.030, 0.008, 0.07, 1)
    e3 = el.new(0.58); e3.color = (0.003, 0.009, 0.028, 1)
    nt.links.new(tc.outputs['Generated'], nz.inputs['Vector']); nt.links.new(nz.outputs['Fac'], cr.inputs['Fac']); nt.links.new(cr.outputs['Color'], bg.inputs['Color'])
    g = np.random.default_rng(5)
    def bubble_mat(tint, i):
        m = bpy.data.materials.new(f'bub{i}'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
        b.inputs['Base Color'].default_value = tuple(tint) + (1,); b.inputs['Roughness'].default_value = 0.03; b.inputs['IOR'].default_value = 1.06
        for k, v in (('Transmission Weight', 1.0), ('Thin Film Thickness', float(g.uniform(380, 620))), ('Thin Film IOR', 1.33), ('Specular IOR Level', 0.9), ('Coat Weight', 0.25)):
            if k in b.inputs: b.inputs[k].default_value = v
        return m
    tints = [(0.75, 0.86, 1.0), (0.9, 0.78, 1.0), (0.72, 1.0, 0.92), (1.0, 0.86, 0.72), (1.0, 0.78, 0.88), (0.8, 0.9, 1.0)]
    webcols = [(1.0, 1.0, 1.0), (1.0, 0.75, 0.9), (0.7, 1.0, 0.9), (1.0, 0.85, 0.6), (0.75, 0.8, 1.0), (0.9, 0.7, 1.0)]
    spheres = [((0.0, 0.0, 0.0), 1.25)]
    tries = 0
    while len(spheres) < 34 and tries < 6000:
        tries += 1
        c = np.array([g.uniform(-4.2, 4.2), g.uniform(-1.0, 16.0), g.uniform(-7.0, 7.0)]); r = float(g.uniform(0.45, 1.5)) * (1 + c[1] / 22)
        if all(np.linalg.norm(c - np.array(c2)) > r + r2 + 0.12 for c2, r2 in spheres) and not (abs(c[0]) < 1.6 and c[1] < -0.2):
            spheres.append((tuple(c), r))
    for i, (c, r) in enumerate(spheres):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=c, segments=96, ring_count=48); ob = bpy.context.object; bpy.ops.object.shade_smooth()
        ob.data.materials.append(bubble_mat(tints[i % len(tints)], i))
        pos, col, rad = G.cosmic_web(n_nodes=150 if i else 260, radius=r * 0.86, seed=40 + i, pts_per_fil=110 if i else 170, cluster_pts=70 if i else 120)
        wc = np.array(webcols[0 if i == 0 else 1 + i % 5], np.float32)
        B.points_object(f'web{i}', pos + np.array(c, np.float32), rad * (0.8 if i == 0 else 1.0), B.additive_material(f'wm{i}', strength=0.30 if i == 0 else 0.20), col * wc)
    # soft lights for rim highlights
    for loc, col_, en in (((-6, -7, 7), (0.6, 0.75, 1.0), 2600), ((7, -5, -4), (1.0, 0.6, 0.9), 1800), ((0, -9, -8), (0.6, 1.0, 0.9), 1200)):
        ld = bpy.data.lights.new('a', 'AREA'); ld.energy = en; ld.color = col_; ld.size = 6; lo = bpy.data.objects.new('a', ld); sc.collection.objects.link(lo)
        lo.location = loc; lo.rotation_euler = (Vector((0, 0, 0)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    cam = B.camera((0, -8.6, 0.0), look=(0, 0, 0.0), lens=34, up='Z'); bpy.context.view_layer.update()
    a = B.render_np(RAW + '/multiverse')
    info = dict(size=[W, H], centre=proj(sc, cam, (0, 0, 0)), edge=proj(sc, cam, (1.25, 0, 0)), n_bubbles=len(spheres))
    json.dump(info, open(OUT + '/multiverse.json', 'w'))
    k = W / 1296.0
    D.to_img(D.tonemap(a, exposure=1.0, bloom=((2 * k, 0.35), (10 * k, 0.25), (40 * k, 0.2)))).save(OUT + '/multiverse.jpg' if W > 1000 else '/tmp/em_work/mv_test.jpg', quality=93)
if what == 'moon':
    sc = B.reset(700, 700, samples=48, transparent=True, bounces=2)
    m = bpy.data.materials.new('moon'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord')
    n1 = nt.nodes.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = 1.15; n1.inputs['Detail'].default_value = 5.0; n1.inputs['Roughness'].default_value = 0.55
    n2 = nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 9.0; n2.inputs['Detail'].default_value = 8.0
    cr = nt.nodes.new('ShaderNodeValToRGB'); el = cr.color_ramp.elements
    el[0].position = 0.43; el[0].color = (0.085, 0.085, 0.09, 1); el[1].position = 0.56; el[1].color = (0.46, 0.45, 0.43, 1)
    mx = nt.nodes.new('ShaderNodeMixRGB'); mx.blend_type = 'MULTIPLY'; mx.inputs['Fac'].default_value = 0.35
    vor = nt.nodes.new('ShaderNodeTexVoronoi'); vor.inputs['Scale'].default_value = 16.0
    bump = nt.nodes.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = 0.25
    for src, dst in ((tc.outputs['Object'], n1.inputs['Vector']), (tc.outputs['Object'], n2.inputs['Vector']), (tc.outputs['Object'], vor.inputs['Vector']),
                     (n1.outputs['Fac'], cr.inputs['Fac']), (cr.outputs['Color'], mx.inputs['Color1']), (n2.outputs['Color'], mx.inputs['Color2']),
                     (mx.outputs['Color'], b.inputs['Base Color']), (vor.outputs['Distance'], bump.inputs['Height']), (bump.outputs['Normal'], b.inputs['Normal'])):
        nt.links.new(src, dst)
    b.inputs['Roughness'].default_value = 1.0
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0, segments=128, ring_count=64); ob = bpy.context.object; ob.data.materials.append(m); bpy.ops.object.shade_smooth()
    ob.rotation_euler = (0.4, 0.2, 1.1)
    ld = bpy.data.lights.new('s', 'SUN'); ld.energy = 5.0; lo = bpy.data.objects.new('s', ld); sc.collection.objects.link(lo); lo.rotation_euler = (math.radians(90), 0, 0)   # light travels along +Y, from the camera side
    B.camera((0, -10, 0), ortho=2.06)
    a = B.render_np(RAW + '/moon')
    rgb = np.clip(a[..., :3], 0, 1) ** (1 / 2.2); al = np.clip(a[..., 3:4], 0, 1)
    from PIL import Image
    Image.fromarray((np.concatenate([rgb, al], 2) * 255 + 0.5).astype(np.uint8), 'RGBA').save(OUT + '/moon.png')
    print('moon disc px', 700 * 2.0 / 2.06)
print('DONE', what)
