"""Shared Blender (bpy, Cycles CPU) helpers for the cut-the-omniverse long-form.
Renders are written as linear float arrays (raw/<name>.npy, H x W x 4, premultiplied alpha); develop.py turns them into PNG sprites."""
import bpy, bmesh, math, os, time
import numpy as np
from mathutils import Vector, Matrix, Quaternion

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, 'raw'); os.makedirs(RAW, exist_ok=True)
FILL = 0.8          # sprite convention: the object's true diameter spans FILL of the image width


def reset(rx, ry, spp, transparent=True, bounces=6):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = spp
    sc.cycles.use_denoising = False; sc.cycles.use_adaptive_sampling = False
    sc.cycles.max_bounces = bounces; sc.cycles.transparent_max_bounces = 64
    sc.cycles.volume_bounces = 0
    sc.render.resolution_x = rx; sc.render.resolution_y = ry; sc.render.resolution_percentage = 100
    sc.render.film_transparent = transparent
    sc.render.image_settings.file_format = 'OPEN_EXR'; sc.render.image_settings.color_mode = 'RGBA'
    sc.render.image_settings.color_depth = '16'
    w = bpy.data.worlds.new('w'); sc.world = w
    bg = find(w.node_tree, 'ShaderNodeBackground')
    bg.inputs[0].default_value = (0, 0, 0, 1); bg.inputs[1].default_value = 0.0
    return sc


def find(nt, idname):
    for n in nt.nodes:
        if n.bl_idname == idname: return n
    return None


def N(nt, t): return nt.nodes.new(t)
def L(nt, a, b): nt.links.new(a, b)


def world_color(col, strength):
    w = bpy.context.scene.world; bg = find(w.node_tree, 'ShaderNodeBackground')
    bg.inputs[0].default_value = tuple(col) + (1,); bg.inputs[1].default_value = strength


def mat(name):
    """New material -> (material, node_tree, principled, output)."""
    m = bpy.data.materials.new(name); nt = m.node_tree
    return m, nt, find(nt, 'ShaderNodeBsdfPrincipled'), find(nt, 'ShaderNodeOutputMaterial')


def emission_mat(name, color, strength):
    m, nt, b, out = mat(name); nt.nodes.remove(b)
    em = N(nt, 'ShaderNodeEmission'); em.inputs['Color'].default_value = tuple(color) + (1,); em.inputs['Strength'].default_value = strength
    L(nt, em.outputs[0], out.inputs['Surface'])
    return m


def link_obj(o):
    bpy.context.scene.collection.objects.link(o); return o


def mesh_obj(name, bm, smooth=True, sharp_angle=None):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    if smooth:
        for p in me.polygons: p.use_smooth = True
        if sharp_angle is not None and hasattr(me, 'set_sharp_from_angle'):
            me.set_sharp_from_angle(angle=math.radians(sharp_angle))
    return link_obj(bpy.data.objects.new(name, me))


def uv_sphere(name, r=1.0, seg=96, rings=48, loc=(0, 0, 0), scale=(1, 1, 1)):
    bm = bmesh.new(); bm.loops.layers.uv.verify(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=rings, radius=r, calc_uvs=True)
    o = mesh_obj(name, bm); o.location = loc; o.scale = scale
    return o


def ico_mesh(name, r, sub=1):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    return me


def points(name, P, radius, material, sub=1):
    """Instance a small icosphere on every point (vertex instancing)."""
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(map(float, p)) for p in P], [], [])
    par = link_obj(bpy.data.objects.new(name, me))
    ime = ico_mesh(name + '_i', radius, sub); ime.materials.append(material)
    ch = link_obj(bpy.data.objects.new(name + '_i', ime)); ch.parent = par
    par.instance_type = 'VERTS'
    return par


def light(kind, loc, energy, size=1.0, color=(1, 1, 1), target=(0, 0, 0), spread=None):
    ld = bpy.data.lights.new(kind, kind); l = link_obj(bpy.data.objects.new(kind, ld))
    l.location = loc; ld.energy = energy; ld.color = color
    if kind == 'AREA':
        ld.size = size
        if spread is not None: ld.spread = spread
    l.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    return l


def ortho_cam(scale=2.0 / FILL, dist=10.0):
    sc = bpy.context.scene
    cam = link_obj(bpy.data.objects.new('cam', bpy.data.cameras.new('cam'))); sc.camera = cam
    cam.data.type = 'ORTHO'; cam.data.ortho_scale = scale; cam.location = (0, -dist, 0); cam.rotation_euler = (math.radians(90), 0, 0)
    cam.data.clip_start = 0.01; cam.data.clip_end = 1000
    return cam


def render_raw(name, frame=None):
    sc = bpy.context.scene
    if frame is not None: sc.frame_set(frame)
    exr = os.path.join(RAW, name + '.exr'); sc.render.filepath = exr
    t = time.time(); bpy.ops.render.render(write_still=True)
    img = bpy.data.images.load(exr); w, h = img.size
    a = np.empty(w * h * 4, np.float32); img.pixels.foreach_get(a); a = a.reshape(h, w, 4)[::-1]
    np.save(os.path.join(RAW, name + '.npy'), a.astype(np.float16))
    bpy.data.images.remove(img); os.remove(exr)
    print(f'RAW {name} {w}x{h} {time.time() - t:.1f}s  max={float(a[..., :3].max()):.2f} alpha_mean={float(a[..., 3].mean()):.3f}', flush=True)


def depth_emission(name, color, strength, k=1.1):
    """Emission that dims with distance from the camera side (y = -1 is nearest): gives a point cloud real depth."""
    m, nt, b, out = mat(name); nt.nodes.remove(b)
    geo = N(nt, 'ShaderNodeNewGeometry'); sep = N(nt, 'ShaderNodeSeparateXYZ'); L(nt, geo.outputs['Position'], sep.inputs[0])
    ma = N(nt, 'ShaderNodeMath'); ma.operation = 'MULTIPLY_ADD'; ma.inputs[1].default_value = -k; ma.inputs[2].default_value = -k; L(nt, sep.outputs['Y'], ma.inputs[0])
    ex = N(nt, 'ShaderNodeMath'); ex.operation = 'EXPONENT'; L(nt, ma.outputs[0], ex.inputs[0])
    ml = N(nt, 'ShaderNodeMath'); ml.operation = 'MULTIPLY'; ml.inputs[1].default_value = strength; L(nt, ex.outputs[0], ml.inputs[0])
    em = N(nt, 'ShaderNodeEmission'); em.inputs['Color'].default_value = tuple(color) + (1,); L(nt, ml.outputs[0], em.inputs['Strength'])
    L(nt, em.outputs[0], out.inputs['Surface'])
    return m
