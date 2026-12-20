"""Blender (Cycles CPU) hero still for the Dec 6 Short (fall into the Sun).
approach.png — orthographic (true to scale) view of Earth just above the Sun's surface:
Sun radius 109 units, Earth radius 1 unit (Sun/Earth diameter ratio = 109, NASA fact sheets).
Orthographic camera => no perspective distortion, so the size ratio on screen is exact."""
import bpy, math, os
from mathutils import Vector
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'assets'); os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 40
try: sc.cycles.use_denoising = True
except Exception: pass
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920; sc.render.resolution_percentage = 100
sc.render.image_settings.file_format = 'PNG'
try: sc.view_settings.view_transform = 'Standard'
except Exception: pass
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs['Color'].default_value = (0, 0, 0, 1)

RS, RE = 109.0, 1.0
SUN_Z = -15.0 - RS          # limb top at z = -15 (frame centre is z = 0)
# ---- Sun: emissive, granulation (voronoi + noise), limb darkening via facing
m = bpy.data.materials.new('sun'); m.use_nodes = True; nt = m.node_tree; nt.nodes.remove(nt.nodes['Principled BSDF'])
tc = nt.nodes.new('ShaderNodeTexCoord')
vor = nt.nodes.new('ShaderNodeTexVoronoi'); vor.inputs['Scale'].default_value = 0.9; vor.feature = 'F2' if hasattr(vor, 'feature') else vor.feature
nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 0.15; nz.inputs['Detail'].default_value = 8.0
nt.links.new(tc.outputs['Object'], vor.inputs['Vector']); nt.links.new(tc.outputs['Object'], nz.inputs['Vector'])
mix = nt.nodes.new('ShaderNodeMath'); mix.operation = 'MULTIPLY_ADD'; mix.inputs[1].default_value = 0.35
nt.links.new(vor.outputs['Distance'], mix.inputs[0]); nt.links.new(nz.outputs['Fac'], mix.inputs[2])
lw = nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = 0.55
inv = nt.nodes.new('ShaderNodeMath'); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1.0; nt.links.new(lw.outputs['Facing'], inv.inputs[1])
tot = nt.nodes.new('ShaderNodeMath'); tot.operation = 'MULTIPLY'; nt.links.new(mix.outputs[0], tot.inputs[0]); nt.links.new(inv.outputs[0], tot.inputs[1])
cr = nt.nodes.new('ShaderNodeValToRGB'); el = cr.color_ramp.elements
el[0].position = 0.0; el[0].color = (0.35, 0.05, 0.0, 1); el[1].position = 0.55; el[1].color = (1.0, 0.62, 0.12, 1)
e3 = el.new(0.85); e3.color = (1.0, 0.9, 0.55, 1)
nt.links.new(tot.outputs[0], cr.inputs['Fac'])
em = nt.nodes.new('ShaderNodeEmission'); em.inputs['Strength'].default_value = 1.6
nt.links.new(cr.outputs['Color'], em.inputs['Color']); nt.links.new(em.outputs[0], nt.nodes['Material Output'].inputs[0])
bpy.ops.mesh.primitive_uv_sphere_add(radius=RS, location=(0, 0, SUN_Z), segments=256, ring_count=128)
sun = bpy.context.object; sun.data.materials.append(m); bpy.ops.object.shade_smooth()

# ---- Earth: ocean/land/cloud procedural, lit by the Sun below (plus a weak sun lamp from below for crisp terminator)
me = bpy.data.materials.new('earth'); me.use_nodes = True; nt = me.node_tree; b = nt.nodes['Principled BSDF']
tc = nt.nodes.new('ShaderNodeTexCoord'); n1 = nt.nodes.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = 1.6; n1.inputs['Detail'].default_value = 10
nt.links.new(tc.outputs['Object'], n1.inputs['Vector'])
cr = nt.nodes.new('ShaderNodeValToRGB'); el = cr.color_ramp.elements
el[0].position = 0.52; el[0].color = (0.02, 0.08, 0.32, 1); el[1].position = 0.56; el[1].color = (0.12, 0.30, 0.08, 1)
e3 = el.new(0.68); e3.color = (0.55, 0.45, 0.28, 1); e4 = el.new(0.74); e4.color = (0.92, 0.92, 0.95, 1)
nt.links.new(n1.outputs['Fac'], cr.inputs['Fac']); nt.links.new(cr.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = 0.6
bpy.ops.mesh.primitive_uv_sphere_add(radius=RE, location=(6.0, 0, 4.0), segments=96, ring_count=48)
earth = bpy.context.object; earth.data.materials.append(me); bpy.ops.object.shade_smooth()
ld = bpy.data.lights.new('l', 'SUN'); ld.energy = 3.0; ld.color = (1.0, 0.8, 0.55); lo = bpy.data.objects.new('l', ld); sc.collection.objects.link(lo)
lo.rotation_euler = (math.radians(180 - 15), 0, 0)   # shining upward (from the Sun)

c = bpy.data.cameras.new('c'); c.type = 'ORTHO'; c.ortho_scale = 128.0; c.sensor_fit = 'AUTO'
co = bpy.data.objects.new('c', c); sc.collection.objects.link(co); co.location = (0, -500, 0); co.rotation_euler = (math.radians(90), 0, 0); sc.camera = co
sc.render.filepath = os.path.join(OUT, 'approach.png'); bpy.ops.render.render(write_still=True)
# report pixel scale: 128 units over 1920 px
print('PX_PER_UNIT', 1920 / 128.0, 'earth diameter px', 2 * RE * 1920 / 128.0, 'sun diameter px', 2 * RS * 1920 / 128.0)
print('EARTH_PX_CENTER', 540 + 6.0 * 15, 960 - 4.0 * 15, 'SUN_TOP_Y', 960 + 15 * 15)
