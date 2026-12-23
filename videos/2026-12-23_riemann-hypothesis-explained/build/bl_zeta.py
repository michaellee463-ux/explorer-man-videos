"""Blender (bpy, Cycles CPU): the zeta landscape. The surface is real data: height = HS * log(1 + |zeta(sigma + i t)|) on the grid from zeta_data.py
(height is a compressed, logarithmic scale of |zeta|; the positions of the zeros and of the line sigma = 1/2 are exact).
  python3 bl_zeta.py tex                 -> assets-free texture /tmp/em_work/data/zeta_tex.png
  python3 bl_zeta.py still NAME RX RY SPP -> /tmp/em_work/raw/NAME.npy (linear RGBA) for the named camera
  python3 bl_zeta.py fly A B RX RY SPP    -> frames A..B-1 of the fly-over -> /tmp/em_work/fly/f_XXXX.npy
Scene units: X = sigma, Y = KY * t, Z = height."""
import sys, os, math, json
import numpy as np
D = '/tmp/em_work/data'; RAWD = '/tmp/em_work/raw'; FLY = '/tmp/em_work/fly'
for d in (RAWD, FLY): os.makedirs(d, exist_ok=True)
KY = 0.42; HS = 0.85; HP = 0.7; HMAX = 9.0
S0, S1, T0_, T1 = -2.0, 4.0, 4.0, 60.0          # the part of the grid that is drawn
NFLY = 510                                    # fly-over frames (17 s at 30 fps)

def height(absz): return np.minimum(HS * np.log1p(absz) ** HP, HMAX)      # compressed (logarithmic) height scale; zero stays exactly zero

def load_grid(step_t=2):
    z = np.load(f'{D}/zgrid.npz'); k = (z['sig'] >= S0 - 1e-9) & (z['sig'] <= S1 + 1e-9); kt = z['t'] >= T0_ - 1e-9; sig = z['sig'][k]; t = z['t'][kt][::step_t]; a = z['absz'][kt][::step_t][:, k]
    a = np.nan_to_num(a, nan=1e9, posinf=1e9)
    return sig, t, height(a)

def make_tex():
    from PIL import Image
    from scipy.ndimage import zoom, gaussian_filter
    z = np.load(f'{D}/zgrid.npz'); k = (z['sig'] >= S0 - 1e-9) & (z['sig'] <= S1 + 1e-9); a = np.nan_to_num(z['absz'][z['t'] >= T0_ - 1e-9][:, k], nan=1e9, posinf=1e9); h = height(a)       # (t, sigma), row 0 = lowest t
    TW = 1152; TH = int(round(TW * (T1 - T0_) * KY / (S1 - S0)))                                           # texture pixels: square in scene units
    hh = zoom(h, (TH / h.shape[0], TW / h.shape[1]), order=1)
    sg = np.linspace(S0, S1, TW)[None, :]; tt = np.linspace(T0_, T1, TH)[:, None]
    u = np.clip(hh / 3.4, 0, 1)
    stops = np.array([[0.0, 2, 3, 20], [0.12, 6, 16, 70], [0.3, 12, 50, 140], [0.6, 26, 110, 200], [1.0, 90, 200, 245]], float)
    col = np.stack([np.interp(u, stops[:, 0], stops[:, k]) for k in (1, 2, 3)], -1) / 255.0
    # contour lines of the (log) height
    lv = hh / 0.22; fr = np.abs(lv - np.round(lv)); gy, gx = np.gradient(lv); gw = np.hypot(gx, gy) + 1e-6
    con = np.clip(1.0 - fr / (gw * 1.1), 0, 1) * np.clip(1.4 - gw * 0.9, 0, 1)
    col += con[..., None] * np.array([0.07, 0.17, 0.27])
    # grid: sigma every 1, t every 5
    def line(dist, w): return np.exp(-(dist / w) ** 2)
    gs = line(np.abs(sg - np.round(sg)), 0.016) * np.ones_like(tt); gt = line(np.abs(tt / 5 - np.round(tt / 5)) * 5 * KY, 0.016) * np.ones_like(sg)
    col += np.maximum(gs, gt)[..., None] * np.array([0.06, 0.12, 0.2])
    # baked light (the render is emission-only, so frames are fast and noise-free): Lambert shading from the height field's own normals
    px = (S1 - S0) / TW; dzy, dzx = np.gradient(gaussian_filter(hh, 1.0), px); nrm = np.sqrt(dzx ** 2 + dzy ** 2 + 1.0)
    lx, ly, lz = np.array([0.55, -0.45, 0.70]) / np.linalg.norm([0.55, -0.45, 0.70])
    dif = np.clip((-dzx * lx - dzy * ly + lz) / nrm, 0, 1); rim = np.clip(1.0 - 1.0 / nrm, 0, 1)
    col = col * (0.30 + 1.15 * dif ** 1.3)[..., None] + rim[..., None] ** 2 * np.array([0.02, 0.06, 0.12])
    emis = np.zeros_like(col)
    # critical strip edges (sigma = 0 and 1), dashed, and the critical line sigma = 1/2 (gold)
    dash = (np.mod(tt * KY / 0.5, 1.0) < 0.55).astype(float)
    for s0 in (0.0, 1.0): emis += (line(np.abs(sg - s0), 0.02) * dash)[..., None] * np.array([0.45, 0.6, 0.9]) * 0.9
    cl = line(np.abs(sg - 0.5), 0.03) * np.ones_like(tt); emis += cl[..., None] * np.array([1.0, 0.72, 0.2]) * 2.2
    emis += (line(np.abs(sg - 0.5), 0.13) * np.ones_like(tt))[..., None] * np.array([1.0, 0.6, 0.15]) * 0.22
    zeros = np.load(f'{D}/zeros.npy'); zeros = zeros[zeros < T1]
    for g in zeros:
        r = np.hypot(sg - 0.5, (tt - g) * KY)
        emis += (np.exp(-(r / 0.06) ** 2) * 5.0 + np.exp(-(r / 0.22) ** 2) * 0.55)[..., None] * np.array([1.0, 0.8, 0.35])
        ringd = np.abs(r - 0.30); emis += (np.exp(-(ringd / 0.014) ** 2) * 0.8)[..., None] * np.array([1.0, 0.85, 0.5])
    np.save(f'{D}/zeta_tex_col.npy', np.clip(col, 0, 4).astype(np.float32)); np.save(f'{D}/zeta_tex_emis.npy', emis.astype(np.float32))        # row 0 = lowest t = v 0
    Image.fromarray((np.clip(col + emis * 0.3, 0, 1)[::-1] * 255).astype(np.uint8)).save(f'{D}/zeta_tex_preview.jpg', quality=85)
    print('texture', TW, TH)

