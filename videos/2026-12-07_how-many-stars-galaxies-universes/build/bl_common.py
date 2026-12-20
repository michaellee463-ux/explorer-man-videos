"""Shared Blender (bpy, Cycles CPU, headless) helpers: point-cloud objects from NumPy arrays, EXR -> NumPy."""
import bpy, numpy as np, os, math

def reset(w, h, samples=32, transparent=False, bounces=0):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = samples
    sc.cycles.use_denoising = False; sc.cycles.max_bounces = bounces; sc.cycles.transparent_max_bounces = 1024
    sc.cycles.use_adaptive_sampling = False
    sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = w, h, 100
    sc.render.film_transparent = transparent
    sc.render.image_settings.file_format = 'OPEN_EXR'; sc.render.image_settings.color_mode = 'RGBA'; sc.render.image_settings.color_depth = '32'
    sc.render.threads_mode = 'AUTO'
    wd = bpy.data.worlds.new('w'); sc.world = wd; wd.use_nodes = True
    wd.node_tree.nodes['Background'].inputs['Color'].default_value = (0, 0, 0, 1); wd.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.0
    return sc

def emission_attr_material(name='stars', strength=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes):
        if n.type != 'OUTPUT_MATERIAL': nt.nodes.remove(n)
    out = [n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'][0]
    at = nt.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'col'; at.attribute_type = 'GEOMETRY'
    em = nt.nodes.new('ShaderNodeEmission'); em.inputs['Strength'].default_value = strength
    nt.links.new(at.outputs['Color'], em.inputs['Color']); nt.links.new(em.outputs[0], out.inputs['Surface'])
    return m

def additive_material(name='stars_add', strength=1.0):
    """Emission + Transparent: every star adds its light and never hides the stars behind it (brightness follows density)."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes):
        if n.type != 'OUTPUT_MATERIAL': nt.nodes.remove(n)
    out = [n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'][0]
    at = nt.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'col'; at.attribute_type = 'GEOMETRY'
    em = nt.nodes.new('ShaderNodeEmission'); em.inputs['Strength'].default_value = strength
    tr = nt.nodes.new('ShaderNodeBsdfTransparent'); add = nt.nodes.new('ShaderNodeAddShader')
    nt.links.new(at.outputs['Color'], em.inputs['Color']); nt.links.new(em.outputs[0], add.inputs[0]); nt.links.new(tr.outputs[0], add.inputs[1])
    nt.links.new(add.outputs[0], out.inputs['Surface']); return m

def absorb_material(name='dust_abs', color=(0.62, 0.5, 0.42)):
    """Dust: a tinted transparent surface; each crossing dims and reddens the light behind it."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes):
        if n.type != 'OUTPUT_MATERIAL': nt.nodes.remove(n)
    out = [n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'][0]
    tr = nt.nodes.new('ShaderNodeBsdfTransparent'); tr.inputs['Color'].default_value = tuple(color) + (1,)
    nt.links.new(tr.outputs[0], out.inputs['Surface']); return m

def black_material(name='dust'):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes):
        if n.type != 'OUTPUT_MATERIAL': nt.nodes.remove(n)
    out = [n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'][0]
    em = nt.nodes.new('ShaderNodeEmission'); em.inputs['Strength'].default_value = 0.0; em.inputs['Color'].default_value = (0, 0, 0, 1)
    nt.links.new(em.outputs[0], out.inputs['Surface']); return m

def points_object(name, pos, rad, mat, col=None):
    """A mesh of loose vertices turned into a render-time point cloud (Geometry Nodes: Mesh to Points)."""
    me = bpy.data.meshes.new(name); me.vertices.add(len(pos)); me.vertices.foreach_set('co', np.ascontiguousarray(pos, np.float32).ravel())
    a = me.attributes.new('rad', 'FLOAT', 'POINT'); a.data.foreach_set('value', np.ascontiguousarray(rad, np.float32))
    if col is not None:
        c = me.attributes.new('col', 'FLOAT_COLOR', 'POINT')
        rgba = np.concatenate([col, np.ones((len(col), 1), np.float32)], 1).astype(np.float32); c.data.foreach_set('color', rgba.ravel())
    me.update(); ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob)
    ng = bpy.data.node_groups.new(name + '_gn', 'GeometryNodeTree')
    ng.interface.new_socket(name='Geometry', in_out='INPUT', socket_type='NodeSocketGeometry')
    ng.interface.new_socket(name='Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
    gi = ng.nodes.new('NodeGroupInput'); go = ng.nodes.new('NodeGroupOutput')
    mp = ng.nodes.new('GeometryNodeMeshToPoints'); na = ng.nodes.new('GeometryNodeInputNamedAttribute'); na.data_type = 'FLOAT'; na.inputs['Name'].default_value = 'rad'
    sm = ng.nodes.new('GeometryNodeSetMaterial'); sm.inputs['Material'].default_value = mat
    ng.links.new(gi.outputs[0], mp.inputs['Mesh']); ng.links.new(na.outputs['Attribute'], mp.inputs['Radius'])
    ng.links.new(mp.outputs['Points'], sm.inputs['Geometry']); ng.links.new(sm.outputs['Geometry'], go.inputs[0])
    md = ob.modifiers.new('gn', 'NODES'); md.node_group = ng
    return ob

def camera(loc, look=(0, 0, 0), ortho=None, lens=50, up='Y'):
    c = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', c); bpy.context.scene.collection.objects.link(co)
    if ortho: c.type = 'ORTHO'; c.ortho_scale = ortho
    else: c.lens = lens
    c.clip_start = 0.001; c.clip_end = 10000
    co.location = loc
    from mathutils import Vector
    d = Vector(look) - Vector(loc); co.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()   # camera: -Z forward, +Y up
    bpy.context.scene.camera = co; return co

def render_np(path_noext):
    """Render to EXR, read it back as float32 (H, W, 4) scene-linear, save .npy, delete the EXR."""
    sc = bpy.context.scene; exr = path_noext + '.exr'; sc.render.filepath = exr
    bpy.ops.render.render(write_still=True)
    img = bpy.data.images.load(exr); w, h = img.size
    a = np.empty(w * h * 4, np.float32); img.pixels.foreach_get(a); a = a.reshape(h, w, 4)[::-1].copy()
    bpy.data.images.remove(img); os.remove(exr); np.save(path_noext + '.npy', a); return a
