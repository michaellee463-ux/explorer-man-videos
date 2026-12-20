"""Blender (bpy, Cycles CPU, headless) render of every frame -> scene-linear float16 .npy in /tmp/em3b/lin/ (+ star screen positions).
  python3 bl_render.py A B [N K]    frames A..B-1 (skips frames already rendered); with N K only frames f with f % N == K (parallel workers)
  python3 bl_render.py -f 0,150     only these frames (overwrites)
Everything that moves is placed from the simulation arrays (simdata.py); nothing is key-framed by hand."""
import bpy, numpy as np, sys, os, math, json, time
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tl import *
import simdata as SD
M_PY = SD.M_PY
OUT = '/tmp/em3b/lin'; os.makedirs(OUT, exist_ok=True)
SPP = int(os.environ.get('SPP', '6'))
COL = np.array([[1.0, 0.27, 0.06], [1.0, 0.74, 0.20], [0.22, 0.50, 1.0]], np.float32)      # star 0 (lightest) orange, 1 gold, 2 (heaviest) blue
RBASE = np.array([0.145, 0.172, 0.200])                                                      # star radii at scene scale 1 (not to scale: the maths uses points)
NP = 1100; NS = 6                                                                             # trail: points per star, sides of the tube
NCOPY = 1000; KS = 14                                                                         # ensemble: copies, streak samples per copy

def setup():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SPP
    sc.cycles.use_denoising = False; sc.cycles.max_bounces = 0; sc.cycles.transparent_max_bounces = 4096; sc.cycles.use_adaptive_sampling = False
    sc.cycles.pixel_filter_type = 'BLACKMAN_HARRIS'; sc.cycles.filter_width = 1.6
    sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = W, H, 100
    sc.render.image_settings.file_format = 'OPEN_EXR'; sc.render.image_settings.color_mode = 'RGB'; sc.render.image_settings.color_depth = '16'
    sc.render.image_settings.exr_codec = 'NONE'
    sc.render.threads_mode = 'FIXED'; sc.render.threads = int(os.environ.get('THREADS', '1')); sc.render.use_persistent_data = False
    wd = bpy.data.worlds.new('w'); sc.world = wd; wd.use_nodes = True; wd.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.0
    return sc

def clear_nodes(m):
    m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes):
        if n.type != 'OUTPUT_MATERIAL': nt.nodes.remove(n)
    return nt, [n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'][0]

def mat_emit(name, col, strength):
    m = bpy.data.materials.new(name); nt, out = clear_nodes(m)
    em = nt.nodes.new('ShaderNodeEmission'); em.inputs['Strength'].default_value = strength; em.inputs['Color'].default_value = (*col, 1)
    nt.links.new(em.outputs[0], out.inputs['Surface']); return m

def mat_attr(name, additive=False):
    """emission taken from the per-vertex attribute 'col' (already scaled by brightness); additive = light adds up, never hides what is behind"""
    m = bpy.data.materials.new(name); nt, out = clear_nodes(m)
    at = nt.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'col'; at.attribute_type = 'GEOMETRY'
    em = nt.nodes.new('ShaderNodeEmission'); em.inputs['Strength'].default_value = 1.0; nt.links.new(at.outputs['Color'], em.inputs['Color'])
    if additive:
        tr = nt.nodes.new('ShaderNodeBsdfTransparent'); add = nt.nodes.new('ShaderNodeAddShader')
        nt.links.new(em.outputs[0], add.inputs[0]); nt.links.new(tr.outputs[0], add.inputs[1]); nt.links.new(add.outputs[0], out.inputs['Surface'])
    else: nt.links.new(em.outputs[0], out.inputs['Surface'])
    return m

def new_mesh_obj(name, nverts, faces, mat, with_col=True):
    me = bpy.data.meshes.new(name); me.from_pydata([(0, 0, 0)] * nverts, [], faces); me.update()
    if with_col: me.attributes.new('col', 'FLOAT_COLOR', 'POINT')
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob); me.materials.append(mat)
    for p in me.polygons: p.use_smooth = True
    return ob