def build(rx, ry, spp):
    import bpy, bmesh
    from mathutils import Vector
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import bl_common as C
    sc = C.reset(rx, ry, spp, transparent=False, bounces=2)
    sc.cycles.use_denoising = False
    sc.cycles.diffuse_bounces = 1; sc.cycles.glossy_bounces = 1; sc.cycles.caustics_reflective = False; sc.cycles.caustics_refractive = False
    sc.render.threads_mode = 'FIXED'; sc.render.threads = int(os.environ.get('BL_THREADS', '4'))
    C.world_color((0.004, 0.006, 0.02), 1.0)
    sig, t, h = load_grid(2)
    ns, nt = len(sig), len(t)
    X, Y = np.meshgrid(sig, t * KY, indexing='xy')
    verts = np.stack([X.ravel(), Y.ravel(), h.ravel()], 1)
    idx = np.arange(ns * nt).reshape(nt, ns)
    faces = np.stack([idx[:-1, :-1].ravel(), idx[:-1, 1:].ravel(), idx[1:, 1:].ravel(), idx[1:, :-1].ravel()], 1)
    me = bpy.data.meshes.new('zeta'); me.vertices.add(len(verts)); me.loops.add(faces.size); me.polygons.add(len(faces))
    me.vertices.foreach_set('co', verts.ravel().astype(np.float32))
    me.polygons.foreach_set('loop_start', np.arange(0, faces.size, 4, dtype=np.int32)); me.polygons.foreach_set('loop_total', np.full(len(faces), 4, np.int32))
    me.loops.foreach_set('vertex_index', faces.ravel().astype(np.int32)); me.update(); me.validate()
    me.polygons.foreach_set('use_smooth', np.ones(len(faces), bool))
    uvl = me.uv_layers.new(name='uv'); U = (X.ravel() - S0) / (S1 - S0); V = (Y.ravel() / KY - T0_) / (T1 - T0_)
    uv = np.stack([U[faces.ravel()], V[faces.ravel()]], 1).astype(np.float32); uvl.data.foreach_set('uv', uv.ravel())
    ob = C.link_obj(bpy.data.objects.new('zeta', me))
    def img(name, arr):
        hh, ww = arr.shape[:2]; im = bpy.data.images.new(name, ww, hh, alpha=False, float_buffer=True)
        im.colorspace_settings.name = 'Non-Color'
        px = np.ones((hh, ww, 4), np.float32); px[..., :3] = arr; im.pixels.foreach_set(px.ravel()); im.pack(); return im
    col = np.load(f'{D}/zeta_tex_col.npy'); emis = np.load(f'{D}/zeta_tex_emis.npy')
    m, ntree, bsdf, out = C.mat('zmat'); ntree.nodes.remove(bsdf)
    tc = C.N(ntree, 'ShaderNodeTexImage'); tc.image = img('col', col * 0.5 + emis); tc.interpolation = 'Cubic'
    em = C.N(ntree, 'ShaderNodeEmission'); em.inputs['Strength'].default_value = 1.0
    C.L(ntree, tc.outputs['Color'], em.inputs['Color']); C.L(ntree, em.outputs[0], out.inputs['Surface'])
    me.materials.append(m)
    # gold beams + orbs at the zeros
    zeros = np.load(f'{D}/zeros.npy'); zeros = zeros[zeros < T1]
    gold = C.emission_mat('gold', (1.0, 0.72, 0.22), 7.0); orbm = C.emission_mat('orb', (1.0, 0.86, 0.5), 14.0)
    for g in zeros:
        bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=16, radius1=0.02, radius2=0.004, depth=2.4)
        o = C.mesh_obj('beam', bm); o.location = (0.5, g * KY, 1.2); o.data.materials.append(gold)
        s = C.uv_sphere('orb', 0.06, 24, 12, loc=(0.5, g * KY, 0.03)); s.data.materials.append(orbm)
    cam = bpy.data.cameras.new('cam'); co = C.link_obj(bpy.data.objects.new('cam', cam)); sc.camera = co
    cam.clip_start = 0.05; cam.clip_end = 300; cam.sensor_width = 36
    return sc, co, cam

