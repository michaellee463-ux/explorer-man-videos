"""Blender (Cycles CPU) hero objects for the cut-the-omniverse long-form. Every object is rendered front-on with an orthographic
camera so its true diameter spans FILL (0.8) of the image width unless noted; develop.py turns the linear renders into sprites.
Usage: python3 assets_bpy.py <name> [res] [spp]
names: omniverse foam universe laniakea milkyway sun earth person rbc virus dna atom proton"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bl_common import *
NAME = sys.argv[1]; RES = int(sys.argv[2]) if len(sys.argv) > 2 else 1200; SPP = int(sys.argv[3]) if len(sys.argv) > 3 else 64
TEX = os.path.join(HERE, 'tex')


def studio(key=900, rim=450, fill=220, amb=0.06):
    light('AREA', (-3.2, -4.5, 3.6), key, 4.5)
    light('AREA', (3.8, 2.5, 2.0), rim, 4.0, (0.45, 0.75, 1.0))
    light('AREA', (3.5, -3.0, -2.5), fill, 5.0, (1.0, 0.85, 0.7))
    world_color((0.5, 0.6, 1.0), amb)


# ------------------------------------------------------------------ the omniverse: an endless field of bubble multiverses
def bubble_field(name, n, rmed, marbles, palette, seed, backdrop, ortho=False, depth=(-2.0, 14.0)):
    sc = reset(RES, RES, SPP, transparent=False); rng = np.random.default_rng(seed)
    cam = link_obj(bpy.data.objects.new('cam', bpy.data.cameras.new('cam'))); sc.camera = cam
    cam.location = (0, -8, 0); cam.rotation_euler = (math.radians(90), 0, 0); cam.data.clip_end = 200
    if ortho: cam.data.type = 'ORTHO'; cam.data.ortho_scale = 2.5
    else: cam.data.lens_unit = 'FOV'; cam.data.angle = math.radians(34)
    # shared meshes and materials
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=24, radius=1.0); sme = bpy.data.meshes.new('s'); bm.to_mesh(sme); bm.free()
    for p in sme.polygons: p.use_smooth = True
    m, nt, b, out = mat('shell'); nt.nodes.remove(b)
    oi = N(nt, 'ShaderNodeObjectInfo'); lw = N(nt, 'ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = 0.22
    pw = N(nt, 'ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 1.6; L(nt, lw.outputs['Facing'], pw.inputs[0])
    fa = N(nt, 'ShaderNodeMath'); fa.operation = 'MULTIPLY_ADD'; fa.inputs[1].default_value = 0.92; fa.inputs[2].default_value = 0.035; L(nt, pw.outputs[0], fa.inputs[0])
    em = N(nt, 'ShaderNodeEmission'); em.inputs['Strength'].default_value = 3.2; L(nt, oi.outputs['Color'], em.inputs['Color'])
    tr = N(nt, 'ShaderNodeBsdfTransparent'); mx = N(nt, 'ShaderNodeMixShader')
    L(nt, fa.outputs[0], mx.inputs[0]); L(nt, tr.outputs[0], mx.inputs[1]); L(nt, em.outputs[0], mx.inputs[2]); L(nt, mx.outputs[0], out.inputs['Surface'])
    sme.materials.append(m)
    mme = sme.copy()
    m2, nt2, b2, out2 = mat('marble'); nt2.nodes.remove(b2)
    oi2 = N(nt2, 'ShaderNodeObjectInfo'); tc = N(nt2, 'ShaderNodeTexCoord'); vo = N(nt2, 'ShaderNodeTexVoronoi'); vo.feature = 'DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value = 4.2
    L(nt2, tc.outputs['Object'], vo.inputs['Vector'])
    cr = N(nt2, 'ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].position = 0.0; e[0].color = (1, 1, 1, 1); e[1].position = 0.16; e[1].color = (0.04, 0.04, 0.04, 1)
    L(nt2, vo.outputs['Distance'], cr.inputs['Fac'])
    lw2 = N(nt2, 'ShaderNodeLayerWeight'); lw2.inputs['Blend'].default_value = 0.5
    sh = N(nt2, 'ShaderNodeMath'); sh.operation = 'MULTIPLY_ADD'; sh.inputs[1].default_value = -0.75; sh.inputs[2].default_value = 1.0; L(nt2, lw2.outputs['Facing'], sh.inputs[0])
    mxc = N(nt2, 'ShaderNodeMix'); mxc.data_type = 'RGBA'; L(nt2, cr.outputs['Color'], mxc.inputs[0]); L(nt2, oi2.outputs['Color'], mxc.inputs[6]); mxc.inputs[7].default_value = (1, 0.97, 0.9, 1)
    st = N(nt2, 'ShaderNodeMath'); st.operation = 'MULTIPLY_ADD'; st.inputs[1].default_value = 5.0; st.inputs[2].default_value = 0.55; L(nt2, cr.outputs['Color'], st.inputs[0])
    st2 = N(nt2, 'ShaderNodeMath'); st2.operation = 'MULTIPLY'; L(nt2, st.outputs[0], st2.inputs[0]); L(nt2, sh.outputs[0], st2.inputs[1])
    em2 = N(nt2, 'ShaderNodeEmission'); L(nt2, mxc.outputs[2], em2.inputs['Color']); L(nt2, st2.outputs[0], em2.inputs['Strength'])
    L(nt2, em2.outputs[0], out2.inputs['Surface']); mme.materials.clear(); mme.materials.append(m2)
    placed = []; tries = 0
    half = math.tan(math.radians(17)) * 1.22
    while len(placed) < n and tries < n * 60:
        tries += 1
        y = rng.uniform(*depth); dist = y + 8.0
        ext = 1.5 if ortho else half * dist
        x, z = rng.uniform(-ext, ext, 2); r = float(np.clip(rng.lognormal(math.log(rmed), 0.5), rmed * 0.35, rmed * 3.2)) * (1.0 if ortho else (0.55 + 0.05 * dist))
        if any((x - a) ** 2 + (y - b_) ** 2 + (z - c) ** 2 < (0.72 * (r + rr)) ** 2 for a, b_, c, rr in placed): continue
        placed.append((x, y, z, r))
    for (x, y, z, r) in placed:
        col = np.array(palette[rng.integers(len(palette))], float) * rng.uniform(0.75, 1.25, 3)
        dim = math.exp(-(y - depth[0]) / 11.0)
        o = link_obj(bpy.data.objects.new('b', sme)); o.location = (x, y, z); o.scale = (r, r, r); o.color = tuple(np.clip(col * dim, 0, 4)) + (1,)
        for _ in range(int(rng.integers(*marbles)) if marbles[1] > 0 else 0):
            rr = r * rng.uniform(0.15, 0.30); d = rng.normal(size=3); d /= np.linalg.norm(d); d *= r * rng.uniform(0.0, 0.62)
            mo = link_obj(bpy.data.objects.new('m', mme)); mo.location = (x + d[0], y + d[1], z + d[2]); mo.scale = (rr, rr, rr)
            mo.rotation_euler = tuple(rng.uniform(0, 6.28, 3)); mo.color = tuple(np.clip((col * 0.6 + 0.4) * dim, 0, 4)) + (1,)
    # backdrop: faint nebula so there is no empty black between bubbles
    bm = bmesh.new(); s = 60
    vs = [bm.verts.new(p) for p in ((-s, depth[1] + 4, -s), (s, depth[1] + 4, -s), (s, depth[1] + 4, s), (-s, depth[1] + 4, s))]; bm.faces.new(vs)
    bd = mesh_obj('backdrop', bm, smooth=False)
    m3, nt3, b3, out3 = mat('backdrop'); nt3.nodes.remove(b3)
    tc3 = N(nt3, 'ShaderNodeTexCoord'); no = N(nt3, 'ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 0.11; no.inputs['Detail'].default_value = 8; no.inputs['Roughness'].default_value = 0.62
    L(nt3, tc3.outputs['Object'], no.inputs['Vector'])
    cr3 = N(nt3, 'ShaderNodeValToRGB'); e = cr3.color_ramp.elements; e[0].position = 0.36; e[0].color = backdrop[0] + (1,); e[1].position = 0.74; e[1].color = backdrop[1] + (1,)
    L(nt3, no.outputs['Fac'], cr3.inputs['Fac'])
    em3 = N(nt3, 'ShaderNodeEmission'); L(nt3, cr3.outputs['Color'], em3.inputs['Color']); em3.inputs['Strength'].default_value = 1.0
    L(nt3, em3.outputs[0], out3.inputs['Surface']); bd.data.materials.append(m3)
    print('bubbles', len(placed), flush=True)
    render_raw(name)


PAL_OMNI = [(0.15, 0.75, 1.0), (0.35, 0.45, 1.0), (0.75, 0.35, 1.0), (1.0, 0.35, 0.75), (1.0, 0.72, 0.25), (0.2, 1.0, 0.75), (0.55, 0.65, 1.0)]


# ------------------------------------------------------------------ the observable universe: galaxies along a cosmic web (illustration)
def universe():
    from scipy.spatial import cKDTree
    sc = reset(RES, RES, SPP); ortho_cam(); rng = np.random.default_rng(11)
    S = rng.uniform(-1.3, 1.3, (420, 3)); tree = cKDTree(S); keep = []; prob = []
    while sum(len(k) for k in keep) < 115000:
        C = rng.uniform(-1, 1, (500000, 3)); C = C[(C ** 2).sum(1) < 0.985 ** 2]
        d, _ = tree.query(C, k=4)
        fil = np.exp(-(d[:, 2] - d[:, 0]) / 0.030); wall = np.exp(-(d[:, 1] - d[:, 0]) / 0.016); node = np.exp(-(d[:, 3] - d[:, 0]) / 0.045)
        p = 0.004 + 0.10 * wall + 0.80 * fil + 1.3 * node
        sel = rng.uniform(0, 2.0, len(C)) < p
        keep.append(C[sel]); prob.append(p[sel])
    Pn = np.concatenate(keep)[:115000]; pr = np.concatenate(prob)[:115000]
    q1, q2 = np.quantile(pr, [0.62, 0.93])
    points('faint', Pn[pr < q1], 0.0036, depth_emission('f', (0.40, 0.58, 1.0), 1.7))
    points('mid', Pn[(pr >= q1) & (pr < q2)], 0.0044, depth_emission('m', (0.80, 0.88, 1.0), 2.8))
    points('node', Pn[pr >= q2], 0.0062, depth_emission('n', (1.0, 0.78, 0.50), 5.5))
    # the edge of what we can see: a faint shell
    o = uv_sphere('edge', 1.0, 128, 64); m, nt, b, out = mat('edge'); nt.nodes.remove(b)
    lw = N(nt, 'ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = 0.12
    pw = N(nt, 'ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 2.2; L(nt, lw.outputs['Facing'], pw.inputs[0])
    em = N(nt, 'ShaderNodeEmission'); em.inputs['Color'].default_value = (0.35, 0.5, 1.0, 1); em.inputs['Strength'].default_value = 1.6
    tr = N(nt, 'ShaderNodeBsdfTransparent'); mx = N(nt, 'ShaderNodeMixShader')
    L(nt, pw.outputs[0], mx.inputs[0]); L(nt, tr.outputs[0], mx.inputs[1]); L(nt, em.outputs[0], mx.inputs[2]); L(nt, mx.outputs[0], out.inputs['Surface'])
    o.data.materials.append(m)
    render_raw('universe')


# ------------------------------------------------------------------ Laniakea: galaxy flow lines converging on the Great Attractor (illustration)
def laniakea():
    sc = reset(RES, RES, SPP); ortho_cam(); rng = np.random.default_rng(5)
    A = np.array([-0.20, 0.05])
    def rb(phi): return 0.97 * (1 + 0.15 * math.sin(2 * phi + 0.6) + 0.10 * math.sin(3 * phi + 2.0) + 0.05 * math.sin(5 * phi + 1.0))
    def bpt(phi): r = rb(phi); return np.array([r * math.cos(phi), 0.74 * r * math.sin(phi)])
    def clamp_in(p, k=0.975):                     # the flow lines never leave the outline (the basin they belong to)
        phi = math.atan2(p[1] / 0.74, p[0]); r = math.hypot(p[0], p[1] / 0.74); m = k * rb(phi)
        return p if r <= m else p * (m / r)
    edge = np.array([bpt(2 * math.pi * i / 400) for i in range(400)])
    ex0, ex1, ez0, ez1 = edge[:, 0].min(), edge[:, 0].max(), edge[:, 1].min(), edge[:, 1].max()
    KS = 2.0 / (ex1 - ex0)                        # the outline spans exactly 2.0 units = FILL (0.8) of the picture, centred;
    def TF(a):                                    # mirrored so the attractor sits on the far side from us
        a = np.atleast_2d(np.asarray(a, float)); return np.column_stack([-(a[:, 0] - (ex0 + ex1) / 2) * KS, (a[:, 1] - (ez0 + ez1) / 2) * KS])
    ph = rng.uniform(0, 10, 6)
    def swirl(p):
        x, z = p
        return np.array([math.sin(3.1 * z + ph[0]) + 0.6 * math.sin(5.3 * x + ph[1]), math.sin(2.7 * x + ph[2]) + 0.6 * math.sin(4.9 * z + ph[3])])
    lines = []
    starts = [bpt(2 * math.pi * k / 54 + rng.uniform(-0.03, 0.03)) * rng.uniform(0.9, 0.99) for k in range(54)]
    starts += [bpt(rng.uniform(0, 6.283)) * rng.uniform(0.35, 0.8) for _ in range(40)]
    for p in starts:
        p = np.array(p, float); pts = [p.copy()]
        for _ in range(420):
            d = A - p; dist = np.linalg.norm(d)
            if dist < 0.035: break
            v = d / dist + 0.85 * swirl(p) * min(1.0, dist / 0.5); v /= np.linalg.norm(v); p = clamp_in(p + 0.011 * v); pts.append(p.copy())
        if len(pts) > 12: lines.append(np.array(pts))
    white = emission_mat('flow', (0.9, 0.95, 1.0), 2.2)
    cu = bpy.data.curves.new('flows', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.0028; cu.bevel_resolution = 1
    for ln in lines:
        sp = cu.splines.new('POLY'); sp.points.add(len(ln) - 1)
        yy = rng.normal(0, 0.03)
        for i, (x, z) in enumerate(TF(ln)): sp.points[i].co = (x, yy, z, 1)
    o = link_obj(bpy.data.objects.new('flows', cu)); cu.materials.append(white)
    # outline (the edge of the basin of attraction)
    cu2 = bpy.data.curves.new('edge', 'CURVE'); cu2.dimensions = '3D'; cu2.bevel_depth = 0.0075; cu2.bevel_resolution = 2
    sp = cu2.splines.new('POLY'); K = 400; sp.points.add(K - 1); sp.use_cyclic_u = True
    for i, (x, z) in enumerate(TF(edge)): sp.points[i].co = (x, 0, z, 1)
    link_obj(bpy.data.objects.new('edge', cu2)); cu2.materials.append(emission_mat('edge', (1.0, 0.42, 0.08), 3.4))
    # galaxies: scattered along the flows, denser toward the attractor, plus a thin haze
    G = []
    for ln in lines:
        k = rng.integers(0, len(ln), size=int(len(ln) * 0.9)); pts = ln[k] + rng.normal(0, 0.012, (len(k), 2)); G.append(pts)
    G.append(A + rng.normal(0, 0.07, (1500, 2))); G.append(np.array([0.33, 0.20]) + rng.normal(0, 0.035, (500, 2))); G.append(np.array([-0.5, -0.25]) + rng.normal(0, 0.04, (500, 2)))
    G = np.concatenate(G)
    gphi = np.arctan2(G[:, 1] / 0.74, G[:, 0]); gr = np.hypot(G[:, 0], G[:, 1] / 0.74)
    grb = 0.97 * (1 + 0.15 * np.sin(2 * gphi + 0.6) + 0.10 * np.sin(3 * gphi + 2.0) + 0.05 * np.sin(5 * gphi + 1.0))
    G = TF(G[gr <= 0.985 * grb]); P3 = np.column_stack([G[:, 0], rng.normal(0, 0.03, len(G)), G[:, 1]])
    sel = rng.uniform(size=len(P3)) < 0.75
    points('gal', P3[sel], 0.0045, emission_mat('g', (0.55, 0.72, 1.0), 2.2)); points('gal2', P3[~sel], 0.0065, emission_mat('g2', (1.0, 0.86, 0.62), 3.5))
    render_raw('laniakea')


# ------------------------------------------------------------------ the Milky Way: barred spiral, face-on (illustration)
def milkyway():
    sc = reset(RES, RES, SPP); ortho_cam(); rng = np.random.default_rng(3)
    def rot(xy, a): c, s = math.cos(a), math.sin(a); return np.column_stack([xy[:, 0] * c - xy[:, 1] * s, xy[:, 0] * s + xy[:, 1] * c])
    bar_a = math.radians(28); warm = []; blue = []; white = []; pink = []
    warm.append(rot(np.column_stack([rng.normal(0, 0.115, 12000), rng.normal(0, 0.026, 12000)]), bar_a))      # bar
    warm.append(rng.normal(0, 0.055, (9000, 2)))                                                                 # bulge
    pitch = math.tan(math.radians(12.5))
    for k, (wgt, th0) in enumerate(((1.0, 0.0), (1.0, math.pi), (0.5, math.pi / 2), (0.5, 3 * math.pi / 2))):
        n = int(52000 * wgt); th = rng.uniform(0, 2.05 * math.pi, n) ** 1.0
        r = 0.245 * np.exp(pitch * th)
        keep = rng.uniform(size=n) < np.exp(-(r - 0.245) / 0.40)
        th, r = th[keep], r[keep]
        wdt = 0.016 + 0.045 * r
        r2 = r + rng.normal(0, 1, len(r)) * wdt; ang = th + th0 + bar_a + rng.normal(0, 0.03, len(r))
        xy = np.column_stack([r2 * np.cos(ang), r2 * np.sin(ang)]); xy = xy[np.hypot(xy[:, 0], xy[:, 1]) < 1.02]
        cut = int(len(xy) * 0.70); blue.append(xy[:cut]); white.append(xy[cut:])
        hk = rng.integers(0, len(xy), size=int(70 * wgt)); pink.append(xy[hk])
    rr = rng.gamma(2.0, 0.19, 60000); rr = rr[rr < 1.0]; aa = rng.uniform(0, 2 * math.pi, len(rr)); blue.append(np.column_stack([rr * np.cos(aa), rr * np.sin(aa)]))
    def to3(xy): return np.column_stack([xy[:, 0], rng.normal(0, 0.012, len(xy)), xy[:, 1]])
    points('blue', to3(np.concatenate(blue)), 0.0030, emission_mat('b', (0.42, 0.60, 1.0), 1.25))
    points('white', to3(np.concatenate(white)), 0.0036, emission_mat('w', (0.92, 0.95, 1.0), 2.4))
    points('warm', to3(np.concatenate(warm)), 0.0040, emission_mat('y', (1.0, 0.70, 0.30), 3.4))
    points('pink', to3(np.concatenate(pink)), 0.0085, emission_mat('p', (1.0, 0.35, 0.55), 4.5))
    render_raw('milkyway')


# ------------------------------------------------------------------ the Sun
def sun():
    sc = reset(RES, RES, SPP); ortho_cam()
    o = uv_sphere('sun', 1.0, 160, 80); m, nt, b, out = mat('sun'); nt.nodes.remove(b)
    em = N(nt, 'ShaderNodeEmission'); tc = N(nt, 'ShaderNodeTexCoord'); no = N(nt, 'ShaderNodeTexNoise')
    no.inputs['Scale'].default_value = 26; no.inputs['Detail'].default_value = 12; no.inputs['Roughness'].default_value = 0.74
    L(nt, tc.outputs['Object'], no.inputs['Vector'])
    no2 = N(nt, 'ShaderNodeTexNoise'); no2.inputs['Scale'].default_value = 3.2; no2.inputs['Detail'].default_value = 5; L(nt, tc.outputs['Object'], no2.inputs['Vector'])
    ad = N(nt, 'ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = 0.42; L(nt, no2.outputs['Fac'], ad.inputs[0]); L(nt, no.outputs['Fac'], ad.inputs[2])
    cr = N(nt, 'ShaderNodeValToRGB'); e = cr.color_ramp.elements
    e[0].position = 0.52; e[0].color = (1.0, 0.17, 0.0, 1); e[1].position = 0.90; e[1].color = (1.0, 0.82, 0.30, 1)
    L(nt, ad.outputs[0], cr.inputs['Fac'])
    lw = N(nt, 'ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = 0.35
    mx = N(nt, 'ShaderNodeMix'); mx.data_type = 'RGBA'; L(nt, lw.outputs['Facing'], mx.inputs[0])
    L(nt, cr.outputs['Color'], mx.inputs[6]); mx.inputs[7].default_value = (0.55, 0.07, 0.0, 1)
    L(nt, mx.outputs[2], em.inputs['Color']); em.inputs['Strength'].default_value = 1.7
    L(nt, em.outputs[0], out.inputs['Surface']); o.data.materials.append(m)
    render_raw('sun')


# ------------------------------------------------------------------ Earth: NASA Blue Marble texture on a sphere
def earth():
    sc = reset(RES, RES, SPP); ortho_cam()
    o = uv_sphere('earth', 1.0, 192, 96); m, nt, b, out = mat('earth')
    tx = N(nt, 'ShaderNodeTexImage'); tx.image = bpy.data.images.load(os.path.join(TEX, 'bmng.jpg')); tx.interpolation = 'Cubic'
    L(nt, tx.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = 0.62
    try: b.inputs['Specular IOR Level'].default_value = 0.25
    except Exception: pass
    o.data.materials.append(m)
    o.rotation_euler = (math.radians(-12), 0, math.radians(float(os.environ.get('EARTH_ROT', '0'))))
    a = uv_sphere('atm', 1.018, 128, 64); am, ant, ab, aout = mat('atm'); ant.nodes.remove(ab)
    lw = N(ant, 'ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = 0.2
    pw = N(ant, 'ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 2.5; L(ant, lw.outputs['Facing'], pw.inputs[0])
    em = N(ant, 'ShaderNodeEmission'); em.inputs['Color'].default_value = (0.25, 0.55, 1.0, 1); em.inputs['Strength'].default_value = 2.2
    tr = N(ant, 'ShaderNodeBsdfTransparent'); mx = N(ant, 'ShaderNodeMixShader')
    L(ant, pw.outputs[0], mx.inputs[0]); L(ant, tr.outputs[0], mx.inputs[1]); L(ant, em.outputs[0], mx.inputs[2]); L(ant, mx.outputs[0], aout.inputs['Surface'])
    a.data.materials.append(am)
    ld = bpy.data.lights.new('sun', 'SUN'); l = link_obj(bpy.data.objects.new('sun', ld)); ld.energy = 5.2; ld.angle = math.radians(2)
    l.rotation_euler = (Vector((0, 0, 0)) - Vector((-4.5, -8, 3.5))).to_track_quat('-Z', 'Y').to_euler()
    world_color((0.4, 0.5, 1.0), 0.02)
    render_raw('earth')


# ------------------------------------------------------------------ a person (1.7 m): simple sculpted figure (illustration)
def person():
    sc = reset(RES, RES, SPP); ortho_cam()
    bm = bmesh.new()
    def ell(c, r):
        bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=16, radius=1.0, matrix=Matrix.Translation(c) @ Matrix.Diagonal((r[0], r[1], r[2], 1)))
    def cap(p0, p1, r0, r1=None):
        r1 = r1 or r0; p0 = Vector(p0); p1 = Vector(p1); d = p1 - p0
        mtx = Matrix.Translation((p0 + p1) / 2) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=20, radius1=r0, radius2=r1, depth=d.length, matrix=mtx)
        ell(p0, (r0, r0, r0)); ell(p1, (r1, r1, r1))
    ell((0, 0, 0.872), (0.113, 0.124, 0.128)); cap((0, 0, 0.69), (0, 0, 0.775), 0.058)
    ell((0, 0, 0.50), (0.198, 0.112, 0.205)); ell((0, 0, 0.29), (0.158, 0.100, 0.165)); ell((0, 0, 0.10), (0.176, 0.108, 0.118))
    for s in (-1, 1):
        ell((s * 0.240, 0, 0.630), (0.084, 0.076, 0.076)); cap((0, 0, 0.705), (s * 0.20, 0, 0.66), 0.05, 0.062)
        cap((s * 0.245, 0, 0.615), (s * 0.300, 0, 0.335), 0.058, 0.047); cap((s * 0.300, 0, 0.335), (s * 0.338, -0.02, 0.075), 0.045, 0.034)
        ell((s * 0.348, -0.025, -0.012), (0.034, 0.030, 0.072))
        cap((s * 0.098, 0, 0.05), (s * 0.108, 0, -0.44), 0.093, 0.062); cap((s * 0.108, 0, -0.44), (s * 0.106, 0.01, -0.905), 0.058, 0.040)
        ell((s * 0.108, -0.065, -0.962), (0.050, 0.118, 0.038))
    o = mesh_obj('person', bm, smooth=True)
    rm = o.modifiers.new('rm', 'REMESH'); rm.mode = 'VOXEL'; rm.voxel_size = 0.011; rm.use_smooth_shade = True
    sm = o.modifiers.new('sm', 'SMOOTH'); sm.factor = 0.8; sm.iterations = 8
    m, nt, b, out = mat('clay'); b.inputs['Base Color'].default_value = (1.0, 0.66, 0.22, 1); b.inputs['Roughness'].default_value = 0.42
    b.inputs['Metallic'].default_value = 0.25
    o.data.materials.append(m)
    studio(key=1100, rim=700, fill=260, amb=0.10)
    render_raw('person')


# ------------------------------------------------------------------ a red blood cell (biconcave disc, Evans & Fung profile)
def rbc():
    sc = reset(RES, RES, SPP); ortho_cam()
    bm = bmesh.new(); R = 1.0; rings = 56; segs = 144; top = []; bot = []
    for i in range(rings + 1):
        r = R * i / rings; x = r / R
        h = 0.5 * math.sqrt(max(0.0, 1 - x * x)) * (0.0518 + 2.0026 * x * x - 4.491 * x ** 4) / 0.95 * 1.25
        rt = []; rb_ = []
        for j in range(segs):
            t = 2 * math.pi * j / segs
            rt.append(bm.verts.new((r * math.cos(t), r * math.sin(t), max(h, 0.012)))); rb_.append(bm.verts.new((r * math.cos(t), r * math.sin(t), -max(h, 0.012))))
        top.append(rt); bot.append(rb_)
    for rows, flip in ((top, False), (bot, True)):
        for i in range(rings):
            for j in range(segs):
                q = [rows[i][j], rows[i][(j + 1) % segs], rows[i + 1][(j + 1) % segs], rows[i + 1][j]]
                try: bm.faces.new(q[::-1] if flip else q)
                except ValueError: pass
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    o = mesh_obj('rbc', bm, smooth=True); o.rotation_euler = (math.radians(52), 0, math.radians(12))
    m, nt, b, out = mat('rbc'); b.inputs['Base Color'].default_value = (0.62, 0.02, 0.03, 1); b.inputs['Roughness'].default_value = 0.32
    b.inputs['Subsurface Weight'].default_value = 0.6; b.inputs['Subsurface Radius'].default_value = (0.6, 0.1, 0.1)
    o.data.materials.append(m)
    studio(key=1000, rim=500, fill=300, amb=0.08)
    render_raw('rbc')


# ------------------------------------------------------------------ a flu virus (sphere with spike proteins; illustration)
def virus():
    sc = reset(RES, RES, SPP); ortho_cam()
    o = uv_sphere('vir', 0.78, 96, 48); m, nt, b, out = mat('vir'); b.inputs['Base Color'].default_value = (0.50, 0.24, 0.72, 1); b.inputs['Roughness'].default_value = 0.5
    tc = N(nt, 'ShaderNodeTexCoord'); no = N(nt, 'ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 14; L(nt, tc.outputs['Object'], no.inputs['Vector'])
    bp = N(nt, 'ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.5; L(nt, no.outputs['Fac'], bp.inputs['Height']); L(nt, bp.outputs['Normal'], b.inputs['Normal'])
    o.data.materials.append(m)
    bm = bmesh.new(); rnd = random.Random(3); n = 280; ga = math.pi * (3 - math.sqrt(5))
    for i in range(n):
        y = 1 - 2 * (i + 0.5) / n; rr = math.sqrt(1 - y * y); th = ga * i
        d = Vector((rr * math.cos(th), y, rr * math.sin(th))); Ln = 0.2 + rnd.uniform(-0.015, 0.015)
        q = d.to_track_quat('Z', 'Y').to_matrix().to_4x4()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=8, radius1=0.020, radius2=0.015, depth=Ln, matrix=Matrix.Translation(d * (0.78 + Ln / 2)) @ q)
        hr = 0.046 if i % 7 else 0.062
        bmesh.ops.create_uvsphere(bm, u_segments=10, v_segments=6, radius=hr, matrix=Matrix.Translation(d * (0.78 + Ln)))
    sp = mesh_obj('spikes', bm, smooth=True)
    sm, snt, sb, sout = mat('spike'); sb.inputs['Base Color'].default_value = (1.0, 0.52, 0.14, 1); sb.inputs['Roughness'].default_value = 0.4
    sp.data.materials.append(sm)
    studio(key=1000, rim=600, fill=320, amb=0.08)
    render_raw('virus')


# ------------------------------------------------------------------ DNA double helix: 2 nm wide, 3.4 nm per turn (the helix width spans 0.30 of the image)
def dna():
    sc = reset(RES, RES, SPP); ortho_cam()
    U = 0.375            # Blender units per nanometre  (2 nm -> 0.75 units = 0.30 of the 2.5-unit image)
    rc, rt = 0.78 * U, 0.22 * U; rise = 0.34 * U; turn = 2 * math.pi / 10.5; off = 2 * math.pi * 1.2 / 3.4
    nbp = 34; z0 = -rise * (nbp - 1) / 2
    bone = mat('bone'); bone[2].inputs['Base Color'].default_value = (0.55, 0.72, 1.0, 1); bone[2].inputs['Roughness'].default_value = 0.3; bone[2].inputs['Metallic'].default_value = 0.2
    cols = {'A': (1.0, 0.25, 0.25), 'T': (1.0, 0.8, 0.2), 'G': (0.2, 0.9, 0.45), 'C': (0.25, 0.55, 1.0)}
    cm = {}
    for k, c in cols.items():
        mm = mat('b' + k); mm[2].inputs['Base Color'].default_value = c + (1,); mm[2].inputs['Roughness'].default_value = 0.35
        mm[2].inputs['Emission Color'].default_value = c + (1,); mm[2].inputs['Emission Strength'].default_value = 0.35; cm[k] = mm[0]
    for s in (0, 1):
        cu = bpy.data.curves.new(f'strand{s}', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = rt; cu.bevel_resolution = 6; cu.use_fill_caps = True
        sp = cu.splines.new('NURBS'); K = nbp * 6; sp.points.add(K - 1); sp.use_endpoint_u = True; sp.order_u = 4; sp.resolution_u = 6
        for i in range(K):
            t = i / 6.0; a = t * turn + s * off
            sp.points[i].co = (rc * math.cos(a), rc * math.sin(a), z0 + t * rise, 1)
        link_obj(bpy.data.objects.new(f'strand{s}', cu)); cu.materials.append(bone[0])
    rnd = random.Random(7); bms = {k: bmesh.new() for k in cols}
    for i in range(nbp):
        a = i * turn; z = z0 + i * rise
        p0 = Vector((rc * math.cos(a), rc * math.sin(a), z)); p1 = Vector((rc * math.cos(a + off), rc * math.sin(a + off), z)); mid = (p0 + p1) / 2
        pair = rnd.choice([('A', 'T'), ('T', 'A'), ('G', 'C'), ('C', 'G')])
        for (q0, q1, k) in ((p0, mid, pair[0]), (mid, p1, pair[1])):
            d = q1 - q0
            bmesh.ops.create_cone(bms[k], cap_ends=True, segments=14, radius1=0.115 * U, radius2=0.115 * U, depth=d.length,
                                  matrix=Matrix.Translation((q0 + q1) / 2) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4())
    for k, bmk in bms.items():
        o = mesh_obj('base' + k, bmk, smooth=True, sharp_angle=40); o.data.materials.append(cm[k])
    studio(key=1100, rim=650, fill=320, amb=0.10)
    render_raw('dna')


# ------------------------------------------------------------------ hydrogen atom: 45,000 dots drawn from the real 1s electron probability
def atom():
    sc = reset(RES, RES, SPP); ortho_cam(); rng = np.random.default_rng(1)
    a0 = 0.375           # Bohr radius in Blender units: the Bohr diameter (0.106 nm) spans 0.30 of the image
    n = 45000; r = rng.gamma(3.0, a0 / 2, n); d = rng.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]
    Pn = d * r[:, None]; Pn = Pn[r < 1.22]
    points('cloud', Pn, 0.0050, emission_mat('e', (0.30, 0.80, 1.0), 2.3))
    render_raw('atom')


# ------------------------------------------------------------------ proton: three quarks in a glowing cloud (illustration; quarks have no measured size)
def proton():
    sc = reset(RES, RES, SPP); ortho_cam()
    cl = uv_sphere('cloud', 1.0, 128, 64); m, nt, b, out = mat('cloud'); nt.nodes.remove(b)
    em = N(nt, 'ShaderNodeEmission'); em.inputs['Color'].default_value = (1.0, 0.36, 0.08, 1); em.inputs['Strength'].default_value = 1.3
    lw = N(nt, 'ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = 0.6
    inv = N(nt, 'ShaderNodeMath'); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1.0; L(nt, lw.outputs['Facing'], inv.inputs[1])
    pw = N(nt, 'ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 1.6; L(nt, inv.outputs[0], pw.inputs[0])
    sc_ = N(nt, 'ShaderNodeMath'); sc_.operation = 'MULTIPLY'; sc_.inputs[1].default_value = 0.38; L(nt, pw.outputs[0], sc_.inputs[0])
    tr = N(nt, 'ShaderNodeBsdfTransparent'); mx = N(nt, 'ShaderNodeMixShader')
    L(nt, sc_.outputs[0], mx.inputs[0]); L(nt, tr.outputs[0], mx.inputs[1]); L(nt, em.outputs[0], mx.inputs[2]); L(nt, mx.outputs[0], out.inputs['Surface'])
    cl.data.materials.append(m)
    for (x, z, col) in ((-0.33, -0.21, (1, 0.12, 0.12)), (0.34, -0.19, (0.12, 1, 0.3)), (0.0, 0.37, (0.2, 0.42, 1))):
        q = uv_sphere('q', 0.17, 48, 24, loc=(x, -0.2, z)); qm, qnt, qb, qo = mat('q'); qb.inputs['Base Color'].default_value = col + (1,)
        qb.inputs['Emission Color'].default_value = col + (1,); qb.inputs['Emission Strength'].default_value = 0.9; qb.inputs['Roughness'].default_value = 0.3
        q.data.materials.append(qm)
    # gluon 'springs' between the quarks
    cu = bpy.data.curves.new('gl', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.014; cu.bevel_resolution = 3
    pts = [Vector((-0.33, -0.2, -0.21)), Vector((0.34, -0.2, -0.19)), Vector((0.0, -0.2, 0.37))]
    for a_, b_ in ((0, 1), (1, 2), (2, 0)):
        p0, p1 = pts[a_], pts[b_]; d = p1 - p0; n1 = d.cross(Vector((0, 1, 0))).normalized(); n2 = Vector((0, 1, 0))
        sp = cu.splines.new('NURBS'); K = 90; sp.points.add(K - 1); sp.use_endpoint_u = True
        for i in range(K):
            t = i / (K - 1); w = 0.045 * math.sin(math.pi * t) ** 0.5
            c = p0 + d * (0.17 / d.length + t * (1 - 0.34 / d.length)) + n1 * (w * math.cos(t * 40)) + n2 * (w * math.sin(t * 40))
            sp.points[i].co = (c.x, c.y, c.z, 1)
    link_obj(bpy.data.objects.new('gl', cu)); cu.materials.append(emission_mat('gl', (1.0, 0.9, 0.6), 2.5))
    light('AREA', (-3, -4, 4), 420, 4)
    render_raw('proton')


if NAME == 'omniverse': bubble_field('omniverse', 230, 0.36, (3, 8), PAL_OMNI, 7, ((0.004, 0.002, 0.016), (0.07, 0.022, 0.13)))
elif NAME == 'foam': bubble_field('foam', 900, 0.085, (0, 0), [(0.62, 0.42, 1.0), (0.85, 0.75, 1.0), (0.45, 0.5, 1.0)], 21, ((0.012, 0.004, 0.035), (0.10, 0.03, 0.20)), ortho=True, depth=(-1.5, 2.5))
else: globals()[NAME]()
print('DONE', NAME, flush=True)
