"""The sword (procedural katana, Cycles CPU, real motion blur), rendered frame by frame for compositing over the 2D stage.
The camera matches the video frame exactly: the tile is the square |x|,|z| <= 1 in the plane y = 0 (360 px per unit), and a holdout
plane hides whatever part of the blade is behind the tile, so the blade really passes THROUGH the tile along its centre line.
Usage: python3 sword_bpy.py <scale> <spp> [name ...]     (no names = every frame)"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bl_common import *
from geom import W, H, P, CX, CY, PXU, CAM_D, SW_X1          # shared layout numbers

SCALE = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
SPP = int(sys.argv[2]) if len(sys.argv) > 2 else 48
ONLY = sys.argv[3:]
BL, W0, TH, SORI, GR = 1.86, 0.082, 0.026, 0.085, 0.62      # blade length, half-width, thickness, curvature, grip length
Q0 = 1.41                                                   # distance guard -> the point where the blade pierces the tile


def build_sword():
    root = link_obj(bpy.data.objects.new('sword', None)); root.rotation_mode = 'QUATERNION'
    parts = []
    # ---- blade: wedge cross-section swept along a gently curved spine, tapering to the point
    bm = bmesh.new(); glow = bm.verts.layers.float.new('glow'); NS = 110; rings = []
    for i in range(NS + 1):
        s = i / NS; x = 0.02 + s * (BL - 0.02)
        zc = SORI * s * s; w = W0 * (1 - 0.20 * s)
        zs = zc + w; ze = zc - w; sk = 0.87
        if s > sk: ze = ze + (zs - ze) * (((s - sk) / (1 - sk)) ** 1.8) * 0.985
        t = TH * (1 - 0.45 * s) * (1.0 if s < 0.96 else max(0.12, (1 - s) / 0.04))
        zr = ze + 0.58 * (zs - ze)
        ring = []
        for (py, pz, g) in ((0.0, ze, 1.0), (t / 2, zr, 0.0), (0.34 * t, zs, 0.0), (-0.34 * t, zs, 0.0), (-t / 2, zr, 0.0)):
            v = bm.verts.new((x, py, pz)); v[glow] = g; ring.append(v)
        rings.append(ring)
    for i in range(NS):
        a, b = rings[i], rings[i + 1]
        for j in range(5): bm.faces.new((a[j], a[(j + 1) % 5], b[(j + 1) % 5], b[j]))
    bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    blade = mesh_obj('blade', bm, smooth=True, sharp_angle=24)
    m, nt, b, out = mat('steel')
    b.inputs['Base Color'].default_value = (0.66, 0.71, 0.80, 1); b.inputs['Metallic'].default_value = 1.0; b.inputs['Roughness'].default_value = 0.24
    at = N(nt, 'ShaderNodeAttribute'); at.attribute_name = 'glow'
    pw = N(nt, 'ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 4.0; L(nt, at.outputs['Fac'], pw.inputs[0])
    ml = N(nt, 'ShaderNodeMath'); ml.operation = 'MULTIPLY'; ml.inputs[1].default_value = 5.0; L(nt, pw.outputs[0], ml.inputs[0])
    b.inputs['Emission Color'].default_value = (0.22, 0.78, 1.0, 1); L(nt, ml.outputs[0], b.inputs['Emission Strength'])
    blade.data.materials.append(m); parts.append(blade)
    # ---- gold fittings
    gm, gnt, gb, gout = mat('gold')
    gb.inputs['Base Color'].default_value = (1.0, 0.70, 0.26, 1); gb.inputs['Metallic'].default_value = 1.0; gb.inputs['Roughness'].default_value = 0.26

    def lathe_x(name, x0, x1, ry, rz, seg=56, material=gm, bevel=0.006):
        bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=1.0, radius2=1.0, depth=1.0)
        o = mesh_obj(name, bm, smooth=True, sharp_angle=40)
        o.rotation_euler = (0, math.radians(90), 0); o.location = ((x0 + x1) / 2, 0, 0); o.scale = (rz, ry, abs(x1 - x0))
        bpy.context.view_layer.update()
        if bevel:
            bv = o.modifiers.new('bv', 'BEVEL'); bv.width = bevel; bv.segments = 3
        o.data.materials.append(material); parts.append(o); return o
    lathe_x('tsuba', -0.034, 0.0, 0.150, 0.150)                 # guard
    lathe_x('habaki', 0.0, 0.105, 0.021, 0.094, seg=4, bevel=0.004).rotation_euler = (math.radians(45), math.radians(90), 0)
    lathe_x('fuchi', -0.085, -0.034, 0.040, 0.057)              # collar under the guard
    lathe_x('kashira', -0.06 - GR - 0.05, -0.06 - GR, 0.039, 0.055)   # pommel cap
    # ---- grip: oval tube with a diamond wrap (checker rotated 45 degrees on its UVs)
    bm = bmesh.new(); uvl = bm.loops.layers.uv.new('uv'); NA, NR = 40, 48; rings = []
    for i in range(NR + 1):
        s = i / NR; x = -0.075 - s * (GR - 0.01); k = 1 - 0.09 * math.sin(math.pi * s)
        rings.append([bm.verts.new((x, 0.034 * k * math.sin(2 * math.pi * j / NA), 0.051 * k * math.cos(2 * math.pi * j / NA))) for j in range(NA)])
    for i in range(NR):
        for j in range(NA):
            f = bm.faces.new((rings[i][j], rings[i][(j + 1) % NA], rings[i + 1][(j + 1) % NA], rings[i + 1][j]))
            for lp, uv in zip(f.loops, ((j / NA, i / NR), ((j + 1) / NA, i / NR), ((j + 1) / NA, (i + 1) / NR), (j / NA, (i + 1) / NR))): lp[uvl].uv = uv
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    grip = mesh_obj('grip', bm, smooth=True)
    m2, nt2, b2, out2 = mat('wrap')
    uvn = N(nt2, 'ShaderNodeUVMap'); mp = N(nt2, 'ShaderNodeMapping'); ck = N(nt2, 'ShaderNodeTexChecker')
    mp.inputs['Scale'].default_value = (4 * math.sqrt(2), 13 * math.sqrt(2), 1); mp.inputs['Rotation'].default_value = (0, 0, math.radians(45))
    ck.inputs['Scale'].default_value = 1.0; ck.inputs['Color1'].default_value = (0.012, 0.016, 0.045, 1); ck.inputs['Color2'].default_value = (0.92, 0.80, 0.52, 1)
    L(nt2, uvn.outputs['UV'], mp.inputs['Vector']); L(nt2, mp.outputs['Vector'], ck.inputs['Vector'])
    L(nt2, ck.outputs['Color'], b2.inputs['Base Color']); b2.inputs['Roughness'].default_value = 0.62
    bp = N(nt2, 'ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.6; bp.inputs['Distance'].default_value = 0.01
    inv = N(nt2, 'ShaderNodeMath'); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1.0; L(nt2, ck.outputs['Fac'], inv.inputs[1])
    L(nt2, inv.outputs[0], bp.inputs['Height']); L(nt2, bp.outputs['Normal'], b2.inputs['Normal'])
    grip.data.materials.append(m2); parts.append(grip)
    for o in parts:
        o.parent = root
        try: o.cycles.motion_steps = 3
        except Exception: pass
    return root


def unit(v): v = Vector(v); return v / v.length


def pose(Hp, a, edge):
    """World matrix with the guard at Hp, blade axis a, cutting edge facing 'edge' (made perpendicular to a)."""
    a = unit(a); e = Vector(edge); e = unit(e - e.dot(a) * a); z = -e; y = z.cross(a)
    M = Matrix(((a.x, y.x, z.x, Hp[0]), (a.y, y.y, z.y, Hp[1]), (a.z, y.z, z.z, Hp[2]), (0, 0, 0, 1)))
    return M


def lq(M): return M.to_translation(), M.to_quaternion()


def mix(A, B, u, ctrl=None):
    la, qa = lq(A); lb, qb = lq(B)
    if qa.dot(qb) < 0: qb = -qb
    if ctrl is None: loc = la.lerp(lb, u)
    else:
        c = Vector(ctrl); loc = (1 - u) ** 2 * la + 2 * u * (1 - u) * c + u * u * lb
    return Matrix.Translation(loc) @ qa.slerp(qb, u).to_matrix().to_4x4()


A0 = unit((0.75, 1.0, -0.65))                      # blade direction while slicing: right, into the screen, down
def slice_pose(z):                                  # the blade pierces the tile at (0, 0, z) on the centre line
    Qp = Vector((0, 0, z)); return pose(Qp - Q0 * A0, A0, (0, 0, -1))
REST = pose((-1.753, 0.8, -0.489), (0.10, 0.0, 1.0), (1, 0, 0))          # upright in the left zone, flat-on, farther away
READY = pose((-0.94, -1.0, 0.375), (0.45, -0.25, 0.86), (1, 0, -0.35))   # raised, close to the tile
PRE, END, FT, MID = slice_pose(1.30), slice_pose(-1.30), slice_pose(-1.62), slice_pose(0.0)
ease = lambda x: x * x * (3 - 2 * x)


def frames():
    """name -> (pose_start, pose_end or None for a still)."""
    F = {'rest': (REST, None), 'hero': (slice_pose(0.06), None)}
    cw = (-1.25, -0.75, 1.75)                       # control point: the sword rises before it comes down
    us = [0, 0.16, 0.42, 0.74, 1.0]
    for k in range(4): F[f'w{k + 1}'] = (mix(REST, PRE, us[k], cw), mix(REST, PRE, us[k + 1], cw))
    zs = [1.30, 0.42, -0.44, -1.30]
    for k in range(3): F[f's{k + 1}'] = (slice_pose(zs[k]), slice_pose(zs[k + 1]))
    F['ft'] = (END, FT)
    cr = (-1.9, -0.9, -1.25); ur = [0, 0.22, 0.50, 0.76, 0.93, 1.0]
    for k in range(5): F[f'r{k + 1}'] = (mix(FT, REST, ur[k], cr), mix(FT, REST, ur[k + 1], cr))
    F['in'] = (slice_pose(2.25), PRE)                # fast cuts: the blade drops in from above ...
    F['out'] = (FT, slice_pose(-2.35))               # ... and leaves downward, so it never sweeps back across the tile
    F['f1'] = (PRE, MID); F['f2'] = (MID, END); F['ff'] = (PRE, END)
    return F


def main():
    rx, ry = int(W * SCALE), int(H * SCALE)
    sc = reset(rx, ry, SPP, bounces=4)
    bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'
    # world: dark with a bright band, so the polished blade has something to reflect in every pose
    w = sc.world; nt = w.node_tree; bg = find(nt, 'ShaderNodeBackground')
    tc = N(nt, 'ShaderNodeTexCoord'); sp = N(nt, 'ShaderNodeSeparateXYZ'); L(nt, tc.outputs['Generated'], sp.inputs[0])
    mr = N(nt, 'ShaderNodeMapRange'); mr.inputs[1].default_value = -1; mr.inputs[2].default_value = 1; L(nt, sp.outputs['Z'], mr.inputs[0])
    cr = N(nt, 'ShaderNodeValToRGB'); e = cr.color_ramp.elements
    e[0].position = 0.0; e[0].color = (0.004, 0.006, 0.02, 1); e[1].position = 1.0; e[1].color = (0.02, 0.03, 0.09, 1)
    for pos, col in ((0.44, (0.02, 0.035, 0.10, 1)), (0.535, (0.55, 0.72, 1.0, 1)), (0.60, (1.0, 1.0, 1.0, 1)), (0.69, (0.10, 0.17, 0.36, 1))):
        x = e.new(pos); x.color = col
    L(nt, mr.outputs[0], cr.inputs['Fac']); L(nt, cr.outputs['Color'], bg.inputs[0]); bg.inputs[1].default_value = 0.7
    light('AREA', (6.5, -1.0, 1.0), 420, 7.0, (1.0, 0.97, 0.92))          # big soft panel on the right (what the slicing blade reflects)
    light('AREA', (0.5, -9.0, 3.0), 700, 8.0, (0.92, 0.96, 1.0))          # behind the camera (what the resting blade reflects)
    light('AREA', (-5.0, 3.0, 4.0), 900, 4.0, (0.3, 0.75, 1.0))            # cyan rim from behind-left
    light('AREA', (-3.0, -4.0, -4.0), 500, 5.0, (1.0, 0.72, 0.42))         # warm fill from below
    # camera = the video frame
    cam = link_obj(bpy.data.objects.new('cam', bpy.data.cameras.new('cam'))); sc.camera = cam
    cam.location = ((W / 2 - CX) / PXU, -CAM_D, (CY - H / 2) / PXU); cam.rotation_euler = (math.radians(90), 0, 0)
    cam.data.sensor_fit = 'HORIZONTAL'; cam.data.lens_unit = 'FOV'; cam.data.angle = 2 * math.atan((W / 2 / PXU) / CAM_D)
    cam.data.clip_start = 0.05; cam.data.clip_end = 100
    # only the part of the frame the sword can reach
    sc.render.use_border = True; sc.render.use_crop_to_border = True
    sc.render.border_min_x = 0.0; sc.render.border_max_x = SW_X1 / W; sc.render.border_min_y = 0.0; sc.render.border_max_y = 1.0
    # holdout: the tile
    bm = bmesh.new(); vs = [bm.verts.new(p) for p in ((-1, 0, -1), (1, 0, -1), (1, 0, 1), (-1, 0, 1))]; bm.faces.new(vs)
    tile = mesh_obj('tile', bm, smooth=False); tile.is_holdout = True
    root = build_sword()
    F = frames()
    for name, (A, B) in F.items():
        if ONLY and name not in ONLY: continue
        root.animation_data_clear()
        la, qa = lq(A)
        if B is None:
            sc.render.use_motion_blur = False
            root.location = la; root.rotation_quaternion = qa
        else:
            lb, qb = lq(B)
            if qa.dot(qb) < 0: qb = -qb
            sc.render.use_motion_blur = True; sc.render.motion_blur_shutter = 1.0; sc.render.motion_blur_position = 'START'
            root.location = la; root.rotation_quaternion = qa
            root.keyframe_insert('location', frame=1); root.keyframe_insert('rotation_quaternion', frame=1)
            root.location = lb; root.rotation_quaternion = qb
            root.keyframe_insert('location', frame=2); root.keyframe_insert('rotation_quaternion', frame=2)
        render_raw('sw_' + name, frame=1)


main()