def aim(co, loc, target):
    from mathutils import Vector
    co.location = Vector(loc); d = Vector(target) - Vector(loc); co.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()

CAMS = {   # name: (location (sigma, t, z), target (sigma, t, z), lens mm)
    'hero': ((3.1, 0.5, 2.5), (0.25, 27.0, 0.0), 30),
    'thumb': ((2.6, 6.0, 1.9), (0.2, 27.0, 0.3), 28),
    'top': ((0.5, 30.0, 40.0), (0.5, 30.0001, 0.0), 50),
}
def fly_cam(f):
    u = f / (NFLY - 1); e = u * u * (3 - 2 * u)
    t = 1.0 + 26.0 * (0.25 * u + 0.75 * e)
    loc = (3.0 - 0.9 * e, t, 2.4 - 0.5 * e); tgt = (0.4, t + 19.0, 0.1)
    return loc, tgt, 26

def render_npy(sc, path):
    import bpy
    exr = path[:-4] + '.exr'; sc.render.filepath = exr; bpy.ops.render.render(write_still=True)
    im = bpy.data.images.load(exr); w, h = im.size; a = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(a)
    a = a.reshape(h, w, 4)[::-1]; np.save(path, a[..., :3].astype(np.float16)); bpy.data.images.remove(im); os.remove(exr)

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'tex': make_tex()
    elif mode == 'still':
        name, rx, ry, spp = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
        sc, co, cam = build(rx, ry, spp); loc, tgt, lens = CAMS[name]; cam.lens = lens
        aim(co, (loc[0], loc[1] * KY, loc[2]), (tgt[0], tgt[1] * KY, tgt[2])); render_npy(sc, f'{RAWD}/{name}.npy')
        import bpy
        from bpy_extras.object_utils import world_to_camera_view
        from mathutils import Vector
        zeros = np.load(f'{D}/zeros.npy'); zeros = zeros[zeros < T1]; bpy.context.view_layer.update()
        def proj(z): return [[p[0] * rx, (1 - p[1]) * ry, p[2]] for p in (world_to_camera_view(sc, co, Vector((0.5, g * KY, z))) for g in zeros)]
        json.dump(dict(zeros=[float(g) for g in zeros], base=proj(0.0), top=proj(2.4), size=[rx, ry]), open(f'{RAWD}/{name}.json', 'w'))
        print('rendered', name)
    elif mode == 'fly':
        a, b, rx, ry, spp = [int(x) for x in sys.argv[2:7]]
        sc, co, cam = build(rx, ry, spp)
        import bpy
        from bpy_extras.object_utils import world_to_camera_view
        from mathutils import Vector
        zeros = np.load(f'{D}/zeros.npy'); zeros = zeros[zeros < T1]; track = {}
        for f in range(a, b):
            out = f'{FLY}/f_{f:04d}.npy'
            loc, tgt, lens = fly_cam(f); cam.lens = lens
            aim(co, (loc[0], loc[1] * KY, loc[2]), (tgt[0], tgt[1] * KY, tgt[2])); bpy.context.view_layer.update()
            track[f] = [[round(v, 4) for v in world_to_camera_view(sc, co, Vector((0.5, g * KY, 2.4)))] for g in zeros]
            if not os.path.exists(out): render_npy(sc, out)
        json.dump(track, open(f'{FLY}/track_{a:04d}.json', 'w'))
        print('fly done', a, b)
