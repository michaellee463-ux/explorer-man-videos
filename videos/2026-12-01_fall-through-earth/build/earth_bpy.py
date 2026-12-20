"""Blender (Cycles CPU) hero still: Earth cut in half along the pole-to-pole plane, PREM layer radii to scale.
Orthographic camera, azimuth 28 deg, elevation 0 -> the polar axis is a vertical line through the image centre.
Output assets/earth_cut.png 2000x2000 RGBA; Earth radius on the cut face = 2000/ORTHO px vertically."""
import bpy, bmesh, math, os
from mathutils import Vector
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,'assets'); os.makedirs(OUT,exist_ok=True)
ORTHO=2.30; AZ=math.radians(28)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=40; sc.cycles.use_denoising=True
sc.render.resolution_x=sc.render.resolution_y=2000; sc.render.film_transparent=True
sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(0.02,0.025,0.05,1); w.node_tree.nodes['Background'].inputs[1].default_value=0.4
def N(nt,t): return nt.nodes.new(t)
# --- globe shell: back hemisphere (y>=0) rotated with the camera azimuth
bpy.ops.mesh.primitive_uv_sphere_add(segments=256,ring_count=128,radius=1.0); g=bpy.context.object
bm=bmesh.new(); bm.from_mesh(g.data); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.y< -1e-6],context='VERTS'); bm.to_mesh(g.data); bm.free()
for p in g.data.polygons: p.use_smooth=True
m=bpy.data.materials.new('surf'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']
tc=N(nt,'ShaderNodeTexCoord'); no=N(nt,'ShaderNodeTexNoise'); no.inputs['Scale'].default_value=1.6; no.inputs['Detail'].default_value=9; no.inputs['Roughness'].default_value=0.62
nt.links.new(tc.outputs['Object'],no.inputs['Vector'])
cr=N(nt,'ShaderNodeValToRGB'); e=cr.color_ramp.elements
e[0].position=0.50; e[0].color=(0.012,0.05,0.16,1); e[1].position=0.535; e[1].color=(0.10,0.22,0.07,1)
x=e.new(0.60); x.color=(0.30,0.27,0.13,1); x=e.new(0.515); x.color=(0.03,0.12,0.28,1)
nt.links.new(no.outputs['Fac'],cr.inputs['Fac']); nt.links.new(cr.outputs['Color'],b.inputs['Base Color'])
# clouds
cn=N(nt,'ShaderNodeTexNoise'); cn.inputs['Scale'].default_value=4.5; cn.inputs['Detail'].default_value=6; nt.links.new(tc.outputs['Object'],cn.inputs['Vector'])
cc=N(nt,'ShaderNodeValToRGB'); cc.color_ramp.elements[0].position=0.55; cc.color_ramp.elements[0].color=(0,0,0,1); cc.color_ramp.elements[1].position=0.72; cc.color_ramp.elements[1].color=(1,1,1,1)
nt.links.new(cn.outputs['Fac'],cc.inputs['Fac'])
mix=N(nt,'ShaderNodeMix'); mix.data_type='RGBA'; nt.links.new(cc.outputs['Color'],mix.inputs['Factor']); nt.links.new(cr.outputs['Color'],mix.inputs[6]); mix.inputs[7].default_value=(0.9,0.92,0.95,1)
nt.links.new(mix.outputs[2],b.inputs['Base Color']); b.inputs['Roughness'].default_value=0.55
g.data.materials.append(m)
# --- cut face: disc in the y=0 plane, layer shader by radius (PREM radii: 1221.5, 3480, 5701, 6346.6 / 6371)
bpy.ops.mesh.primitive_circle_add(vertices=512,radius=1.0,fill_type='NGON'); d=bpy.context.object; d.rotation_euler=(math.radians(90),0,0)
bpy.ops.object.transform_apply(rotation=True)
dm=bpy.data.materials.new('layers'); dm.use_nodes=True; nt=dm.node_tree; b=nt.nodes['Principled BSDF']
tc=N(nt,'ShaderNodeTexCoord'); ln=N(nt,'ShaderNodeVectorMath'); ln.operation='LENGTH'; nt.links.new(tc.outputs['Object'],ln.inputs[0])
nz=N(nt,'ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=9; nz.inputs['Detail'].default_value=8; nt.links.new(tc.outputs['Object'],nz.inputs['Vector'])
add=N(nt,'ShaderNodeMath'); add.operation='MULTIPLY_ADD'; nt.links.new(nz.outputs['Fac'],add.inputs[0]); add.inputs[1].default_value=0.012; add.inputs[2].default_value=-0.006
rr=N(nt,'ShaderNodeMath'); rr.operation='ADD'; nt.links.new(ln.outputs['Value'],rr.inputs[0]); nt.links.new(add.outputs['Value'],rr.inputs[1])
R=lambda k: k/6371.0
cr=N(nt,'ShaderNodeValToRGB'); cr.color_ramp.interpolation='LINEAR'; el=cr.color_ramp.elements
stops=[(0.0,(1.0,0.93,0.60)),(R(1200),(1.0,0.80,0.35)),(R(1240),(1.0,0.50,0.08)),(R(3460),(0.90,0.28,0.03)),(R(3500),(0.45,0.06,0.02)),(R(5650),(0.62,0.16,0.03)),(R(5720),(0.42,0.12,0.04)),(R(6330),(0.30,0.09,0.04)),(R(6347),(0.33,0.24,0.16)),(1.0,(0.36,0.28,0.18))]
el[0].position,el[0].color=stops[0][0],(*stops[0][1],1); el[1].position,el[1].color=stops[-1][0],(*stops[-1][1],1)
for p,c in stops[1:-1]: x=el.new(p); x.color=(*c,1)
nt.links.new(rr.outputs['Value'],cr.inputs['Fac']); nt.links.new(cr.outputs['Color'],b.inputs['Base Color'])
nt.links.new(cr.outputs['Color'],b.inputs['Emission Color'])
em=N(nt,'ShaderNodeMapRange'); em.inputs['From Min'].default_value=0.0; em.inputs['From Max'].default_value=0.6; em.inputs['To Min'].default_value=0.9; em.inputs['To Max'].default_value=0.08
nt.links.new(ln.outputs['Value'],em.inputs['Value']); nt.links.new(em.outputs['Result'],b.inputs['Emission Strength'])
b.inputs['Roughness'].default_value=0.8
d.data.materials.append(dm)
for o in (g,d): o.rotation_euler=(0,0,-AZ)   # turn so the cut face points toward the camera, half-turned
# camera on -y axis, orthographic, elevation 0
c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=ORTHO; co=bpy.data.objects.new('c',c); sc.collection.objects.link(co); sc.camera=co
co.location=(0,-10,0); co.rotation_euler=(math.radians(90),0,0)
def light(kind,loc,energy,size=1,col=(1,1,1)):
    l=bpy.data.lights.new('l',kind); l.energy=energy; l.color=col
    if kind=='AREA': l.size=size
    o=bpy.data.objects.new('l',l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector((0,0,0))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
light('SUN',(5,-6,4),3.5,col=(1,0.97,0.92)); light('AREA',(-6,-3,2),400,6,(0.6,0.75,1.0))
sc.render.filepath=os.path.join(OUT,'earth_cut.png'); bpy.ops.render.render(write_still=True); print('done')
