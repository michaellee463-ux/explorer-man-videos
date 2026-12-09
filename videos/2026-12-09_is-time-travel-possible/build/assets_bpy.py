"""Blender (bpy, Cycles CPU, headless) scenes for 'Is Time Travel Possible?'. Every picture made here is an illustration.
Usage: python3 assets_bpy.py <name> [spp]
names: wormhole mouth blackhole gridwell embed iss ship lhc cylinder warp cones
Each render is saved as raw/<name>.npy (linear float) and developed to assets/<name>.jpg (opaque) or .png (sprite);
screen positions of labelled 3D points go to assets/<name>.json (pixels in the developed picture)."""
import sys, os, math, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bl_common import *
from bpy_extras.object_utils import world_to_camera_view
import develop as DV

NAME = sys.argv[1]; SPP = int(sys.argv[2]) if len(sys.argv) > 2 else 0
TEX = os.path.join(HERE, 'tex'); OUT = os.path.join(HERE, 'assets')
FULL = (2304, 1296)


# ------------------------------------------------------------------ helpers
def sky_world(img, strength=1.0, rot=0.0):
    w = bpy.context.scene.world; nt = w.node_tree; bg = find(nt, 'ShaderNodeBackground')
    env = N(nt, 'ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(os.path.join(TEX, img))
    if rot:
        tc = N(nt, 'ShaderNodeTexCoord'); mp = N(nt, 'ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (0, 0, rot)
        L(nt, tc.outputs['Generated'], mp.inputs['Vector']); L(nt, mp.outputs['Vector'], env.inputs['Vector'])
    L(nt, env.outputs['Color'], bg.inputs['Color']); bg.inputs['Strength'].default_value = strength


def cam_persp(loc, look, lens=50):
    sc = bpy.context.scene
    cam = link_obj(bpy.data.objects.new('cam', bpy.data.cameras.new('cam'))); sc.camera = cam
    cam.data.lens = lens; cam.location = loc
    cam.rotation_euler = (Vector(look) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    cam.data.clip_start = 0.01; cam.data.clip_end = 5000
    return cam


def proj(points):
    sc = bpy.context.scene; cam = sc.camera; bpy.context.view_layer.update(); out = {}
    for k, p in points.items():
        v = world_to_camera_view(sc, cam, Vector(p)); out[k] = [round(v.x * sc.render.resolution_x, 1), round((1 - v.y) * sc.render.resolution_y, 1)]
    return out


def save_json(d): json.dump(d, open(os.path.join(OUT, NAME + '.json'), 'w'), indent=1)


def cyl(name, r1, r2, depth, loc=(0, 0, 0), axis='Z', seg=48, material=None, smooth=True, caps=True):
    bm = bmesh.new()
    rot = {'Z': Matrix.Identity(4), 'X': Matrix.Rotation(math.radians(90), 4, 'Y'), 'Y': Matrix.Rotation(math.radians(-90), 4, 'X')}[axis]
    bmesh.ops.create_cone(bm, cap_ends=caps, cap_tris=False, segments=seg, radius1=r1, radius2=r2, depth=depth, matrix=Matrix.Translation(loc) @ rot)
    o = mesh_obj(name, bm, smooth=smooth, sharp_angle=40)
    if material: o.data.materials.append(material)
    return o


def box(name, size, loc=(0, 0, 0), material=None, rot=None):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    M = Matrix.Translation(loc) @ (rot or Matrix.Identity(4)) @ Matrix.Diagonal((size[0], size[1], size[2], 1))
    bmesh.ops.transform(bm, matrix=M, verts=bm.verts)
    o = mesh_obj(name, bm, smooth=False)
    if material: o.data.materials.append(material)
    return o


def pydata_obj(name, verts, faces, material=None, smooth=True):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(map(float, v)) for v in verts], [], faces); me.update()
    if smooth:
        for p in me.polygons: p.use_smooth = True
    o = link_obj(bpy.data.objects.new(name, me))
    if material: o.data.materials.append(material)
    return o


def grid_obj(name, X, Y, Z, material=None):
    ny, nx = X.shape; verts = np.stack([X, Y, Z], -1).reshape(-1, 3)
    faces = [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(ny - 1) for i in range(nx - 1)]
    return pydata_obj(name, verts, faces, material)


def torus(name, R, r, material, loc=(0, 0, 0), rot=None, seg=128, mseg=14):
    th = np.linspace(0, 2 * np.pi, seg, endpoint=False); ph = np.linspace(0, 2 * np.pi, mseg, endpoint=False)
    T, P = np.meshgrid(th, ph, indexing='ij')
    V = np.stack([(R + r * np.cos(P)) * np.cos(T), (R + r * np.cos(P)) * np.sin(T), r * np.sin(P)], -1).reshape(-1, 3)
    faces = [(i * mseg + j, ((i + 1) % seg) * mseg + j, ((i + 1) % seg) * mseg + (j + 1) % mseg, i * mseg + (j + 1) % mseg) for i in range(seg) for j in range(mseg)]
    o = pydata_obj(name, V, faces, material); o.location = loc
    if rot: o.rotation_euler = rot
    return o


def wire(o, t):
    wf = o.modifiers.new('wf', 'WIREFRAME'); wf.thickness = t; wf.use_replace = True; wf.use_even_offset = False; return o


def pbr(name, color, metallic=0.0, rough=0.5, emission=None, estr=0.0):
    m, nt, b, out = mat(name); b.inputs['Base Color'].default_value = tuple(color) + (1,)
    b.inputs['Metallic'].default_value = metallic; b.inputs['Roughness'].default_value = rough
    if emission: b.inputs['Emission Color'].default_value = tuple(emission) + (1,); b.inputs['Emission Strength'].default_value = estr
    return m


def glass_emission(name, color, strength, opacity):
    """Emission mixed with transparency: a see-through glowing surface."""
    m, nt, b, out = mat(name); nt.nodes.remove(b)
    em = N(nt, 'ShaderNodeEmission'); em.inputs['Color'].default_value = tuple(color) + (1,); em.inputs['Strength'].default_value = strength
    tr = N(nt, 'ShaderNodeBsdfTransparent'); mx = N(nt, 'ShaderNodeMixShader'); mx.inputs[0].default_value = opacity
    L(nt, tr.outputs[0], mx.inputs[1]); L(nt, em.outputs[0], mx.inputs[2]); L(nt, mx.outputs[0], out.inputs['Surface'])
    return m


def denoise(on=True):
    sc = bpy.context.scene
    try: sc.cycles.use_denoising = on
    except Exception as e: print('no denoiser', e)


def finish(opaque, pts=None, **kw):
    render_raw(NAME)
    a = np.load(os.path.join(RAW, NAME + '.npy')).astype(np.float32)
    if opaque:
        im = DV.to_img(DV.tonemap(a, **kw)); p = os.path.join(OUT, NAME + '.jpg'); im.save(p, quality=94)
    else:
        im = Image_from(DV.develop_array(a, **kw)); p = os.path.join(OUT, NAME + '.png'); im.save(p)
    d = dict(size=list(im.size))
    if pts: d.update(pts)
    save_json(d); print('saved', p, im.size, flush=True)


def Image_from(arr):
    from PIL import Image
    return Image.fromarray(arr, 'RGBA')


# ------------------------------------------------------------------ the wormhole mouth: a sphere that shows another sky
def mouth_material():
    m, nt, b, out = mat('mouth'); nt.nodes.remove(b)
    tc = N(nt, 'ShaderNodeTexCoord'); env = N(nt, 'ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(os.path.join(TEX, 'sky_b.png'))
    L(nt, tc.outputs['Reflection'], env.inputs['Vector'])
    em1 = N(nt, 'ShaderNodeEmission'); em1.inputs['Strength'].default_value = 1.9; L(nt, env.outputs['Color'], em1.inputs['Color'])
    lw = N(nt, 'ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = 0.30
    pw = N(nt, 'ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 5.0; L(nt, lw.outputs['Facing'], pw.inputs[0])
    ml = N(nt, 'ShaderNodeMath'); ml.operation = 'MULTIPLY'; ml.inputs[1].default_value = 7.0; L(nt, pw.outputs[0], ml.inputs[0])
    em2 = N(nt, 'ShaderNodeEmission'); em2.inputs['Color'].default_value = (0.45, 0.78, 1.0, 1); L(nt, ml.outputs[0], em2.inputs['Strength'])
    ad = N(nt, 'ShaderNodeAddShader'); L(nt, em1.outputs[0], ad.inputs[0]); L(nt, em2.outputs[0], ad.inputs[1]); L(nt, ad.outputs[0], out.inputs['Surface'])
    return m


def wormhole():
    sc = reset(FULL[0], FULL[1], SPP or 40, transparent=False, bounces=8); sc.cycles.transmission_bounces = 8
    sky_world('sky_a.png', 1.0)
    cam_persp((0.0, -9.0, 0.5), (1.55, 0, 0.12), lens=40)
    o = uv_sphere('mouth', 1.0, 160, 80); o.data.materials.append(mouth_material())
    ls = uv_sphere('lens', 1.42, 160, 80); m, nt, b, out = mat('lens'); nt.nodes.remove(b)
    rf = N(nt, 'ShaderNodeBsdfRefraction'); rf.inputs['IOR'].default_value = 1.13; rf.inputs['Roughness'].default_value = 0.0
    L(nt, rf.outputs[0], out.inputs['Surface']); ls.data.materials.append(m)
    finish(True, proj(dict(centre=(0, 0, 0), rim=(1.0, 0, 0), lens=(1.42, 0, 0))), exposure=1.0, bloom=((3, 0.30), (14, 0.22), (60, 0.16)))


def mouth():
    sc = reset(900, 900, SPP or 40, transparent=True, bounces=2)
    cam_persp((0.0, -9.0, 0.0), (0, 0, 0), lens=120)
    o = uv_sphere('mouth', 1.0, 160, 80); o.data.materials.append(mouth_material())
    finish(False, proj(dict(centre=(0, 0, 0), rim=(1.0, 0, 0))), exposure=1.0, bloom=0.5, sigma_frac=0.02, fade=(0.86, 0.99))


# ------------------------------------------------------------------ black hole with a glowing disc (illustration: the light bending is drawn, not computed)
def blackhole():
    sc = reset(FULL[0], FULL[1], SPP or 48, transparent=False, bounces=4)
    sky_world('sky_a.png', 0.8, rot=2.1)
    cam = cam_persp((0.0, -15.0, 1.55), (0, 0, 0.1), lens=36)
    s = uv_sphere('bh', 1.0, 128, 64); s.data.materials.append(emission_mat('blk', (0, 0, 0), 0.0))
    rin, rout = 1.55, 6.2
    def disc_mat(name, rin, rout, strength, axis_r='disc'):
        m, nt, b, out = mat(name); nt.nodes.remove(b)
        tc = N(nt, 'ShaderNodeTexCoord'); sep = N(nt, 'ShaderNodeSeparateXYZ'); L(nt, tc.outputs['Object'], sep.inputs[0])
        ln = N(nt, 'ShaderNodeVectorMath'); ln.operation = 'LENGTH'; L(nt, tc.outputs['Object'], ln.inputs[0])
        su = N(nt, 'ShaderNodeMath'); su.operation = 'SUBTRACT'; su.inputs[1].default_value = rin; L(nt, ln.outputs['Value'], su.inputs[0])
        dv = N(nt, 'ShaderNodeMath'); dv.operation = 'DIVIDE'; dv.inputs[1].default_value = rout - rin; dv.use_clamp = True; L(nt, su.outputs[0], dv.inputs[0])
        cr = N(nt, 'ShaderNodeValToRGB'); e = cr.color_ramp.elements
        e[0].position = 0.0; e[0].color = (1.0, 0.93, 0.78, 1); e[1].position = 1.0; e[1].color = (0.10, 0.008, 0.0, 1)
        e1 = e.new(0.22); e1.color = (1.0, 0.56, 0.16, 1); e2 = e.new(0.6); e2.color = (0.72, 0.17, 0.03, 1)
        L(nt, dv.outputs[0], cr.inputs['Fac'])
        # streaks: noise that varies fast with radius, slowly around the disc
        r5 = N(nt, 'ShaderNodeMath'); r5.operation = 'MULTIPLY'; r5.inputs[1].default_value = 6.0; L(nt, ln.outputs['Value'], r5.inputs[0])
        xs = N(nt, 'ShaderNodeMath'); xs.operation = 'MULTIPLY'; xs.inputs[1].default_value = 0.55; L(nt, sep.outputs['X'], xs.inputs[0])
        ys = N(nt, 'ShaderNodeMath'); ys.operation = 'MULTIPLY'; ys.inputs[1].default_value = 0.55; L(nt, sep.outputs['Y'], ys.inputs[0])
        cb = N(nt, 'ShaderNodeCombineXYZ'); L(nt, xs.outputs[0], cb.inputs[0]); L(nt, ys.outputs[0], cb.inputs[1]); L(nt, r5.outputs[0], cb.inputs[2])
        no = N(nt, 'ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 1.0; no.inputs['Detail'].default_value = 6.0; L(nt, cb.outputs[0], no.inputs['Vector'])
        st = N(nt, 'ShaderNodeMath'); st.operation = 'MULTIPLY_ADD'; st.inputs[1].default_value = 1.5; st.inputs[2].default_value = 0.25; L(nt, no.outputs[0], st.inputs[0])
        # brightness falls with radius; the side turning toward us (x < 0) is brighter
        fa = N(nt, 'ShaderNodeMath'); fa.operation = 'SUBTRACT'; fa.inputs[0].default_value = 1.0; L(nt, dv.outputs[0], fa.inputs[1])
        fp = N(nt, 'ShaderNodeMath'); fp.operation = 'POWER'; fp.inputs[1].default_value = 1.7; L(nt, fa.outputs[0], fp.inputs[0])
        dp = N(nt, 'ShaderNodeMath'); dp.operation = 'MULTIPLY_ADD'; dp.inputs[1].default_value = -0.50 / rout; dp.inputs[2].default_value = 1.0; L(nt, sep.outputs['X'], dp.inputs[0])
        m1 = N(nt, 'ShaderNodeMath'); m1.operation = 'MULTIPLY'; L(nt, fp.outputs[0], m1.inputs[0]); L(nt, st.outputs[0], m1.inputs[1])
        m2 = N(nt, 'ShaderNodeMath'); m2.operation = 'MULTIPLY'; L(nt, m1.outputs[0], m2.inputs[0]); L(nt, dp.outputs[0], m2.inputs[1])
        m3 = N(nt, 'ShaderNodeMath'); m3.operation = 'MULTIPLY'; m3.inputs[1].default_value = strength; L(nt, m2.outputs[0], m3.inputs[0])
        em = N(nt, 'ShaderNodeEmission'); L(nt, cr.outputs['Color'], em.inputs['Color']); L(nt, m3.outputs[0], em.inputs['Strength'])
        tr = N(nt, 'ShaderNodeBsdfTransparent'); mx = N(nt, 'ShaderNodeMixShader')
        op = N(nt, 'ShaderNodeMath'); op.operation = 'MULTIPLY'; op.inputs[1].default_value = 2.2; op.use_clamp = True; L(nt, m2.outputs[0], op.inputs[0])
        L(nt, op.outputs[0], mx.inputs[0]); L(nt, tr.outputs[0], mx.inputs[1]); L(nt, em.outputs[0], mx.inputs[2]); L(nt, mx.outputs[0], out.inputs['Surface'])
        return m
    def annulus(name, rin, rout, material, nr=48, nth=256):
        r = np.linspace(rin, rout, nr); th = np.linspace(0, 2 * np.pi, nth, endpoint=False); Rr, T = np.meshgrid(r, th, indexing='ij')
        V = np.stack([Rr * np.cos(T), Rr * np.sin(T), np.zeros_like(Rr)], -1).reshape(-1, 3)
        faces = [(i * nth + j, i * nth + (j + 1) % nth, (i + 1) * nth + (j + 1) % nth, (i + 1) * nth + j) for i in range(nr - 1) for j in range(nth)]
        return pydata_obj(name, V, faces, material)
    annulus('disc', rin, rout, disc_mat('disc', rin, rout, 9.0))
    # the far side of the disc, bent over and under the hole by gravity: drawn as a ring that faces the camera
    halo = annulus('halo', 1.02, 2.05, disc_mat('halo', 1.0, 2.05, 5.0))
    halo.rotation_euler = cam.rotation_euler
    finish(True, proj(dict(centre=(0, 0, 0), rim=(1.0, 0, 0), disc_l=(-rout, 0, 0), disc_r=(rout, 0, 0))), exposure=1.0, bloom=((3, 0.35), (16, 0.28), (70, 0.2)))


# ------------------------------------------------------------------ a rubber-sheet picture of gravity: a grid dented by a mass (the planet is added in 2D)
def gridwell():
    sc = reset(FULL[0], FULL[1], SPP or 24, transparent=True, bounces=2)
    cam_persp((0.0, -15.5, 7.6), (0, 0.4, -1.0), lens=40)
    n = 97; x = np.linspace(-11, 11, n); X, Y = np.meshgrid(x, x); Rr = np.hypot(X, Y); Z = -3.0 / np.sqrt(Rr ** 2 + 1.5 ** 2) * 1.5
    g = grid_obj('grid', X, Y, Z); wire(g, 0.035); g.data.materials.append(depth_emission('gl', (0.22, 0.72, 1.0), 2.6, k=0.085))
    r = 1.45; zc = float(-3.0 / 1.5 * 1.5) + r * 0.78
    s = uv_sphere('planet', r, 96, 48, loc=(0, 0, zc)); m, nt, b, out = mat('hold'); nt.nodes.remove(b)
    ho = N(nt, 'ShaderNodeHoldout'); L(nt, ho.outputs[0], out.inputs['Surface']); s.data.materials.append(m)
    cam = sc.camera; right = cam.matrix_world.to_3x3() @ Vector((1, 0, 0))
    def zs(xx, yy): return float(-3.0 / math.sqrt(xx * xx + yy * yy + 1.5 ** 2) * 1.5)
    pts = dict(planet=(0, 0, zc), planet_edge=tuple(Vector((0, 0, zc)) + right * r), low=(2.6, -1.4, zs(2.6, -1.4)), high=(8.3, -2.4, zs(8.3, -2.4)), low2=(-2.7, -1.6, zs(-2.7, -1.6)), high2=(-8.4, -2.2, zs(-8.4, -2.2)))
    finish(False, proj(pts), exposure=1.0, bloom=0.35, sigma_frac=0.004)


# ------------------------------------------------------------------ wormhole 'tunnel' diagram: two sheets of space joined by a throat
def embed():
    sc = reset(FULL[0], FULL[1], SPP or 24, transparent=True, bounces=2)
    cam_persp((0.0, -19.0, 5.2), (0, 0, -0.35), lens=44)
    b0, z0, Rm = 0.95, 2.35, 8.2; nr, nth = 46, 80
    u = np.linspace(0, 1, nr); r = b0 + (Rm - b0) * u ** 1.7; th = np.linspace(0, 2 * np.pi, nth, endpoint=False)
    zprof = z0 * (1 - np.exp(-(r - b0) / 1.05)) ** 0.5
    Rr, T = np.meshgrid(r, th, indexing='ij'); Zp = np.repeat(zprof[:, None], nth, 1)
    faces = [(i * nth + j, i * nth + (j + 1) % nth, (i + 1) * nth + (j + 1) % nth, (i + 1) * nth + j) for i in range(nr - 1) for j in range(nth)]
    for sgn, col, nm in ((1, (0.22, 0.75, 1.0), 'top'), (-1, (0.85, 0.45, 1.0), 'bot')):
        V = np.stack([Rr * np.cos(T), Rr * np.sin(T), sgn * Zp], -1).reshape(-1, 3)
        solid = pydata_obj(nm + '_s', V, faces, emission_mat(nm + '_dark', (0.012, 0.018, 0.05), 1.0))
        w = pydata_obj(nm + '_w', V * np.array([1.0, 1.0, 1.0]) + np.array([0, 0, sgn * 0.004]), faces, emission_mat(nm + '_l', col, 2.4)); wire(w, 0.03)
    pts = dict(A=(0, 0, z0 * 0.92), B=(0, 0, -z0 * 0.92), throat=(0, 0, 0), topL=(-6.0, -3.0, z0), botL=(-6.0, -6.0, -z0), topR=(6.0, -3.0, z0), botR=(6.0, -6.0, -z0), throatL=(-b0, 0, 0), throatR=(b0, 0, 0))
    finish(False, proj(pts), exposure=1.0, bloom=0.3, sigma_frac=0.004)


# ------------------------------------------------------------------ space station (simple model: truss, eight solar wings, modules, radiators)
def iss():
    sc = reset(1700, 1100, SPP or 64, transparent=True, bounces=4); denoise()
    cam_persp((14.5, -20.0, 10.0), (0, 0.3, -0.2), lens=60)
    metal = pbr('metal', (0.62, 0.64, 0.68), 0.85, 0.32); white = pbr('white', (0.92, 0.92, 0.90), 0.1, 0.45); gold = pbr('gold', (0.95, 0.62, 0.20), 0.9, 0.35)
    m, nt, b, out = mat('solar'); ck = N(nt, 'ShaderNodeTexChecker'); tc = N(nt, 'ShaderNodeTexCoord'); ck.inputs['Scale'].default_value = 9.0
    ck.inputs['Color1'].default_value = (0.02, 0.05, 0.22, 1); ck.inputs['Color2'].default_value = (0.05, 0.11, 0.38, 1)
    L(nt, tc.outputs['Object'], ck.inputs['Vector']); L(nt, ck.outputs['Color'], b.inputs['Base Color']); b.inputs['Metallic'].default_value = 0.7; b.inputs['Roughness'].default_value = 0.28
    solar = m
    box('truss', (11.0, 0.34, 0.34), (0, 0, 0), metal)
    for x in (-5.1, -3.7, 3.7, 5.1):
        for sy in (-1, 1):
            box('wing', (1.15, 3.9, 0.035), (x, sy * 2.35, 0), solar, Matrix.Rotation(math.radians(18), 4, 'Y'))
            box('mast', (0.06, 4.0, 0.06), (x, sy * 2.3, 0), gold)
    for x in (-1.9, 1.9):
        box('rad', (0.9, 2.5, 0.03), (x, -1.65, 0.05), white, Matrix.Rotation(math.radians(70), 4, 'Y'))
    cyl('mod1', 0.46, 0.46, 5.6, (0, 1.1, -0.42), 'Y', material=white); cyl('mod2', 0.40, 0.40, 3.6, (0, 2.6, -0.42), 'X', material=white)
    cyl('mod3', 0.36, 0.36, 2.2, (0, -1.0, -0.42), 'X', material=metal); cyl('node', 0.52, 0.52, 0.9, (0, 3.9, -0.42), 'Y', material=metal)
    cyl('soyuz', 0.30, 0.22, 1.3, (0, -2.1, -0.42), 'Y', material=pbr('dk', (0.25, 0.27, 0.3), 0.6, 0.4))
    ld = bpy.data.lights.new('sun', 'SUN'); l = link_obj(bpy.data.objects.new('sun', ld)); ld.energy = 5.5; ld.angle = math.radians(1)
    l.rotation_euler = (Vector((0, 0, 0)) - Vector((-5, -7, 8))).to_track_quat('-Z', 'Y').to_euler()
    light('AREA', (6, -3, -6), 500, 10, (0.45, 0.65, 1.0))          # earthshine from below
    world_color((0.35, 0.45, 0.8), 0.10)
    finish(False, None, exposure=1.0, bloom=0.12, sigma_frac=0.006)


# ------------------------------------------------------------------ the 1 g ship (illustration)
def ship():
    sc = reset(1800, 800, SPP or 64, transparent=True, bounces=4); denoise()
    cam_persp((0.5, -22.0, 4.2), (-1.6, 0, 0), lens=60)
    hull = pbr('hull', (0.80, 0.82, 0.86), 0.9, 0.28); dark = pbr('dark', (0.10, 0.11, 0.14), 0.7, 0.4); red = pbr('red', (0.85, 0.16, 0.10), 0.3, 0.4)
    cyl('body', 0.44, 0.44, 4.4, (0.4, 0, 0), 'X', material=hull); cyl('nose', 0.44, 0.04, 1.5, (3.35, 0, 0), 'X', material=hull)
    cyl('band', 0.455, 0.455, 0.25, (1.6, 0, 0), 'X', material=red); cyl('bell', 0.62, 0.30, 0.9, (-2.25, 0, 0), 'X', material=dark)
    torus('ring', 1.25, 0.15, hull, loc=(0.2, 0, 0), rot=(0, math.radians(90), 0))
    for a in (0, 120, 240):
        o = box('spoke', (0.07, 0.07, 1.25), (0.2, 0, 0), dark); o.rotation_euler = (math.radians(a), 0, 0)
        bpy.context.view_layer.update(); o.location = (0.2, -math.sin(math.radians(a)) * 0.62, math.cos(math.radians(a)) * 0.62)
    # exhaust: a long glowing cone
    m, nt, b, out = mat('flame'); nt.nodes.remove(b)
    tc = N(nt, 'ShaderNodeTexCoord'); sep = N(nt, 'ShaderNodeSeparateXYZ'); L(nt, tc.outputs['Object'], sep.inputs[0])
    ma = N(nt, 'ShaderNodeMath'); ma.operation = 'MULTIPLY_ADD'; ma.inputs[1].default_value = 1.0 / 4.6; ma.inputs[2].default_value = 0.5; ma.use_clamp = True; L(nt, sep.outputs['X'], ma.inputs[0])
    pw = N(nt, 'ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 2.2; L(nt, ma.outputs[0], pw.inputs[0])
    st = N(nt, 'ShaderNodeMath'); st.operation = 'MULTIPLY'; st.inputs[1].default_value = 16.0; L(nt, pw.outputs[0], st.inputs[0])
    em = N(nt, 'ShaderNodeEmission'); em.inputs['Color'].default_value = (0.45, 0.72, 1.0, 1); L(nt, st.outputs[0], em.inputs['Strength'])
    tr = N(nt, 'ShaderNodeBsdfTransparent'); mx = N(nt, 'ShaderNodeMixShader'); L(nt, pw.outputs[0], mx.inputs[0]); L(nt, tr.outputs[0], mx.inputs[1]); L(nt, em.outputs[0], mx.inputs[2])
    L(nt, mx.outputs[0], out.inputs['Surface'])
    f = cyl('flame', 0.03, 0.40, 4.6, (0, 0, 0), 'X', material=m, caps=False); f.location = (-5.0, 0, 0)
    ld = bpy.data.lights.new('sun', 'SUN'); l = link_obj(bpy.data.objects.new('sun', ld)); ld.energy = 5.0; ld.angle = math.radians(2)
    l.rotation_euler = (Vector((0, 0, 0)) - Vector((4, -7, 6))).to_track_quat('-Z', 'Y').to_euler()
    light('AREA', (-6, -2, -3), 900, 6, (0.45, 0.7, 1.0)); world_color((0.4, 0.5, 0.9), 0.12)
    finish(False, None, exposure=1.0, bloom=0.5, sigma_frac=0.012)


# ------------------------------------------------------------------ collider tunnel (illustration of the LHC's blue magnets)
def lhc():
    sc = reset(FULL[0], FULL[1], SPP or 96, transparent=False, bounces=4); denoise()
    world_color((0.02, 0.03, 0.05), 1.0)
    cam_persp((1.05, 0.0, 0.25), (-0.35, 40.0, -0.25), lens=24)
    conc = pbr('conc', (0.36, 0.36, 0.35), 0.0, 0.9); floor = pbr('floor', (0.20, 0.21, 0.22), 0.0, 0.55); blue = pbr('blue', (0.02, 0.16, 0.78), 0.35, 0.30)
    silver = pbr('silver', (0.75, 0.76, 0.78), 0.9, 0.3); yel = pbr('yel', (0.95, 0.72, 0.08), 0.1, 0.5)
    cyl('tunnel', 2.3, 2.3, 400, (0, 150, 0.35), 'Y', seg=64, material=conc, caps=False)
    box('floor', (5, 400, 0.1), (0, 150, -1.3), floor)
    for k in range(36):
        y = 2.2 + k * 4.4
        cyl('mag', 0.52, 0.52, 3.8, (-0.85, y, -0.42), 'Y', material=blue); cyl('con', 0.34, 0.34, 0.62, (-0.85, y + 2.2, -0.42), 'Y', material=silver)
        box('foot', (0.5, 0.35, 0.5), (-0.85, y - 1.2, -1.05), yel); box('foot', (0.5, 0.35, 0.5), (-0.85, y + 1.2, -1.05), yel)
        if k % 2 == 0: light('AREA', (0.3, y, 2.35), 420, 1.4, (1.0, 0.96, 0.88), target=(0.3, y, 0))
    box('tray', (0.5, 400, 0.06), (1.75, 150, 1.5), silver); box('rail', (0.08, 400, 0.08), (1.3, 150, -1.22), yel)
    pts = proj(dict(a0=(-0.85, 2.0, 0.12), a1=(-0.85, 150.0, 0.12), b0=(-0.85, 2.0, -0.42), b1=(-0.85, 150.0, -0.42)))
    finish(True, pts, exposure=1.25, bloom=((3, 0.12), (18, 0.10)))


# ------------------------------------------------------------------ Tipler's cylinder (illustration): an endless spinning cylinder with a loop round it
def cylinder():
    sc = reset(1200, 1200, SPP or 32, transparent=False, bounces=2)
    sky_world('sky_a.png', 0.6, rot=1.0)
    cam_persp((3.4, -7.2, 2.3), (0.2, 0, 0.1), lens=34)
    m, nt, b, out = mat('cyl'); nt.nodes.remove(b)
    tc = N(nt, 'ShaderNodeTexCoord'); ck = N(nt, 'ShaderNodeTexChecker'); ck.inputs['Scale'].default_value = 2.4
    ck.inputs['Color1'].default_value = (1.0, 0.70, 0.26, 1); ck.inputs['Color2'].default_value = (0.20, 0.06, 0.015, 1)
    L(nt, tc.outputs['Object'], ck.inputs['Vector'])
    lw = N(nt, 'ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = 0.4
    st = N(nt, 'ShaderNodeMath'); st.operation = 'MULTIPLY_ADD'; st.inputs[1].default_value = -1.7; st.inputs[2].default_value = 2.4; L(nt, lw.outputs['Facing'], st.inputs[0])
    em = N(nt, 'ShaderNodeEmission'); L(nt, ck.outputs['Color'], em.inputs['Color']); L(nt, st.outputs[0], em.inputs['Strength']); L(nt, em.outputs[0], out.inputs['Surface'])
    c = cyl('cyl', 0.85, 0.85, 400, (0, 0, 0), 'Z', seg=96, material=m); c.rotation_euler = (math.radians(62), 0, math.radians(-38))
    for rr, zz in ((2.0, 0.0),):
        t = torus('loop', rr, 0.045, emission_mat('loop', (1.0, 0.80, 0.30), 9.0), loc=(0, 0, 0)); t.rotation_euler = c.rotation_euler
    finish(True, proj(dict(centre=(0, 0, 0))), exposure=1.0, bloom=((3, 0.3), (14, 0.25), (50, 0.15)))


# ------------------------------------------------------------------ warp bubble (illustration): space stretched behind, squeezed in front
def warp():
    sc = reset(1200, 1200, SPP or 24, transparent=False, bounces=2)
    sky_world('sky_a.png', 0.45, rot=3.0)
    cam_persp((-6.0, -10.0, 5.6), (0.4, 0, -0.3), lens=38)
    n = 81; x = np.linspace(-8, 8, n); X, Y = np.meshgrid(x, x); s = 1.9
    Z = 2.6 * (-(X) / s) * np.exp(-(X ** 2 + Y ** 2) / (2 * s * s))
    g = grid_obj('grid', X, Y, Z); wire(g, 0.03); g.data.materials.append(depth_emission('gl', (0.22, 0.72, 1.0), 2.4, k=0.06))
    o = uv_sphere('ship', 1.0, 48, 24, loc=(0, 0, 0.42), scale=(0.62, 0.22, 0.20)); o.data.materials.append(emission_mat('sh', (1.0, 0.86, 0.55), 3.0))
    finish(True, proj(dict(ship=(0, 0, 0.42), front=(2.6, 0, -1.6), back=(-2.6, 0, 1.6))), exposure=1.0, bloom=((3, 0.3), (14, 0.2)))


# ------------------------------------------------------------------ tilted light cones around a loop (illustration of a closed timelike curve)
def cones():
    sc = reset(FULL[0], FULL[1], SPP or 24, transparent=True, bounces=2)
    cam_persp((0.0, -11.5, 5.6), (0, 0, -0.25), lens=46)
    R = 3.4; gl = glass_emission('cone', (0.25, 0.75, 1.0), 1.5, 0.42); up = glass_emission('cone_up', (0.8, 0.85, 1.0), 1.2, 0.40)
    def hourglass(loc, tilt_axis, tilt, material):
        for sgn in (1, -1):
            bm = bmesh.new()
            bmesh.ops.create_cone(bm, cap_ends=False, segments=40, radius1=0.0 if sgn > 0 else 0.46, radius2=0.46 if sgn > 0 else 0.0, depth=0.8, matrix=Matrix.Translation((0, 0, sgn * 0.4)))
            o = mesh_obj('cone', bm, smooth=True); o.data.materials.append(material)
            o.matrix_world = Matrix.Translation(loc) @ Matrix.Rotation(tilt, 4, tilt_axis)
    n = 14
    for k in range(n):
        th = 2 * math.pi * k / n; pos = Vector((R * math.cos(th), R * math.sin(th), 0)); radial = Vector((math.cos(th), math.sin(th), 0))
        hourglass(pos, radial, math.radians(-64), gl)              # tipped over toward the direction of travel round the ring
    hourglass(Vector((0, 0, 0)), Vector((1, 0, 0)), 0.0, up)       # an ordinary, upright light cone for comparison
    torus('loop', R, 0.04, emission_mat('loop', (1.0, 0.80, 0.30), 9.0))
    wire(grid_obj('floor', *np.meshgrid(np.linspace(-7, 7, 29), np.linspace(-7, 7, 29)), np.full((29, 29), -0.85)), 0.012).data.materials.append(emission_mat('fl', (0.10, 0.22, 0.45), 1.0))
    finish(False, proj(dict(centre=(0, 0, 0), up_top=(0, 0, 0.85), front=(0, -R, 0), right=(R, 0, 0), left=(-R, 0, 0))), exposure=1.0, bloom=0.35, sigma_frac=0.005)


if __name__ == '__main__':
    globals()[NAME]()