def tube_faces(npts, ns):
    f = []
    for i in range(npts - 1):
        for k in range(ns):
            a = i * ns + k; b = i * ns + (k + 1) % ns; f.append((a, b, b + ns, a + ns))
    return f

def tube_verts(c2, rad, z=0.0):
    """rings of NS vertices round a flat (z = const) polyline c2 (n,2) with per-point radius"""
    n = len(c2); d = np.gradient(c2, axis=0); ln = np.linalg.norm(d, axis=1, keepdims=True); ln[ln < 1e-12] = 1.0; t = d / ln
    nx, ny = -t[:, 1], t[:, 0]; ph = np.arange(NS) * 2 * np.pi / NS
    x = c2[:, 0, None] + rad[:, None] * np.cos(ph)[None] * nx[:, None]; y = c2[:, 1, None] + rad[:, None] * np.cos(ph)[None] * ny[:, None]
    zz = z + rad[:, None] * np.sin(ph)[None] * np.ones((n, 1))
    return np.stack([x, y, zz], -1).reshape(-1, 3).astype(np.float32)

def set_mesh(ob, co, col=None):
    me = ob.data; me.vertices.foreach_set('co', np.ascontiguousarray(co, np.float32).ravel())
    if col is not None:
        rgba = np.concatenate([col, np.ones((len(col), 1), np.float32)], 1).astype(np.float32); me.attributes['col'].data.foreach_set('color', rgba.ravel())
    me.update()

def points_obj(name, n, mat):
    me = bpy.data.meshes.new(name); me.vertices.add(n); me.attributes.new('rad', 'FLOAT', 'POINT'); me.attributes.new('col', 'FLOAT_COLOR', 'POINT'); me.update()
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob)
    ng = bpy.data.node_groups.new(name + '_gn', 'GeometryNodeTree')
    ng.interface.new_socket(name='Geometry', in_out='INPUT', socket_type='NodeSocketGeometry'); ng.interface.new_socket(name='Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
    gi = ng.nodes.new('NodeGroupInput'); go = ng.nodes.new('NodeGroupOutput')
    mp = ng.nodes.new('GeometryNodeMeshToPoints'); na = ng.nodes.new('GeometryNodeInputNamedAttribute'); na.data_type = 'FLOAT'; na.inputs['Name'].default_value = 'rad'
    sm = ng.nodes.new('GeometryNodeSetMaterial'); sm.inputs['Material'].default_value = mat
    ng.links.new(gi.outputs[0], mp.inputs['Mesh']); ng.links.new(na.outputs['Attribute'], mp.inputs['Radius']); ng.links.new(mp.outputs['Points'], sm.inputs['Geometry']); ng.links.new(sm.outputs['Geometry'], go.inputs[0])
    md = ob.modifiers.new('gn', 'NODES'); md.node_group = ng; return ob

def set_points(ob, co, rad, col):
    me = ob.data; me.vertices.foreach_set('co', np.ascontiguousarray(co, np.float32).ravel()); me.attributes['rad'].data.foreach_set('value', np.ascontiguousarray(rad, np.float32))
    rgba = np.concatenate([col, np.ones((len(col), 1), np.float32)], 1).astype(np.float32); me.attributes['col'].data.foreach_set('color', rgba.ravel()); me.update()

class Rig:
    def __init__(self):
        self.sc = setup(); sc = self.sc
        self.stars = []
        for i in range(3):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0, segments=48, ring_count=24); o = bpy.context.object; bpy.ops.object.shade_smooth()
            o.data.materials.append(mat_emit(f'star{i}', COL[i], 22.0)); self.stars.append(o)
        tm = mat_attr('trail'); self.trails = [new_mesh_obj(f'trail{i}', NP * NS, tube_faces(NP, NS), tm) for i in range(3)]
        self.forces = [new_mesh_obj(f'force{i}', 2 * NS, tube_faces(2, NS), tm) for i in range(3)]
        # grid: glowing ribbons lying on the (dented) sheet, NL lines each way, NSMP samples along each line
        # (the faint background stars are added by the compositor from the same camera, see comp.py)
        self.NL = 61; self.NSMP = 241; nl, ns = self.NL, self.NSMP
        faces = []
        for line in range(2 * nl):
            base = line * ns * 2
            for k in range(ns - 1): a0 = base + 2 * k; faces.append((a0, a0 + 1, a0 + 3, a0 + 2))
        self.grid = new_mesh_obj('grid', 2 * nl * ns * 2, faces, tm)
        for p in self.grid.data.polygons: p.use_smooth = False
        # ensemble clouds
        am = mat_attr('cloud', additive=True); self.clouds = [points_obj(f'cloud{i}', NCOPY * (KS + 1), am) for i in range(3)]
        cam = bpy.data.cameras.new('c'); self.cam = bpy.data.objects.new('c', cam); sc.collection.objects.link(self.cam); sc.camera = self.cam
        cam.lens = 50; cam.sensor_fit = 'VERTICAL'; cam.sensor_height = 36; cam.clip_start = 0.05; cam.clip_end = 5000; cam.shift_y = CAM_SHIFT
        self.sub = np.arange(0, NCOPY, 16)                                                     # copies used for the averaged wells

    def hide(self, ob, flag): ob.hide_render = bool(flag)

    def set_grid(self, s, pos_list, masses, gain, world_fixed=False):
        """grid lines on the sheet z = -0.35 s - A * sum m / sqrt(d^2 + eps^2) (softened potential, scaled for display; averaged over the
        given position sets). Static scenes: cell 0.5 s. Ensemble scene: the grid is fixed in space; while the camera pulls back every
        second line fades out, so the zoom reads as a zoom."""
        nl, ns = self.NL, self.NSMP; ext = 7.5 * s; eps = 0.30 * s; A = 1.15 * s * eps / masses.max()
        n = np.arange(nl) - nl // 2
        if world_fixed:
            S0 = 3.3 / 3.5; q = math.log2(max(s / S0, 1.0)); k = math.floor(q); fr = q - k; cell = 0.5 * S0 * 2 ** k
            lines = n * cell; la = np.where(n % 2 == 0, 1.0, 1.0 - ease(fr))
        else:
            cell = 0.5 * s; lines = (n + 0.5) * cell; la = np.ones(nl)
        t = np.linspace(-ext, ext, ns)
        # centres of all samples: first nl lines run along x (y = const), the next nl along y (x = const)
        cx = np.concatenate([np.tile(t, (nl, 1)), np.repeat(lines[:, None], ns, 1)]); cy = np.concatenate([np.repeat(lines[:, None], ns, 1), np.tile(t, (nl, 1))])
        pot = np.zeros_like(cx)
        for pos in pos_list:
            for (px, py), m in zip(pos, masses):
                if np.isfinite(px): pot += m / np.sqrt((cx - px) ** 2 + (cy - py) ** 2 + eps * eps)
        Z = -0.35 * s - A * pot / len(pos_list)
        hw = 0.0075 * s; co = np.empty((2 * nl, ns, 2, 3), np.float32)
        co[:nl, :, 0, 0] = cx[:nl]; co[:nl, :, 1, 0] = cx[:nl]; co[:nl, :, 0, 1] = cy[:nl] - hw; co[:nl, :, 1, 1] = cy[:nl] + hw
        co[nl:, :, 0, 0] = cx[nl:] - hw; co[nl:, :, 1, 0] = cx[nl:] + hw; co[nl:, :, 0, 1] = cy[nl:]; co[nl:, :, 1, 1] = cy[nl:]
        co[:, :, 0, 2] = Z; co[:, :, 1, 2] = Z
        depth = np.clip((Z + 0.45 * s) / (-1.15 * s), 0, 1)                                    # deeper = brighter and bluer-white: the dents read as wells
        r = np.sqrt(cx * cx + cy * cy); u = np.clip((r - 2.0 * s) / (5.5 * s), 0, 1); fade = 1 - u * u * (3 - 2 * u)
        amp = (depth * 1.6 + 0.42) * gain * fade * np.concatenate([la, la])[:, None]
        c0 = np.array([0.05, 0.20, 0.62], np.float32); c1 = np.array([0.35, 0.75, 1.0], np.float32)
        col = (c0[None, None] + (c1 - c0)[None, None] * depth[..., None]) * amp[..., None]
        set_mesh(self.grid, co.reshape(-1, 3), np.repeat(col.reshape(-1, 3), 2, axis=0).astype(np.float32))

    def frame(self, f):
        _ta = time.time(); tau = f / FPS; sc = scene(tau); t = simt(tau); c = cam(tau); s = c['scale']; info = {'f': f, 'scene': sc, 't': t}
        az, el = math.radians(c['az']), math.radians(c['el'])
        tg = Vector((c['tg'][0], c['tg'][1], 0.0))
        self.cam.location = tg + Vector((c['D'] * math.cos(el) * math.cos(az), c['D'] * math.cos(el) * math.sin(az), c['D'] * math.sin(el)))
        self.cam.rotation_euler = (tg - Vector(self.cam.location)).to_track_quat('-Z', 'Y').to_euler()
        ens = (sc == 'ens')
        if sc == 'two': pos = SD.tb_pos(t); masses = M_PY; active = [1, 2]
        elif sc == 'f8': pos = SD.f8_pos(t); masses = np.ones(3); active = [0, 1, 2]
        else: pos = SD.py_pos(t); masses = M_PY; active = [0, 1, 2]
        gain = 1.0; wells = [pos]
        cloud_w = np.zeros(3)
        if ens:
            E = SD.ens_state(t)                                                # (N,3,2)
            sp = np.sqrt(((E - E[0][None]) ** 2).sum(-1)).max(0)             # per star: biggest gap to the unperturbed copy
            cloud_w = np.array([eramp(x, 0.02 * s, 0.22 * s) for x in sp]); wells = [E[i] for i in self.sub]
            gain = 1.0 - 0.85 * eramp(tau, 55.0, 59.5)
        self.set_grid(s, wells, masses, gain, world_fixed=ens)
        rate = ens_rate(tau) if ens else RATE
        for i in range(3):
            st = self.stars[i]; on = (i in active)
            rad = (RBASE[i] if sc != 'f8' else 0.145) * s * (1.0 - cloud_w[i]) if on else 0.0
            self.hide(st, rad < 1e-4)
            if on: st.location = (pos[i][0], pos[i][1], 0.0); st.scale = (rad, rad, rad)
            # trail tube
            tr = self.trails[i]; show = on and not (ens and (t <= 0 or cloud_w[i] > 0.999))
            self.hide(tr, not show)
            if show:
                if ens:
                    mem = max(0.5, 0.45 * rate); pts, ts = SD.window(0.0005, SD.arr('py_r'), max(0.0, t - mem), t, i); p, tt = SD.resample(pts, ts, NP); age = t - tt
                    amp = 1.0 - cloud_w[i]
                else:
                    p, age, mem = SD.trail(sc, i, t, NP); amp = 1.0
                a = np.clip(age / mem, 0, 1)
                bright = (0.30 + 2.6 * np.exp(-3.2 * a)) * (1 - a) ** 0.5 * amp
                if sc == 'f8': bright = (0.5 + 2.2 * np.exp(-2.5 * a)) * amp                 # the three trails together draw the whole eight
                if sc == 'two': bright = (0.55 + 2.0 * np.exp(-5.0 * a)) * amp * np.clip((1 - a) * 12, 0, 1)
                rr = (0.020 + 0.022 * (1 - a) ** 1.5) * s
                set_mesh(tr, tube_verts(p, rr), np.repeat((COL[i][None] * bright[:, None]).astype(np.float32), NS, axis=0))
        # force lines (one card only): brightness follows the real pull m_i m_j / d^2 between each pair
        fa = eramp(tau, FORCE_WIN[0], FORCE_WIN[0] + 0.3) * (1 - eramp(tau, FORCE_WIN[1] - 0.3, FORCE_WIN[1])) if sc == 'rest' else 0.0
        for k, (i, j) in enumerate([(0, 1), (0, 2), (1, 2)]):
            fo = self.forces[k]; self.hide(fo, fa <= 0.001)
            if fa > 0.001:
                d = np.linalg.norm(pos[i] - pos[j]); F = masses[i] * masses[j] / (d * d); b = float(np.clip(0.35 + 0.9 * np.log10(1 + F), 0.3, 3.2)) * fa
                p = np.stack([pos[i], pos[j]]); set_mesh(fo, tube_verts(p, np.full(2, 0.014 * s * (0.8 + 0.25 * b))), np.full((2 * NS, 3), b, np.float32) * np.array([0.75, 0.95, 1.0], np.float32))
        # ensemble clouds: every copy is a point; a short streak of its own recent path behind it
        for i in range(3):
            cl = self.clouds[i]; show = ens and cloud_w[i] > 0.0
            self.hide(cl, not show)
            if show:
                mem = max(0.25, 0.30 * rate); co = []; rad = []; col = []
                for k in range(KS + 1):
                    a = k / KS; Ek = E[:, i] if k == 0 else SD.ens_state(max(0.0, t - mem * a))[:, i]
                    co.append(np.concatenate([Ek, np.zeros((NCOPY, 1))], 1)); rad.append(np.full(NCOPY, (0.024 if k == 0 else 0.015 * (1 - 0.5 * a)) * s))
                    b = (2.4 if k == 0 else 0.9 * (1 - a) ** 1.4) * (0.35 + 0.65 * cloud_w[i]); col.append(np.tile(COL[i] * b, (NCOPY, 1)))
                set_points(cl, np.concatenate(co), np.concatenate(rad), np.concatenate(col).astype(np.float32))
        bpy.context.view_layer.update()
        # screen positions of the three stars (unperturbed copy) and the pixel scale at the plane's centre
        def px(v):
            q = world_to_camera_view(self.sc, self.cam, Vector(v)); return [q.x * W, (1 - q.y) * H]
        info['stars'] = [px((pos[i][0], pos[i][1], 0.0)) if np.isfinite(pos[i][0]) else None for i in range(3)]
        o = px(tuple(tg)); right = Vector((-math.sin(az), math.cos(az), 0)); info['origin'] = o; info['ppu'] = abs(px(tuple(tg + right))[0] - o[0])
        info['check'] = [px((1.0, 2.0, 0.0)), px((-3.0, -1.0, -0.5))]
        info['cloud_w'] = [float(x) for x in cloud_w]
        exr = f'{OUT}/f_{f:05d}.exr'; self.sc.render.filepath = exr; _tb = time.time()
        bpy.ops.render.render(write_still=True); _tc = time.time()
        img = bpy.data.images.load(exr); a = np.empty(W * H * 4, np.float32); img.pixels.foreach_get(a); a = a.reshape(H, W, 4)[::-1, :, :3]
        bpy.data.images.remove(img); os.remove(exr)
        np.save(f'{OUT}/f_{f:05d}.npy', a.astype(np.float16)); json.dump(info, open(f'{OUT}/f_{f:05d}.json', 'w'))
        self.timing = (round(_tb - _ta, 2), round(_tc - _tb, 2), round(time.time() - _tc, 2))

if __name__ == '__main__':
    if sys.argv[1] == '-f': frames = [int(x) for x in sys.argv[2].split(',')]; force = True
    else:
        frames = list(range(int(sys.argv[1]), int(sys.argv[2]))); force = False
        if len(sys.argv) > 4: frames = [f for f in frames if f % int(sys.argv[3]) == int(sys.argv[4])]
    rig = Rig(); t0 = time.time(); n = 0
    for f in frames:
        if not force and os.path.exists(f'{OUT}/f_{f:05d}.json'): continue
        t1 = time.time(); rig.frame(f); n += 1
        if force or n % 20 == 1: print('frame', f, round(time.time() - t1, 2), 's (prep, render, save)', rig.timing, flush=True)
    print('DONE', frames[0], frames[-1], round(time.time() - t0), 's', flush=True)
