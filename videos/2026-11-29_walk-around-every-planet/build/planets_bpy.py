#!/usr/bin/env python3
"""
planets_bpy.py - headless Blender (bpy) renderer for procedural planet "hero shot" assets.

Renders, with Cycles on the CPU and a TRANSPARENT background (RGBA PNG):

    assets/moon/0000.png .. 0047.png      640x640  turntable (real maria layout, craters, rays)
    assets/mars/....                      640x640  (albedo markings, polar caps, limb haze)
    assets/earth/....                     640x640  (real continents, cloud shell, blue air glow)
    assets/jupiter/....                   640x640  (oblate, turbulent bands, Great Red Spot)
    assets/saturn/....                    900x640  (tilted, ring annulus with transparency)
    assets/sun/....                       640x640  (emissive, looping granulation, soft glow)
    assets/sun_limb.png                   1080x1920 still (curved limb across the lower third)
    assets/contact.png                    contact sheet of frame 0 of everything
    assets/manifest.json                  frame size / body radius in px for every asset
    assets/render_times.json              timing of the last run

Every turntable is 48 frames = one full prograde rotation (frame 47 -> 0 loops).  All bodies
are centred, north up, equator horizontal (Saturn excepted: it is tilted to open the rings),
lit by one sun lamp from the front-left so about 70 % of the disc is in daylight.

There are no image files involved: every surface is defined by PROCEDURAL shader nodes
(Noise/fBM, Voronoi, Wave, ColorRamp, bump).  Because the render box is a 2-core CPU, the
procedural node graphs of the planets are first evaluated ONCE into an equirectangular
float map ("bake", done by rendering an emissive plane whose shader feeds the sphere
direction into the very same node graph) and the turntable frames then sample that map.
`--direct` skips the bake and evaluates the node graphs at render time (same look, several
times slower per frame).  The Sun is always evaluated directly (it is animated).

Usage (bpy module):      python3 planets_bpy.py [options]
Usage (Blender binary):  blender -b -P planets_bpy.py -- [options]

    --test                 frame 0 of every asset + sun_limb + contact sheet (timing check)
    --only moon,earth      subset of: moon mars earth jupiter saturn sun sun_limb
    --frames 0-47          frame subset (e.g. "0", "0-11", "0,12,24,36")
    --resume               skip frames that already exist on disk
    --samples N            Cycles samples per pixel (default 8, denoised with OIDN)
    --direct               no bake: procedural nodes evaluated at render time
    --rebake               ignore the cached baked maps
    --cache DIR            where baked EXR maps live (default: system temp dir)
    --contact-only         only rebuild contact.png from what is on disk
"""

import argparse
import contextlib
import hashlib
import inspect
import json
import math
import os
import sys
import tempfile
import time
import warnings

import bpy
import bmesh
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
PI = math.pi

# --------------------------------------------------------------------------------------
# Global look / layout configuration
# --------------------------------------------------------------------------------------
N_FRAMES = 48                     # one full rotation, loops seamlessly
PHASE_DEG = 66.0                  # sun-planet-camera angle -> lit fraction (1+cos)/2 = 70 %
LIGHT_ELEV_DEG = 14.0             # light raised above the equatorial plane (tilted terminator)
MARGIN_PX = 6                     # transparent margin between the body and the frame edge

_a, _e = math.radians(PHASE_DEG), math.radians(LIGHT_ELEV_DEG)
# unit vector from the planet towards the light.  Camera sits on -Y looking along +Y,
# image right = +X, image up = +Z  ->  light comes from the front-left, slightly above.
LIGHT_DIR = Vector((-math.sin(_a) * math.cos(_e), -math.cos(_a), math.sin(_a) * math.sin(_e)))

ASSET_ORDER = ["moon", "mars", "earth", "jupiter", "saturn", "sun", "sun_limb"]
CFG = None                        # parsed command-line options (set in main)


# --------------------------------------------------------------------------------------
# Small helpers
# --------------------------------------------------------------------------------------
def _s2l(c):
    c = c / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def rgb(r, g, b):
    """sRGB 0-255 triplet -> scene-linear RGBA tuple (what shader nodes expect)."""
    return (_s2l(r), _s2l(g), _s2l(b), 1.0)


def _isnum(v):
    return isinstance(v, (int, float))


def _col4(c):
    if _isnum(c):
        return (c, c, c, 1.0)
    c = tuple(c)
    return c if len(c) == 4 else c + (1.0,)


@contextlib.contextmanager
def quiet(enabled=True):
    """Silence Blender's C-level stdout chatter while rendering."""
    if not enabled:
        yield
        return
    sys.stdout.flush()
    fd = os.dup(1)
    devnull = os.open(os.devnull, os.O_WRONLY)
    try:
        os.dup2(devnull, 1)
        yield
    finally:
        sys.stdout.flush()
        os.dup2(fd, 1)
        os.close(fd)
        os.close(devnull)


def log(*a):
    print(*a, flush=True)


# --------------------------------------------------------------------------------------
# Node-graph builder (thin sugar over bpy shader nodes; version tolerant 4.2 - 5.x)
# --------------------------------------------------------------------------------------
_FOLD = {
    "ADD": lambda a, b: a + b,
    "SUBTRACT": lambda a, b: a - b,
    "MULTIPLY": lambda a, b: a * b,
    "DIVIDE": lambda a, b: a / b,
}


class G:
    def __init__(self, tree):
        self.tree, self.nodes, self.links = tree, tree.nodes, tree.links

    # ---- plumbing -------------------------------------------------------------------
    def node(self, idname, **props):
        n = self.nodes.new(idname)
        for k, v in props.items():
            if hasattr(n, k):
                setattr(n, k, v)
        return n

    def put(self, sock, val):
        """Feed `val` (a socket -> link, a number or a tuple -> default value) into `sock`."""
        if val is None:
            return
        if isinstance(val, bpy.types.NodeSocket):
            self.links.new(val, sock)
            return
        try:
            n = len(sock.default_value)
        except TypeError:
            sock.default_value = val
            return
        if _isnum(val):
            val = (val,) * 3 if n == 3 else (val, val, val, 1.0)
        val = tuple(val)
        if n == 4 and len(val) == 3:
            val = val + (1.0,)
        if n == 3 and len(val) == 4:
            val = val[:3]
        sock.default_value = val

    @staticmethod
    def _sock(collection, *keys):
        for k in keys:
            for s in collection:
                if s.identifier == k or s.name == k:
                    return s
        raise KeyError(keys)

    # ---- scalar math ----------------------------------------------------------------
    def m(self, op, a, b=None, c=None, clamp=False):
        if not clamp and c is None and op in _FOLD and _isnum(a) and _isnum(b):
            return _FOLD[op](a, b)
        n = self.node("ShaderNodeMath", operation=op, use_clamp=clamp)
        self.put(n.inputs[0], a)
        if b is not None:
            self.put(n.inputs[1], b)
        if c is not None:
            self.put(n.inputs[2], c)
        return n.outputs[0]

    def add(self, a, b):
        return self.m("ADD", a, b)

    def sub(self, a, b):
        return self.m("SUBTRACT", a, b)

    def mul(self, a, b):
        return self.m("MULTIPLY", a, b)

    def div(self, a, b):
        return self.m("DIVIDE", a, b)

    def madd(self, a, b, c):
        """a * b + c"""
        return self.m("MULTIPLY_ADD", a, b, c)

    def pow(self, a, b):
        return self.m("POWER", a, b)

    def sat(self, a):
        return self.m("ADD", a, 0.0, clamp=True)

    def sum(self, *terms):
        acc = terms[0]
        for t in terms[1:]:
            acc = self.add(acc, t)
        return acc

    def prod(self, *terms):
        acc = terms[0]
        for t in terms[1:]:
            acc = self.mul(acc, t)
        return acc

    def one_minus(self, a):
        return self.sub(1.0, a)

    def smooth(self, v, e0, e1, to0=0.0, to1=1.0):
        """smoothstep(e0, e1, v) remapped to to0..to1 (e0 > e1 gives the inverted step)."""
        n = self.node("ShaderNodeMapRange", interpolation_type="SMOOTHSTEP", clamp=True)
        self.put(n.inputs[0], v)
        for i, x in enumerate((e0, e1, to0, to1)):
            self.put(n.inputs[i + 1], x)
        return n.outputs[0]

    def lin(self, v, a, b, c=0.0, d=1.0, clamp=True):
        n = self.node("ShaderNodeMapRange", interpolation_type="LINEAR", clamp=clamp)
        self.put(n.inputs[0], v)
        for i, x in enumerate((a, b, c, d)):
            self.put(n.inputs[i + 1], x)
        return n.outputs[0]

    def lerp(self, t, a, b):
        n = self.node("ShaderNodeMix", data_type="FLOAT", clamp_factor=True)
        self.put(self._sock(n.inputs, "Factor_Float"), t)
        self.put(self._sock(n.inputs, "A_Float"), a)
        self.put(self._sock(n.inputs, "B_Float"), b)
        return n.outputs[0]

    def gauss(self, x, centre, width):
        d = self.div(self.sub(x, centre), width)
        return self.m("EXPONENT", self.mul(self.mul(d, d), -1.0))

    def window(self, x, lo, hi, soft):
        """1 inside [lo, hi], soft edges of half-width `soft`."""
        return self.mul(self.smooth(x, lo - soft, lo + soft), self.smooth(x, hi + soft, hi - soft))

    # ---- vectors --------------------------------------------------------------------
    def v(self, op, a, b=None, s=None):
        n = self.node("ShaderNodeVectorMath", operation=op)
        self.put(n.inputs[0], a)
        if b is not None:
            self.put(n.inputs[1], b)
        if s is not None:
            self.put(n.inputs[3], s)
        return n.outputs[1] if op in ("DOT_PRODUCT", "LENGTH", "DISTANCE") else n.outputs[0]

    def xyz(self, vec):
        n = self.node("ShaderNodeSeparateXYZ")
        self.put(n.inputs[0], vec)
        return n.outputs[0], n.outputs[1], n.outputs[2]

    def vec(self, x=0.0, y=0.0, z=0.0):
        n = self.node("ShaderNodeCombineXYZ")
        self.put(n.inputs[0], x)
        self.put(n.inputs[1], y)
        self.put(n.inputs[2], z)
        return n.outputs[0]

    def rotate(self, vec, axis, angle):
        n = self.node("ShaderNodeVectorRotate", rotation_type="AXIS_ANGLE")
        self.put(n.inputs["Vector"], vec)
        self.put(n.inputs["Center"], (0.0, 0.0, 0.0))
        self.put(n.inputs["Axis"], axis)
        self.put(n.inputs["Angle"], angle)
        return n.outputs[0]

    def value(self, v=0.0):
        n = self.node("ShaderNodeValue")
        n.outputs[0].default_value = v
        return n.outputs[0]

    # ---- textures -------------------------------------------------------------------
    def noise(self, vec, scale, detail=2.0, rough=0.5, lac=2.0, dist=0.0, w=None,
              dims="3D", color=False):
        """fBM Perlin noise (this is what the old Musgrave node became in Blender 4.1+)."""
        n = self.node("ShaderNodeTexNoise", noise_dimensions=dims, noise_type="FBM", normalize=True)
        if vec is not None and dims != "1D":
            self.put(n.inputs["Vector"], vec)
        if w is not None:
            self.put(n.inputs["W"], w)
        for key, val in (("Scale", scale), ("Detail", detail), ("Roughness", rough),
                         ("Lacunarity", lac), ("Distortion", dist)):
            if key in n.inputs:
                self.put(n.inputs[key], val)
        return n.outputs[1] if color else n.outputs[0]

    def snoise(self, vec, scale, detail=2.0, rough=0.5, **kw):
        """noise remapped to -1..1"""
        return self.madd(self.noise(vec, scale, detail, rough, **kw), 2.0, -1.0)

    def voronoi(self, vec, scale, rand=1.0, feature="F1", dims="3D", w=None, smooth=None):
        n = self.node("ShaderNodeTexVoronoi", voronoi_dimensions=dims, feature=feature,
                      distance="EUCLIDEAN")
        if vec is not None:
            self.put(n.inputs["Vector"], vec)
        if w is not None:
            self.put(n.inputs["W"], w)
        self.put(n.inputs["Scale"], scale)
        self.put(n.inputs["Randomness"], rand)
        if smooth is not None and "Smoothness" in n.inputs:
            self.put(n.inputs["Smoothness"], smooth)
        return n

    def wave(self, vec, scale, distortion=0.0, detail=2.0, detail_scale=1.0, direction="Z"):
        n = self.node("ShaderNodeTexWave", wave_type="BANDS", bands_direction=direction,
                      wave_profile="SIN")
        self.put(n.inputs["Vector"], vec)
        self.put(n.inputs["Scale"], scale)
        self.put(n.inputs["Distortion"], distortion)
        self.put(n.inputs["Detail"], detail)
        self.put(n.inputs["Detail Scale"], detail_scale)
        return self._sock(n.outputs, "Fac", "Factor")

    def warp(self, P, scale, amount, detail=2.0, rough=0.5):
        """Domain warp: P + amount * (noise3(P) - 0.5)"""
        c = self.noise(P, scale, detail, rough, color=True)
        return self.v("ADD", P, self.v("SCALE", self.v("SUBTRACT", c, (0.5, 0.5, 0.5)), s=amount))

    # ---- colour ---------------------------------------------------------------------
    def ramp(self, fac, stops, interp="LINEAR"):
        """ColorRamp.  stops = [(position, colour-or-grey), ...] (max 32)."""
        n = self.node("ShaderNodeValToRGB")
        cr = n.color_ramp
        cr.interpolation = interp
        stops = sorted(stops, key=lambda s: s[0])
        assert len(stops) <= 32, "ColorRamp is limited to 32 stops"
        els = cr.elements
        els.remove(els[1])
        els[0].position = stops[0][0]
        els[0].color = _col4(stops[0][1])
        for pos, col in stops[1:]:
            e = els.new(pos)
            e.color = _col4(col)
        self.put(n.inputs[0], fac)
        return n.outputs[0]

    def mix(self, fac, a, b, blend="MIX"):
        n = self.node("ShaderNodeMix", data_type="RGBA", blend_type=blend, clamp_factor=True)
        self.put(self._sock(n.inputs, "Factor_Float"), fac)
        self.put(self._sock(n.inputs, "A_Color"), a)
        self.put(self._sock(n.inputs, "B_Color"), b)
        return n.outputs[2]

    def tint(self, col, k):
        """colour * scalar (k may be a socket; values > 1 allowed)"""
        return self.v("SCALE", col, s=k)

    def bump(self, height, distance, strength=1.0):
        n = self.node("ShaderNodeBump")
        self.put(n.inputs["Strength"], strength)
        self.put(n.inputs["Distance"], distance)
        self.put(n.inputs["Height"], height)
        return n.outputs[0]

    # ---- coordinates ----------------------------------------------------------------
    def object_coords(self):
        return self.node("ShaderNodeTexCoord").outputs["Object"]


def new_material(name):
    mat = bpy.data.materials.new(name)
    if mat.node_tree is None:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            mat.use_nodes = True
    mat.node_tree.nodes.clear()
    # Emissive shaders here are glows / self-luminous surfaces, never light sources: keep
    # them out of light sampling (no noise, no per-frame light-distribution rebuilds).
    if hasattr(mat, "cycles") and hasattr(mat.cycles, "emission_sampling"):
        mat.cycles.emission_sampling = "NONE"
    g = G(mat.node_tree)
    out = g.node("ShaderNodeOutputMaterial")
    return mat, g, out


def vortex_twist(g, P, scale, radius, strength, rand=0.8, amp_mod=None, signed_random=True):
    """
    Swirl the coordinates around Voronoi cell centres projected onto the unit sphere
    (cyclones on Earth, eddies on the gas giants).  The twist fades to exactly zero at
    the cell borders so the field stays continuous.  Returns (P_twisted, mask, cell_rnd).
    """
    v = g.voronoi(P, scale, rand=rand)
    edge = g.voronoi(P, scale, rand=rand, feature="DISTANCE_TO_EDGE").outputs["Distance"]
    C = g.v("NORMALIZE", v.outputs["Position"])
    rho = g.v("DISTANCE", P, C)
    rnd = g.xyz(v.outputs["Color"])
    mask = g.mul(g.pow(g.smooth(rho, radius, 0.0), 2.0), g.smooth(edge, 0.0, 0.10))
    # per-cell strength: random sign and size, or (cyclones) random size only
    amp = g.mul(mask, g.madd(rnd[0], 2.0, -1.0) if signed_random else g.madd(rnd[0], 0.65, 0.35))
    if amp_mod is not None:
        amp = g.mul(amp, amp_mod)
    return g.rotate(P, C, g.mul(amp, strength)), mask, rnd


# ======================================================================================
# PROCEDURAL TEXTURE SETS
# Every function takes the unit-sphere position P (object space) and returns a dict of
# sockets.  They are pure functions of P, so the same graph can be baked or used live.
# ======================================================================================

# ---------------------------------------------------------------------------- MOON ----
def _sph(lat_deg, lon_deg):
    """Unit vector for latitude / longitude; longitude -90 faces the camera at rotation 0."""
    la, lo = math.radians(lat_deg), math.radians(lon_deg)
    return Vector((math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)))


# The lunar maria as they really are: Gaussian blobs (selenographic lat, lon east-positive,
# radius in degrees, weight) thresholded at 0.5, shorelines roughened by a domain warp.
# Longitude 0 (the middle of the familiar near-side face) looks at the camera at rotation 0.
MOON_MARIA = [
    (33, -16, 19.0, 1.0),                                              # Imbrium
    (28, 17.5, 12.5, 1.0), (38, 29, 4.0, 0.8),                         # Serenitatis, L. Somniorum
    (8.5, 31, 13.0, 1.0), (1, 24, 5.0, 0.8),                           # Tranquillitatis
    (17, 59, 9.0, 1.0),                                                # Crisium
    (-4, 51, 9.5, 1.0), (-16, 53, 6.0, 0.9),                           # Fecunditatis
    (-15.2, 35.5, 6.0, 1.0),                                           # Nectaris
    (-21, -17, 11.0, 1.0), (-32, -28, 3.5, 0.8),                       # Nubium, Palus Epidemiarum
    (-24.4, -38.6, 7.5, 1.0),                                          # Humorum
    (-10, -23, 6.5, 1.0), (7.5, -31, 8.0, 1.0),                        # Cognitum, Insularum
    (13.3, 3.6, 4.5, 0.9), (2.4, 1.7, 3.5, 0.8), (11, -9, 3.0, 0.8),   # Vaporum, Medii, Aestuum
    (56, -35, 3.8, 0.8), (58, -18, 3.8, 0.8), (57, 0, 3.8, 0.8),       # Frigoris
    (56, 18, 3.8, 0.8), (54, 33, 3.5, 0.8),
    (20, -58, 16.0, 1.0), (40, -62, 9.0, 1.0), (5, -48, 11.0, 1.0),    # Oceanus Procellarum
    (-8, -50, 7.0, 0.9), (30, -42, 8.0, 1.0), (52, -50, 6.0, 0.9),
    (19, -2, 5.5, -0.7), (36, 8, 4.0, -0.5),                           # Apennines / Caucasus
    (57, 81, 3.5, 0.9), (13.3, 86, 4.5, 0.9), (1.3, 87.5, 5.0, 0.9),   # eastern limb seas
    (-39, 93, 7.0, 0.75), (-19.4, -92.8, 4.0, 0.9),                    # Australe, Orientale
    (27.3, 148, 4.5, 0.9), (-33.7, 163.5, 4.0, 0.85), (-20.4, 129, 2.0, 1.0),   # far side
]
# hand-placed fresh ray craters (lat, lon-from-near-side-centre, crater radius, ray length, gain)
MOON_RAY_CRATERS = [(-43.0, -11.0, 0.021, 0.95, 1.45),    # "Tycho"
                    (10.0, -20.0, 0.022, 0.36, 0.80),     # "Copernicus"
                    (8.0, -38.0, 0.012, 0.22, 0.70),      # "Kepler"
                    (24.0, -47.0, 0.012, 0.16, 0.90),     # "Aristarchus"
                    (16.0, 47.0, 0.010, 0.20, 0.70)]      # "Proclus"

# crater cross-section, sampled with x = distance / crater-radius, ramp position = x / 2
CRATER_GROUND = 0.68
CRATER_PROFILE = [(0.00, 0.00), (0.28, 0.08), (0.41, 0.52), (0.50, 1.00),
                  (0.57, 0.82), (0.70, 0.71), (1.00, CRATER_GROUND)]


def crater_layer(g, P, scale, radius, seed):
    """One octave of impact craters from Voronoi cells.  Returns (relief, bowl_mask, rnd)."""
    v = g.voronoi(g.v("ADD", P, seed), scale, rand=1.0)
    rnd = g.xyz(v.outputs["Color"])
    rc = g.madd(rnd[0], 0.6 * radius, 0.4 * radius)            # per-crater radius (cell units)
    x = g.div(v.outputs["Distance"], rc)
    prof = g.ramp(g.mul(x, 0.5), CRATER_PROFILE, "CARDINAL")
    depth = g.smooth(rnd[1], 0.10, 0.60, 0.25, 1.0)            # old craters are shallow
    relief = g.mul(g.sub(prof, CRATER_GROUND), depth)
    bowl = g.smooth(x, 1.05, 0.75)
    return relief, bowl, rnd


def ray_system(g, P, centre, crater_r, ray_len, seed):
    """Bright ejecta of a young crater: halo + irregular radial streaks. Returns (rays, halo, x)."""
    V = g.v("SUBTRACT", P, tuple(centre))
    rho = g.v("LENGTH", V)
    d = g.v("ADD", g.v("NORMALIZE", V), seed)
    streak = g.smooth(g.noise(d, 5.5, detail=2.0, rough=0.65), 0.54, 0.74)
    length = g.madd(g.noise(d, 2.2, detail=1.0), ray_len * 1.25, ray_len * 0.12)
    fall = g.pow(g.smooth(rho, length, crater_r), 1.4)
    broken = g.madd(g.noise(P, 11.0, detail=3.0, rough=0.6), 0.9, 0.45)
    rays = g.prod(streak, fall, broken)
    halo = g.smooth(rho, crater_r * 3.2, crater_r * 0.9)
    return rays, halo, g.div(rho, crater_r)


def tex_moon(g, P):
    # ---- maria: the real basins (blob field), shorelines roughened by a domain warp
    Pw = g.warp(P, 2.0, 0.22, detail=4.0, rough=0.55)
    Pm = g.v("NORMALIZE", g.warp(P, 4.0, 0.110, detail=9.0, rough=0.62))
    bas = blob_field(g, Pm, [(la, -90.0 + lo, r, w) for la, lo, r, w in MOON_MARIA])
    shore = g.snoise(P, 6.0, detail=6.0, rough=0.62)
    score = g.sum(bas, g.mul(shore, 0.07), -0.5)
    maria = g.smooth(score, -0.05, 0.10)
    deep = g.smooth(score, 0.05, 0.80)                    # 0 at the shore .. 1 in basin centres

    # ---- craters: nine octaves, relief proportional to size; mostly drowned inside the maria
    relief = 1.0
    bright = 0.0
    seeds = ((0.0, 0.0, 0.0), (3.1, 7.7, 1.3), (8.2, 2.4, 5.9), (1.7, 9.3, 4.4), (6.6, 3.9, 8.1),
             (2.9, 6.1, 0.7), (7.4, 0.8, 3.3), (4.8, 5.5, 9.6), (0.9, 2.2, 6.4))
    for k, scale in enumerate((3.2, 4.8, 7.0, 10.5, 15.5, 23.0, 34.0, 50.0, 74.0)):
        r, bowl, rnd = crater_layer(g, P, scale, 0.30, seeds[k])
        keep = g.sub(1.0, g.mul(maria, 0.88 if scale < 20 else 0.60))
        relief = g.add(relief, g.mul(g.mul(r, keep), 4.2 / scale))
        # young craters expose bright material, old floors are a little darker
        age = g.madd(g.smooth(rnd[2], 0.50, 0.97), 1.5, -0.30)
        bright = g.add(bright, g.prod(bowl, age, 0.045 if scale > 6 else 0.025))
    rough = g.snoise(P, 30.0, detail=7.0, rough=0.62)
    relief = g.add(relief, g.mul(rough, g.sub(0.030, g.mul(maria, 0.018))))
    relief = g.sub(relief, g.mul(maria, 0.06))            # mare plains sit lower

    # ---- fresh ray craters
    rays, halos = 0.0, 0.0
    for k, (la, lo, cr, rl, gain) in enumerate(MOON_RAY_CRATERS):
        ry, hl, xx = ray_system(g, P, _sph(la, -90.0 + lo), cr, rl, (1.7 * k, 0.9 * k, 2.3 * k))
        rays = g.add(rays, g.mul(ry, gain))
        halos = g.add(halos, g.mul(hl, gain))
        prof = g.ramp(g.mul(xx, 0.5), CRATER_PROFILE, "CARDINAL")
        relief = g.add(relief, g.mul(g.sub(prof, CRATER_GROUND), cr * 13.0))

    # ---- albedo
    mott1 = g.snoise(Pw, 2.4, detail=5.0, rough=0.62)
    mott2 = g.snoise(P, 9.0, detail=6.0, rough=0.65)
    hl = g.sum(0.315, g.mul(mott1, 0.090), g.mul(mott2, 0.045))             # highlands
    mr = g.sum(0.128, g.mul(deep, -0.026), g.mul(g.snoise(Pw, 3.4, detail=5.0, rough=0.6), 0.036),
               g.mul(mott2, 0.012))                                         # mare basalt
    alb = g.lerp(maria, hl, mr)
    alb = g.sum(alb, g.mul(bright, g.lerp(maria, 1.0, 0.70)), g.mul(rays, 0.16), g.mul(halos, 0.22))
    alb = g.m("MAXIMUM", g.mul(alb, g.madd(rough, 0.05, 1.0)), 0.03)
    return {"albedo": alb, "height": relief, "maria": maria}


# ---------------------------------------------------------------------------- MARS ----
MARS_CANYON_A = _sph(-5.0, -124.0)     # Valles Marineris style scar, west end
MARS_CANYON_B = _sph(-14.0, -74.0)     # east end
MARS_VOLCANOES = [(_sph(19.0, -172.0), 0.060), (_sph(11.0, -150.0), 0.034),
                  (_sph(1.0, -157.0), 0.034), (_sph(-9.0, -164.0), 0.034)]


def tex_mars(g, P):
    x, y, z = g.xyz(P)
    latd = g.mul(g.m("ARCSINE", z), 180.0 / PI)

    # ---- classical albedo markings: dark basaltic provinces vs bright dust
    Pw = g.warp(P, 1.6, 0.34, detail=4.0)
    a = g.noise(Pw, 1.15, detail=6.0, rough=0.56)
    b = g.noise(Pw, 3.4, detail=6.0, rough=0.62)
    bias = g.add(g.mul(g.gauss(latd, -24.0, 22.0), 0.085), g.mul(g.gauss(latd, 52.0, 12.0), 0.075))
    dk = g.sum(g.mul(a, 0.68), g.mul(b, 0.32), bias)
    dark = g.smooth(dk, 0.525, 0.605)
    hue = g.noise(g.v("ADD", Pw, (4.1, -2.7, 9.3)), 1.4, detail=3.0, rough=0.5)
    dust = g.mix(g.smooth(hue, 0.35, 0.65), rgb(213, 141, 92), rgb(228, 172, 122))
    basalt = g.mix(g.smooth(b, 0.35, 0.7), rgb(80, 58, 53), rgb(122, 82, 64))
    col = g.mix(g.mul(dark, 0.95), dust, basalt)
    # wind streaks / fine mottling
    fine = g.snoise(g.v("MULTIPLY", P, (1.0, 1.0, 1.7)), 9.0, detail=7.0, rough=0.66)
    col = g.tint(col, g.madd(fine, 0.11, 1.0))

    # ---- relief: rolling terrain + craters
    relief = g.add(1.0, g.mul(g.noise(Pw, 2.6, detail=8.0, rough=0.58), 0.9))
    for scale, seed, amp in ((7.0, (2.0, 5.0, 1.0), 0.50), (17.0, (6.3, 0.4, 3.8), 0.24),
                             (40.0, (9.1, 4.6, 7.7), 0.11)):
        r, bowl, rnd = crater_layer(g, P, scale, 0.26, seed)
        relief = g.add(relief, g.mul(r, amp))
        col = g.tint(col, g.sub(1.0, g.prod(bowl, g.smooth(rnd[2], 0.3, 0.9), 0.16)))

    # ---- Tharsis-like shield volcanoes
    for centre, rad in MARS_VOLCANOES:
        d = g.v("DISTANCE", P, tuple(centre))
        cone = g.smooth(d, rad, 0.0)
        relief = g.add(relief, g.mul(cone, 0.55))
        col = g.tint(col, g.sub(1.0, g.mul(g.smooth(d, rad * 0.75, rad * 0.25), 0.22)))

    # ---- equatorial canyon system: a meandering great-circle arc of varying width
    nrm = MARS_CANYON_A.cross(MARS_CANYON_B).normalized()
    mid = (MARS_CANYON_A + MARS_CANYON_B).normalized()
    half = math.acos(max(-1.0, min(1.0, MARS_CANYON_A.dot(mid))))
    off = g.sum(g.v("DOT_PRODUCT", P, tuple(nrm)), g.mul(g.snoise(P, 2.6, detail=2.0), 0.034),
                g.mul(g.snoise(P, 11.0, detail=4.0, rough=0.65), 0.012))
    along = g.smooth(g.v("DOT_PRODUCT", P, tuple(mid)), math.cos(half * 1.10), math.cos(half * 0.55))
    width = g.madd(g.noise(P, 4.5, detail=3.0, rough=0.6), 0.052, 0.008)
    canyon = g.mul(g.smooth(g.div(g.m("ABSOLUTE", off), width), 1.0, 0.25), along)
    relief = g.sub(relief, g.mul(canyon, 0.75))
    col = g.mix(g.mul(canyon, 0.62), col, rgb(88, 58, 48))

    # ---- polar caps (north larger) with ragged edges and a frost fringe
    rag = g.mul(g.snoise(P, 5.5, detail=6.0, rough=0.62), 0.030)
    zc = g.add(z, rag)
    north = g.smooth(zc, math.cos(math.radians(23.0)), math.cos(math.radians(20.0)))
    south = g.smooth(g.mul(zc, -1.0), math.cos(math.radians(18.0)), math.cos(math.radians(15.5)))
    frost = g.add(g.smooth(zc, math.cos(math.radians(34.0)), math.cos(math.radians(22.0))),
                  g.smooth(g.mul(zc, -1.0), math.cos(math.radians(27.0)), math.cos(math.radians(17.0))))
    cap = g.m("MAXIMUM", north, south)
    col = g.mix(g.mul(frost, 0.30), col, rgb(226, 212, 200))
    col = g.mix(cap, col, rgb(244, 243, 246))
    relief = g.add(relief, g.mul(cap, 0.15))
    return {"color": col, "height": relief}


# --------------------------------------------------------------------------- EARTH ----
# Earth's real geography, procedurally: the continents are a "metaball" field, a sum of
# Gaussian blobs (latitude, longitude, radius in degrees) thresholded at 0.5, with fractal
# noise roughening the coastline.  The table was fitted once, offline, against a public
# land/sea mask (greedy inscribed circles + radius refinement, IoU 0.91); nothing but this
# table and shader math is needed at render time.
EARTH_LAND_BLOBS = [
    (44.3, 81.8, 19.33), (5.8, 26.3, 12.89), (43.8, -102.2, 13.59), (20.8, 2.8, 13.49),
    (-13.8, -56.7, 11.15), (59.3, 110.2, 11.08), (-2.7, -66.2, 13.74), (-10.8, 26.3, 11.32),
    (-82.7, 54.8, 9.65), (32.2, 106.8, 10.88), (55.2, 50.3, 8.56), (20.2, 18.2, 8.93),
    (57.2, -113.2, 9.72), (-76.8, 114.2, 8.6), (38.2, 52.2, 8.66), (-23.2, 24.2, 9.25),
    (-23.2, 132.2, 5.72), (-25.8, 141.8, 8.1), (-27.2, -62.2, 7.12), (47.7, 124.2, 6.97),
    (-26.3, 122.8, 7.4), (22.8, 99.8, 6.27), (44.8, -81.2, 6.04), (52.8, 32.2, 5.07),
    (65.2, 139.3, 5.78), (48.8, 22.2, 5.69), (63.8, -128.2, 5.63), (33.2, 42.8, 5.09),
    (37.8, -84.2, 5.99), (-8.8, -43.2, 5.47), (21.8, 29.8, 7.32), (20.2, 47.8, 5.71),
    (-81.2, -113.2, 6.13), (21.2, 78.8, 6.42), (28.8, -103.8, 4.66), (14.8, -11.2, 4.87),
    (-34.8, -65.2, 5.3), (27.2, 42.8, 4.87), (10.2, -7.8, 4.98), (6.2, 42.8, 5.12),
    (-75.8, 2.2, 5.29), (65.8, -149.2, 4.52), (-33.8, 144.2, 4.88), (49.8, 11.8, 4.19),
    (53.8, -70.2, 3.79), (-72.8, 146.8, 3.79), (75.8, -40.2, 5.58), (65.8, 154.2, 3.99),
    (30.8, 58.2, 6.84), (-71.2, 52.8, 4.59), (64.8, 61.8, 4.95), (27.2, 27.2, 2.96),
    (71.2, -39.2, 3.96), (-70.8, 88.2, 3.57), (47.3, 5.2, 3.87), (50.3, 134.8, 3.94),
    (23.2, -101.8, 3.37), (7.8, 9.7, 3.09), (1.7, -54.2, 2.88), (65.8, 166.3, 3.92),
    (49.8, -74.2, 3.59), (-69.8, 136.2, 3.25), (-39.2, -68.8, 3.48), (13.8, 105.8, 4.11),
    (-15.2, -42.2, 2.48), (71.8, 94.2, 4.5), (20.8, 54.3, 3.05), (20.2, -12.8, 2.37),
    (-30.8, 149.2, 2.56), (40.2, -4.2, 3.07), (0.2, 114.2, 4.08), (-78.2, -14.8, 3.42),
    (-27.2, -52.2, 3.13), (64.2, -99.2, 1.92), (44.8, 44.2, 1.57), (-5.8, 141.2, 3.45),
    (-18.8, -42.8, 3.07), (6.8, -74.8, 2.2), (63.2, 29.8, 4.39), (-42.7, -69.2, 3.05),
    (19.8, -99.8, 2.34), (62.2, -156.2, 3.22), (67.2, -44.2, 2.91), (-14.8, 132.8, 3.42),
    (-13.8, -72.8, 1.67), (27.8, 61.8, 1.66), (-76.2, -89.8, 2.65), (39.2, 33.8, 1.81),
    (-73.2, 16.8, 2.22), (-31.3, -54.8, 2.05), (-31.8, 21.2, 2.57), (61.3, 11.8, 2.93),
    (34.8, 7.3, 2.7), (38.8, 37.8, 1.98), (7.3, -3.2, 2.74), (8.8, 47.2, 1.56), (29.8, 23.2, 1.69),
    (62.2, -141.2, 1.68), (-3.2, -46.8, 1.68), (23.8, -12.8, 1.81), (67.2, 174.8, 2.69),
    (-7.3, -37.2, 2.48), (-14.8, 38.2, 1.91), (12.8, 77.8, 2.2), (-17.7, 143.2, 2.43),
    (-18.2, 46.8, 2.62), (16.2, -90.8, 2.4), (-47.7, -70.2, 3), (79.3, -52.8, 1.98),
    (-27.8, 150.8, 1.93), (-77.2, -135.8, 2.04), (45.2, -71.8, 1.91), (67.8, 26.8, 3.19),
    (-6.2, 14.8, 1.61), (-18.8, 124.2, 2.04), (21.8, 41.8, 1.88), (29.2, 37.2, 2.18),
    (-31.8, 25.8, 1.46), (-32.2, 118.7, 1.99), (-71.8, 35.3, 1.71), (-22.2, 45.8, 2.4),
    (59.3, -73.8, 2.09), (-16.2, 126.8, 2.08), (-68.2, 101.8, 2.25), (-0.8, 11.2, 1.92),
    (38.8, 30.2, 2.6), (63.8, -45.8, 2.37), (42.7, 24.8, 1.89), (68.8, -158.2, 2.2),
    (66.2, 52.2, 1.23), (46.2, 134.8, 1.07), (13.8, -85.8, 2.38), (30.2, -110.2, 2),
    (80.3, -40.8, 2.33), (-72.8, 26.8, 1.45), (61.3, 150.2, 1.7), (31.8, -83.8, 1.53),
    (62.2, 168.8, 1.7), (29.2, 53.2, 2), (3.2, 115.8, 1.67), (15.2, 44.7, 1.34),
    (40.2, -121.8, 1.55), (-11.8, 38.8, 1.55), (-14.3, 14.3, 1.41), (42.2, 21.8, 2.08),
    (-72.3, 161.8, 2.26), (36.2, -119.3, 1.62), (-50.8, -71.8, 2.04), (43.2, 0.8, 1.88),
    (64.8, 16.8, 2.38), (-22.8, 33.8, 0.98), (28.2, 118.7, 1.38), (52.2, -63.2, 1.96),
    (-3.7, 138.8, 1.68), (-4.8, -79.2, 1.42), (-2.7, 12.2, 1.13), (-2.7, 103.2, 1.8),
    (-5.8, 144.2, 1.65), (26.3, 117.8, 1.42), (53.2, -84.8, 1.52), (17.7, -97.8, 1.78),
    (21.2, 84.8, 0.94), (-69.2, 63.8, 1.39), (74.8, 102.8, 2.03), (19.2, 35.8, 2.04),
    (55.8, 158.8, 1.87), (46.8, -67.2, 1.95), (-76.8, 155.8, 1.71), (-23.2, 115.8, 1.84),
    (35.2, 3.7, 1.06), (24.8, 116.2, 1.18), (-25.2, 150.8, 1.44), (57.2, -65.2, 1.55),
    (-71.8, 76.2, 1.12), (38.2, -120.8, 1.41), (63.2, 172.8, 1.78), (58.8, 137.8, 1.4),
    (31.3, -91.8, 1.93), (-31.8, 135.2, 1.28), (33.2, -115.8, 1.61), (59.3, 31.3, 1.41),
    (-0.2, -78.8, 1.34), (-1.2, 102.2, 1.58), (9.7, -73.8, 1.47), (-4.2, 13.2, 1.25),
    (-6.2, 37.8, 1.36), (22.2, 57.7, 1.05), (10.2, 77.8, 1.56), (32.2, -7.2, 2.14),
    (-36.8, -58.8, 1.32), (-12.2, -75.2, 0.95), (39.8, 41.3, 1.12), (-16.2, 48.2, 1.52),
    (-75.8, -121.2, 1.52), (54.8, -62.8, 1.52), (-68.2, 126.8, 1.51), (-74.8, -69.2, 1.63),
    (18.8, -89.2, 1.19), (77.8, -61.8, 1.5), (71.2, 144.2, 1.19), (26.7, -11.8, 2.06),
    (33.8, -4.8, 2.03), (31.8, -86.2, 1.05), (-21.8, -43.8, 1.77), (0.2, 110.8, 1.5),
    (52.2, -1.2, 1.5), (-67.8, 95.2, 1.08), (17.2, -95.8, 1.27), (0.2, 101.2, 1.5),
    (-1.2, 111.2, 1.39), (9.7, -69.8, 1.47), (45.8, 40.2, 1.26), (42.7, -122.8, 1.47),
    (11.8, 41.8, 1.73), (14.8, 99.2, 1.22), (79.3, -27.8, 1.43), (61.8, 24.2, 1.06),
    (1.2, 42.2, 1.12), (-4.2, 104.8, 1.41), (4.2, 102.2, 1.41), (6.2, 6.2, 1.2), (6.2, 47.8, 1.41),
    (-7.8, 38.2, 0.95), (-45.2, -71.2, 1.66), (-7.3, -78.2, 0.95), (20.2, -88.8, 1.52),
    (70.2, 149.2, 1.24), (67.2, -37.2, 0.88), (-9.2, -77.2, 0.94), (10.2, 49.8, 1.31),
    (-10.8, -76.2, 0.88), (58.8, 13.7, 0.79), (29.8, 31.3, 1.19), (-15.2, 142.8, 1.5),
    (-22.2, -68.8, 0.93), (17.2, -93.2, 1.38), (-30.8, 116.7, 1.27), (19.2, -102.8, 1.17),
    (31.3, 14.2, 0.92), (20.2, -104.2, 0.99), (-78.8, -144.2, 1.37), (51.2, -82.8, 1.16),
    (51.8, -60.3, 1.45), (26.3, 48.8, 1.34), (65.2, -70.8, 2.31), (27.2, 32.2, 1.34),
    (31.3, 119.8, 1.65), (66.2, -92.8, 2.45), (30.8, 35.2, 1.04), (-31.3, 28.2, 1.12),
    (36.8, 127.7, 1.65), (-33.8, -55.8, 1.03), (-33.8, 116.7, 1.1), (34.8, -117.8, 1.3),
    (-30.8, -70.2, 0.74), (35.2, 1.2, 1.47), (57.2, 160.8, 1.63), (66.7, -104.2, 1.02),
    (40.8, 126.8, 1.12), (59.8, 16.2, 0.89), (-34.2, 149.8, 0.66), (44.3, 133.8, 1.15),
    (61.8, -162.2, 1.44), (67.8, 35.8, 0.95), (45.2, 10.2, 1.23), (72.3, 125.7, 1.55),
    (70.2, -108.8, 1.55), (-36.8, 148.8, 0.87), (47.7, -0.8, 1.12), (57.2, 14.3, 1.05),
    (64.8, -18.7, 1.74), (38.2, -7.8, 1.1), (-75.2, -74.8, 0.72), (-45.2, 168.8, 1.49),
    (-38.8, 175.8, 1.49), (52.8, -58.2, 1.38), (53.8, 157.8, 1.17), (67.2, -69.2, 1.6),
    (40.2, 21.2, 1.06), (69.8, 79.2, 1.3), (-74.8, -79.2, 1.23), (60.3, -160.2, 1.12),
    (-0.8, -49.8, 0.88), (-0.8, 41.2, 0.95), (-1.7, -79.8, 0.81), (-3.7, 136.8, 1.42),
    (-4.2, -39.2, 1.12), (71.2, -111.2, 1.54), (5.2, 117.3, 1.2), (14.3, -88.2, 0.94),
    (61.8, -44.8, 1.11), (17.2, 95.8, 0.74), (-16.2, -71.2, 0.74), (-9.7, -37.2, 1.03),
    (22.8, 72.8, 1.19), (42.7, -72.2, 0.87), (23.8, 114.8, 1.07), (11.8, -85.2, 1.13),
    (13.2, 41.2, 1.09), (29.2, -97.2, 1.18), (61.3, -75.8, 1.22), (64.8, -91.2, 0.93),
    (-14.8, 48.8, 1.18), (31.8, 21.2, 0.78), (35.8, 137.8, 1.55), (-16.8, 12.8, 1.06),
    (17.2, 74.2, 0.62), (71.2, -82.8, 2.23), (67.2, -178.2, 1.15), (57.7, -131.8, 1.6),
    (43.2, 142.8, 1.36), (-42.2, 146.8, 1.36), (42.7, 12.8, 1.06), (68.2, -139.3, 0.71),
    (-20.8, 33.8, 0.9), (21.8, 70.8, 0.67), (-21.8, 116.7, 1.06), (48.2, -55.2, 1.32),
    (-72.3, -63.8, 1.34), (58.2, 26.3, 0.89), (22.8, -15.2, 1.05), (53.8, -8.2, 1.57),
]
# high ground: bare rock, relief and snow (lat, lon, radius, weight); Greenland's ice sheet too
EARTH_ALPINE = [
    (33, 88, 7, 1.0), (30, 80, 3, 1.0), (40, 76, 4, 0.8), (48, 90, 3, 0.6),          # Tibet, Tien Shan
    (5, -74.5, 2, 0.7), (-3, -78.5, 2, 0.8), (-12, -76, 2.5, 1.0), (-18, -68.5, 3.5, 1.0),
    (-28, -69, 2.5, 1.0), (-38, -71, 2, 0.8),                                        # Andes
    (60, -140, 4, 0.8), (51, -118, 3.5, 0.7), (46, -113, 4, 0.6), (39, -107, 3.5, 0.7),  # Rockies
    (46.3, 9.5, 2.2, 0.9), (42.7, 44, 2, 0.9), (62, 9, 3, 0.5), (33, 50, 3, 0.5),    # Alps, Caucasus
    (9.5, 39, 3, 0.5), (-43.5, 170.5, 1.5, 0.8),
    (72, -40, 11, 1.2), (64.5, -44, 5.5, 1.2), (78, -38, 8, 1.2),                    # Greenland
]
# corrections to the latitude-only climate model (lat, lon, radius, weight)
EARTH_DRY = [
    (42, 62, 11, 1.0), (41, 95, 12, 1.0), (33, 57, 9, 1.0), (27, 71, 4, 0.8),        # central Asia
    (32, -110, 8, 0.7), (40, -116, 5, 0.6), (-20, -70, 4, 1.0), (-43, -68, 5, 0.9),  # SW USA, Atacama
    (7, 46, 6, 1.0), (16, 20, 14, 0.6), (39, 33, 5, 0.4), (40, -4, 4, 0.4),          # Horn, Sahel
    (-24, 16, 5, 0.6),
]
EARTH_WET = [
    (20, 79, 9, 1.0), (20, 99, 9, 1.0), (26, 112, 9, 1.0), (33, 118, 6, 1.0),        # monsoon Asia
    (36, 135, 7, 1.0), (32, -86, 8, 1.0), (28, -82, 4, 1.0), (16, -88, 7, 1.0),      # Japan, SE USA
    (18, -96, 5, 0.8), (-24, -50, 8, 1.0), (-24, 33, 5, 0.8), (-19, 48.5, 3, 1.0),   # SE Brazil
    (-28, 152, 4, 1.0), (-36, 147, 4.5, 1.0), (-33, 117, 3, 0.8), (-40, 174, 5, 1.0),
    (38, -78, 6, 0.7), (-34, -58, 5, 0.8), (-28, -60, 7, 1.0), (-17, -60, 6, 0.6),
]
EARTH_HERO_LON = 38.0       # longitude under the camera at frame 0 (Africa / Europe sunlit)


def blob_field(g, P, blobs):
    """Sum of Gaussian blobs on the unit sphere: sum w * exp(-(chord / r)^2)."""
    acc = None
    for la, lo, r, *w in blobs:
        k = 2.0 / math.radians(r) ** 2
        e = g.m("EXPONENT", g.madd(g.v("DOT_PRODUCT", P, tuple(_sph(la, lo))), k, -k))
        if w and w[0] != 1.0:
            e = g.mul(e, w[0])
        acc = e if acc is None else g.add(acc, e)
    return acc


def tex_earth_geo(g, P):
    """Smooth geography fields (pre-baked at low resolution, they hold no fine detail)."""
    dry = blob_field(g, P, EARTH_DRY)
    wet = blob_field(g, P, EARTH_WET)
    return {"field": blob_field(g, P, EARTH_LAND_BLOBS),
            "alpine": blob_field(g, P, EARTH_ALPINE),
            "climate": g.sat(g.madd(g.sub(dry, wet), 0.5, 0.5))}


def tex_earth(g, P):
    # fractal coastlines: the smooth continent field is looked up through a domain warp
    Pgeo = g.v("NORMALIZE", g.warp(P, 5.0, 0.150, detail=10.0, rough=0.60))
    geo = channels(g, Pgeo, "earth_geo", CFG, ("field", "alpine", "climate"))
    x, y, z = g.xyz(P)
    alat = g.div(g.m("ABSOLUTE", g.m("ARCSINE", z)), PI / 2)             # 0 equator .. 1 pole

    # ---- land / sea from the continent field + fractal coastline ------------------------
    Pw = g.warp(P, 3.0, 0.06, detail=3.0)
    coast = g.snoise(Pw, 9.0, detail=8.0, rough=0.64)
    h = g.sum(geo["field"], g.mul(coast, 0.10), -0.5)                    # > 0 on land
    land = g.smooth(h, -0.004, 0.004)
    alpine = g.m("MINIMUM", geo["alpine"], 1.3)
    elev = g.sat(g.add(g.mul(h, 0.45), g.mul(alpine, 0.5)))
    depth = g.sat(g.div(g.mul(h, -1.0), 0.42))
    ridge = g.sub(1.0, g.m("ABSOLUTE", g.snoise(Pw, 9.0, detail=6.0, rough=0.58)))
    mount = g.mul(g.pow(ridge, 3.0), g.sat(g.madd(alpine, 1.0, 0.10)))   # mountain chains

    # ---- climate -> land colour -------------------------------------------------------
    moist = g.noise(g.v("ADD", P, (7.3, 1.1, -4.2)), 2.6, detail=4.0, rough=0.55)
    wet = g.sub(moist, 0.5)
    arid_lat = g.ramp(alat, [(0.00, 0.05), (0.10, 0.12), (0.17, 0.60), (0.25, 1.00),
                             (0.36, 0.80), (0.44, 0.34), (0.60, 0.16), (1.00, 0.16)])
    arid = g.smooth(g.sum(arid_lat, g.mul(wet, -0.7), g.mul(g.sub(geo["climate"], 0.5), 1.9)),
                    0.50, 0.86)
    veg = g.ramp(g.add(alat, g.mul(wet, 0.08)),
                 [(0.00, rgb(24, 52, 22)), (0.12, rgb(36, 66, 26)), (0.22, rgb(78, 94, 44)),
                  (0.36, rgb(62, 84, 40)), (0.50, rgb(44, 68, 34)), (0.62, rgb(36, 54, 34)),
                  (0.71, rgb(88, 88, 66)), (0.80, rgb(122, 116, 102))])
    patch = g.noise(P, 9.0, detail=7.0, rough=0.65)
    veg = g.tint(veg, g.madd(patch, 0.60, 0.72))
    desert = g.mix(g.smooth(g.noise(g.v("ADD", P, (-3.0, 8.0, 2.0)), 3.2, detail=4.0), 0.35, 0.70),
                   rgb(208, 178, 128), rgb(172, 118, 78))
    desert = g.tint(desert, g.madd(patch, 0.30, 0.86))
    lcol = g.mix(arid, veg, desert)
    lcol = g.mix(g.sat(g.add(g.mul(mount, 0.8), g.mul(alpine, 0.35))), lcol, rgb(116, 104, 92))
    icy = g.add(g.snoise(P, 3.0, detail=3.0, rough=0.5), g.mul(g.snoise(P, 11.0, detail=5.0, rough=0.65), 0.6))
    snow = g.smooth(g.sum(alat, g.mul(g.smooth(alpine, 0.9, 1.15), 0.25), g.mul(mount, 0.34),
                          g.mul(icy, 0.050)), 0.752, 0.778)
    ICE = rgb(240, 244, 249)
    lcol = g.mix(snow, lcol, ICE)

    # ---- ocean ------------------------------------------------------------------------
    sea = g.ramp(depth, [(0.000, rgb(28, 84, 118)), (0.050, rgb(18, 60, 108)),
                         (0.280, rgb(12, 42, 94)), (0.700, rgb(8, 28, 74)), (1.0, rgb(6, 22, 62))])
    sea = g.tint(sea, g.madd(g.noise(P, 2.2, detail=4.0, rough=0.6), 0.45, 0.78))
    north_ice = g.smooth(g.add(z, g.mul(icy, 0.022)), 0.962, 0.976)       # Arctic pack ice
    south_ice = g.smooth(g.sub(g.mul(icy, 0.026), z), 0.928, 0.946)       # around Antarctica
    seaice = g.mul(g.m("MAXIMUM", north_ice, south_ice), 0.92)
    sea = g.mix(seaice, sea, ICE)
    color = g.mix(land, sea, lcol)
    ocean = g.mul(g.sub(1.0, land), g.sub(1.0, seaice))
    height = g.mul(land, g.sum(g.mul(elev, 0.35), g.mul(mount, 0.85), g.mul(coast, 0.08)))

    # ---- clouds -----------------------------------------------------------------------
    sgn = g.m("SIGN", z)
    storm_belt = g.window(alat, 0.30, 0.74, 0.08)                         # mid-latitude cyclones
    Pt, swirl, _ = vortex_twist(g, P, 2.7, 0.34, 2.9, rand=0.75,
                                amp_mod=g.mul(sgn, storm_belt), signed_random=False)
    Pc = g.warp(Pt, 2.1, 0.30, detail=3.0)
    Pz = g.v("MULTIPLY", Pc, (1.0, 1.0, 1.55))                            # zonal stretching
    big = g.noise(Pz, 2.3, detail=4.0, rough=0.55)
    mid = g.noise(Pz, 5.2, detail=9.0, rough=0.68)
    cover = g.ramp(alat, [(0.00, 0.60), (0.07, 0.56), (0.17, 0.36), (0.30, 0.34), (0.42, 0.52),
                          (0.62, 0.62), (0.80, 0.52), (1.00, 0.46)])
    dsum = g.sum(g.mul(big, 0.60), g.mul(mid, 0.40), g.mul(g.sub(cover, 0.5), 0.36),
                 g.mul(g.mul(swirl, storm_belt), 0.10),
                 g.mul(g.mul(arid, land), -0.12))                         # deserts stay clear
    core = g.smooth(dsum, 0.535, 0.690)                                   # thick weather systems
    thin = g.mul(g.smooth(dsum, 0.455, 0.600), 0.30)                      # cirrus veils around them
    puff = g.noise(Pc, 19.0, detail=6.0, rough=0.72)                      # billowy break-up
    fine = g.noise(Pc, 47.0, detail=4.0, rough=0.70)
    dens = g.add(g.mul(core, g.madd(puff, 0.80, 0.52)),
                 g.prod(thin, g.madd(fine, 1.3, 0.25), g.sub(1.0, core)))
    clouds = g.sat(dens)
    return {"color": color, "height": height, "ocean": ocean, "clouds": clouds}


# ------------------------------------------------------------------------- JUPITER ----
GRS_LAT, GRS_LON = -22.0, -90.0          # object-space position of the Great Red Spot
GRS_A, GRS_B = 0.150, 0.092              # semi-axes (east-west, north-south) in planet radii

# (latitude deg, colour) south -> north: zones are pale cream, belts red-brown.
JUPITER_BANDS = [
    (-90, rgb(100, 100, 106)), (-70, rgb(124, 118, 112)), (-58, rgb(150, 136, 120)),
    (-50, rgb(178, 160, 136)), (-46, rgb(140, 112, 92)), (-42, rgb(198, 180, 152)),
    (-37, rgb(216, 202, 174)), (-33, rgb(150, 112, 88)), (-29.5, rgb(206, 186, 156)),
    (-26, rgb(236, 226, 204)), (-21.5, rgb(228, 212, 186)), (-19.5, rgb(156, 106, 76)),
    (-15, rgb(190, 152, 118)), (-11, rgb(148, 96, 68)), (-7.8, rgb(172, 122, 88)),
    (-6.2, rgb(232, 216, 184)), (-1, rgb(222, 200, 162)), (2.5, rgb(238, 224, 194)),
    (6.6, rgb(226, 206, 172)), (8.0, rgb(138, 90, 64)), (12, rgb(160, 100, 68)),
    (16.2, rgb(172, 118, 82)), (18.6, rgb(216, 192, 158)), (21.5, rgb(238, 228, 206)),
    (24.4, rgb(228, 212, 184)), (26, rgb(180, 112, 76)), (29, rgb(192, 152, 120)),
    (32, rgb(216, 200, 172)), (39, rgb(196, 180, 156)), (42, rgb(150, 128, 108)),
    (47, rgb(184, 170, 150)), (60, rgb(134, 126, 118)),
]
# turbulence amplitude (degrees of latitude) by latitude: calm zones, churning belts & poles
JUPITER_TURB = [(-90, 5.5), (-55, 4.5), (-44, 2.6), (-30, 1.7), (-24, 1.2), (-19, 2.6),
                (-13, 3.4), (-8, 2.2), (-3, 1.0), (3, 1.0), (8, 2.4), (13, 3.2), (18, 1.6),
                (23, 1.0), (27, 2.0), (35, 1.8), (44, 2.8), (55, 4.5), (90, 5.5)]


def _lat_ramp(g, latd, table, interp="LINEAR", scale=1.0):
    return g.ramp(g.madd(latd, 1.0 / 180.0, 0.5),
                  [((la + 90.0) / 180.0, v if not _isnum(v) else v * scale) for la, v in table], interp)


def tex_jupiter(g, P):
    x, y, z = g.xyz(P)
    alat0 = g.m("ABSOLUTE", z)

    # ---- eddies: two octaves of vortices curl the band edges
    Pt, _, _ = vortex_twist(g, P, 6.0, 0.120, 2.1, rand=0.8,
                            amp_mod=g.madd(g.smooth(alat0, 0.55, 0.9), 0.9, 0.7))
    Pt, _, _ = vortex_twist(g, g.v("ADD", Pt, (0.0, 0.0, 0.0)), 12.5, 0.070, 2.9, rand=0.85)
    latd = g.mul(g.m("ARCSINE", g.xyz(Pt)[2]), 180.0 / PI)

    # ---- Great Red Spot: anticyclonic twist + flow deflected around the oval
    C = _sph(GRS_LAT, GRS_LON)
    E = Vector((0, 0, 1)).cross(C).normalized()
    Nn = C.cross(E)
    V = g.v("SUBTRACT", P, tuple(C))
    dx = g.div(g.v("DOT_PRODUCT", V, tuple(E)), GRS_A)
    dy = g.div(g.v("DOT_PRODUCT", V, tuple(Nn)), GRS_B)
    front = g.smooth(g.v("DOT_PRODUCT", P, tuple(C)), 0.2, 0.6)
    rr = g.add(g.m("SQRT", g.add(g.mul(dx, dx), g.mul(dy, dy))), g.mul(g.sub(1.0, front), 20.0))
    theta = g.mul(g.pow(g.smooth(rr, 1.9, 0.0), 2.0), 2.4)
    dy_t = g.add(g.mul(dx, g.m("SINE", theta)), g.mul(dy, g.m("COSINE", theta)))
    dx_t = g.sub(g.mul(dx, g.m("COSINE", theta)), g.mul(dy, g.m("SINE", theta)))
    squeeze = g.sub(1.0, g.mul(g.smooth(rr, 2.4, 0.55), 0.86))
    dlat_grs = g.mul(g.sub(g.mul(dy_t, squeeze), dy), math.degrees(GRS_B))

    # ---- turbulence that stretches along the flow (longitude)
    def stretched(sx, sz):
        return g.v("MULTIPLY", Pt, (sx, sx, sz))

    wake = g.prod(g.smooth(dx, -0.6, -1.6), g.smooth(dx, -9.0, -4.0), g.window(dy, -0.2, 2.1, 0.5))
    amp = g.mul(_lat_ramp(g, latd, JUPITER_TURB, scale=0.1), 10.0)
    amp = g.mul(amp, g.madd(wake, 1.6, 1.0))
    wob = g.mul(g.snoise(stretched(1.5, 0.9), 1.0, detail=1.0), 1.4)
    turb = g.snoise(stretched(3.1, 11.0), 1.0, detail=5.0, rough=0.64)
    fine = g.snoise(stretched(8.5, 36.0), 1.0, detail=6.0, rough=0.70)
    finer = g.snoise(stretched(21.0, 66.0), 1.0, detail=4.0, rough=0.70)
    lat2 = g.sum(latd, dlat_grs, wob, g.mul(amp, g.sum(g.mul(turb, 0.48), g.mul(fine, 0.58),
                                                        g.mul(finer, 0.24))))

    col = _lat_ramp(g, lat2, JUPITER_BANDS)

    # ---- secondary fine banding: wave texture bands along latitude, distorted by noise
    wv = g.wave(g.vec(g.mul(x, 0.30), g.mul(y, 0.30), g.mul(lat2, 1.0 / 90.0)), 13.0,
                distortion=1.1, detail=2.0, detail_scale=0.9)
    streak = g.noise(stretched(2.2, 58.0), 1.0, detail=3.0, rough=0.6)
    lanes = g.noise(None, 0.62, detail=3.0, rough=0.7, w=lat2, dims="1D")    # thin sub-bands
    col = g.tint(col, g.sum(0.735, g.mul(wv, 0.09), g.mul(streak, 0.20), g.mul(lanes, 0.24)))
    # belts carry patches of deeper red-brown and grey-blue
    patch = g.noise(stretched(2.6, 7.0), 1.0, detail=4.0, rough=0.6)
    col = g.mix(g.mul(g.smooth(patch, 0.55, 0.80), 0.22), col, rgb(118, 80, 62))
    col = g.mix(g.mul(g.smooth(patch, 0.45, 0.20), 0.12), col, rgb(150, 160, 176))

    # ---- blue-grey festoons trailing from the north equatorial belt into the equatorial zone
    lon = g.m("ARCTAN2", y, x)
    slant = g.add(lon, g.mul(lat2, 0.040))
    fest = g.noise(g.vec(g.m("COSINE", slant), g.m("SINE", slant), g.mul(lat2, 0.02)), 4.2,
                   detail=3.0, rough=0.6)
    festoon = g.mul(g.smooth(fest, 0.52, 0.66), g.window(lat2, 1.5, 8.6, 2.2))
    col = g.mix(g.mul(festoon, 0.42), col, rgb(140, 142, 152))

    # ---- white ovals ("string of pearls") in the south temperate belt
    ov = g.voronoi(g.v("MULTIPLY", P, (1.0, 1.0, 1.35)), 7.5, rand=0.9)
    ovr = g.xyz(ov.outputs["Color"])
    oval = g.prod(g.smooth(ov.outputs["Distance"], 0.30, 0.16), g.smooth(ovr[0], 0.35, 0.5),
                  g.window(latd, -44.5, -37.5, 1.2))
    col = g.mix(g.mul(oval, 0.85), col, rgb(240, 234, 220))

    # ---- paint the Great Red Spot
    grs_n = g.noise(g.vec(g.mul(dx_t, 1.0), g.mul(dy_t, 1.0), 0.0), 2.4, detail=4.0, rough=0.6)
    re = g.add(rr, g.mul(g.sub(grs_n, 0.5), 0.14))
    hollow = g.mul(g.smooth(re, 0.92, 1.08), g.smooth(re, 1.55, 1.18))
    col = g.mix(g.mul(hollow, 0.55), col, rgb(238, 226, 204))
    collar = g.window(re, 0.90, 1.02, 0.06)
    col = g.mix(g.mul(collar, 0.22), col, rgb(126, 74, 56))
    spot = g.ramp(re, [(0.00, rgb(168, 66, 44)), (0.30, rgb(190, 82, 52)), (0.62, rgb(206, 104, 66)),
                       (0.88, rgb(214, 132, 92)), (1.00, rgb(222, 164, 126))])
    spot = g.tint(spot, g.madd(grs_n, 0.34, 0.83))
    col = g.mix(g.mul(g.smooth(re, 1.00, 0.66), 0.92), col, spot)
    # cloud-top grain
    col = g.tint(col, g.madd(g.noise(P, 42.0, detail=4.0, rough=0.65), 0.10, 0.95))
    return {"color": col}


# -------------------------------------------------------------------------- SATURN ----
SATURN_BANDS = [
    (-90, rgb(128, 122, 100)), (-78, rgb(156, 142, 108)), (-66, rgb(186, 166, 122)),
    (-56, rgb(206, 184, 136)), (-47, rgb(192, 168, 122)), (-40, rgb(216, 194, 146)),
    (-32, rgb(200, 176, 128)), (-25, rgb(222, 200, 150)), (-18, rgb(210, 184, 134)),
    (-11, rgb(232, 210, 160)), (-4, rgb(238, 216, 166)), (0, rgb(230, 206, 154)),
    (5, rgb(240, 218, 170)), (12, rgb(232, 208, 158)), (18, rgb(212, 186, 136)),
    (25, rgb(224, 202, 152)), (32, rgb(200, 176, 128)), (40, rgb(214, 192, 146)),
    (48, rgb(194, 172, 128)), (57, rgb(204, 184, 142)), (66, rgb(178, 164, 128)),
    (74, rgb(150, 144, 120)), (81, rgb(122, 124, 114)), (90, rgb(104, 110, 108)),
]


SATURN_STORM = (37.0, -112.0)     # latitude / longitude of the head of a long pale storm


def tex_saturn(g, P):
    x, y, z = g.xyz(P)
    latd = g.mul(g.m("ARCSINE", z), 180.0 / PI)

    def stretched(sx, sz):
        return g.v("MULTIPLY", P, (sx, sx, sz))

    # Saturn's bands are smooth and nearly straight: only a gentle wobble of the latitude
    wob = g.mul(g.snoise(stretched(1.2, 0.8), 1.0, detail=1.0), 0.40)
    fine = g.mul(g.snoise(stretched(5.0, 26.0), 1.0, detail=4.0, rough=0.6), 0.28)
    lat2 = g.sum(latd, wob, fine)
    col = _lat_ramp(g, lat2, SATURN_BANDS, "EASE")
    # many thin, soft belts: wave texture bands along latitude plus 1-D noise lanes
    wv = g.wave(g.vec(0.0, 0.0, g.mul(lat2, 1.0 / 90.0)), 15.0, distortion=0.0, detail=0.0)
    lanes = g.noise(None, 0.45, detail=3.0, rough=0.7, w=lat2, dims="1D")
    # hazy cloud texture drawn out along the wind: this is what shows the rotation
    streak = g.noise(stretched(1.6, 46.0), 1.0, detail=4.0, rough=0.6)
    haze = g.noise(stretched(2.2, 5.0), 1.0, detail=4.0, rough=0.6)
    col = g.tint(col, g.sum(0.725, g.mul(wv, 0.06), g.mul(lanes, 0.15), g.mul(streak, 0.17),
                            g.mul(haze, 0.15)))
    # one long pale storm with a ragged tail trailing west of its head
    lon = g.mul(g.m("ARCTAN2", y, x), 180.0 / PI)
    dlon = g.sub(g.m("WRAP", g.sub(lon, SATURN_STORM[1] - 180.0), 360.0, 0.0), 180.0)
    tail = g.mul(g.smooth(dlon, -62.0, -4.0), g.smooth(dlon, 7.0, 1.0))
    ragged = g.noise(stretched(3.0, 16.0), 1.0, detail=4.0, rough=0.65)
    storm = g.prod(g.gauss(g.add(lat2, g.mul(g.sub(ragged, 0.5), 5.0)), SATURN_STORM[0], 2.6), tail,
                   g.madd(ragged, 1.1, 0.25))
    col = g.mix(g.mul(storm, 0.55), col, rgb(244, 234, 206))
    return {"color": col}


# Ring system radial profile, radius in units of Saturn's equatorial radius.
RING_GAIN = 1.25    # albedo boost of the lit ring face (see mat_rings)
RING_R0, RING_R1 = 1.10, 2.35
RING_OPACITY = [
    (1.110, 0.00), (1.235, 0.03), (1.240, 0.10), (1.300, 0.12), (1.400, 0.16), (1.450, 0.23),
    (1.500, 0.25), (1.524, 0.30), (1.530, 0.76), (1.600, 0.80), (1.660, 0.91), (1.750, 0.97),
    (1.900, 0.98), (1.948, 0.97), (1.953, 0.05), (1.990, 0.10), (2.024, 0.06), (2.030, 0.62),
    (2.100, 0.68), (2.200, 0.62), (2.2105, 0.60), (2.2130, 0.03), (2.2200, 0.03), (2.2225, 0.56),
    (2.262, 0.50), (2.270, 0.00), (2.318, 0.00), (2.326, 0.14), (2.334, 0.00),
]
RING_COLOR = [
    (1.110, rgb(96, 88, 80)), (1.240, rgb(112, 100, 88)), (1.500, rgb(134, 118, 100)),
    (1.530, rgb(184, 158, 122)), (1.660, rgb(204, 180, 142)), (1.800, rgb(224, 204, 170)),
    (1.948, rgb(228, 210, 178)), (1.953, rgb(112, 100, 90)), (2.024, rgb(120, 108, 96)),
    (2.030, rgb(198, 184, 158)), (2.150, rgb(208, 194, 170)), (2.270, rgb(196, 184, 162)),
    (2.326, rgb(190, 186, 180)),
]


# ----------------------------------------------------------------------------- SUN ----
SUN_HEAT = [  # brightness -> colour ("orange-yellow" continuum palette, scene linear)
    (0.00, (0.050, 0.004, 0.000)), (0.18, (0.330, 0.035, 0.002)), (0.36, (0.760, 0.130, 0.008)),
    (0.52, (1.000, 0.270, 0.018)), (0.68, (1.000, 0.450, 0.045)), (0.82, (1.000, 0.640, 0.110)),
    (0.93, (1.000, 0.800, 0.260)), (1.00, (1.000, 0.900, 0.480)),
]


def sunspot_group(g, P, centre, ru, seed=0.0):
    """Bipolar sunspot group around `centre` (unit vector socket/tuple), umbra radius `ru`.
    Returns (darkening 0..1, plage mask)."""
    east = g.v("NORMALIZE", g.v("CROSS_PRODUCT", (0.0, 0.0, 1.0), centre))
    dark, plage = 0.0, 0.0
    for k, (shift, size) in enumerate(((0.0, 1.0), (0.085, 0.62))):
        c = g.v("NORMALIZE", g.v("ADD", centre, g.v("SCALE", east, s=-shift)))
        V = g.v("SUBTRACT", P, c)
        d = g.v("ADD", g.v("NORMALIZE", V), (3.0 * k + seed, 0.0, 0.0))
        ragged = g.madd(g.noise(d, 2.4, detail=3.0, rough=0.7), 0.9, 0.55)
        xr = g.div(g.v("LENGTH", V), g.mul(g.mul(ru, size), ragged))
        fibr = g.noise(d, 24.0, detail=2.0, rough=0.6)
        penum = g.mul(g.smooth(xr, 2.35, 1.95), g.madd(fibr, 0.32, 0.26))
        umbra = g.mul(g.smooth(xr, 1.10, 0.75), 0.62)
        dark = g.m("MAXIMUM", dark, g.add(penum, umbra))
        if k == 0:
            plage = g.mul(g.smooth(xr, 11.0, 2.5),
                          g.smooth(g.noise(P, 30.0, detail=3.0, rough=0.65), 0.46, 0.68))
    return dark, plage


def tex_sun(g, P, breath, wtime, gran_scale, spots=True, placed=()):
    """
    Photosphere brightness (before limb darkening).  Granulation is a 4-D Voronoi field:
    `breath` scales the lookup radius and `wtime` is the 4th coordinate, together they
    trace a circle through noise space so 48 frames loop seamlessly.
    `placed` = extra hand-placed sunspot groups [(unit vector, umbra radius), ...].
    """
    Pg = g.v("SCALE", P, s=breath)
    gv = g.voronoi(Pg, gran_scale, rand=1.0, dims="4D", w=wtime)
    gr = g.xyz(gv.outputs["Color"])
    cellb = g.smooth(gv.outputs["Distance"], 0.86, 0.30)                  # bright granule cores
    gran = g.mul(cellb, g.madd(gr[0], 0.35, 0.72))
    meso = g.noise(P, gran_scale * 0.22, detail=3.0, rough=0.6)           # mesogranulation
    supr = g.noise(P, gran_scale * 0.055, detail=3.0, rough=0.55)         # supergranular mottle
    large = g.noise(P, 2.4, detail=4.0, rough=0.6)
    inten = g.prod(g.madd(gran, 0.34, 0.68), g.madd(meso, 0.34, 0.83), g.madd(supr, 0.26, 0.87),
                   g.madd(large, 0.22, 0.89))
    dark, plage = 0.0, 0.0
    if spots:
        # a few bipolar sunspot groups in the active latitude belts: ragged umbra + fibrous
        # penumbra, a smaller trailing companion, and bright plage around them
        sv = g.voronoi(P, 3.4, rand=1.0)
        sc = g.v("NORMALIZE", sv.outputs["Position"])
        sr = g.xyz(sv.outputs["Color"])
        # only cells whose feature point lies close to the surface host a group (keeps every
        # spot well inside its own cell, so no cell-border cuts)
        near = g.smooth(g.m("ABSOLUTE", g.sub(g.v("LENGTH", sv.outputs["Position"]), 1.0)), 0.11, 0.05)
        belt = g.window(g.m("ABSOLUTE", g.xyz(sc)[2]), 0.12, 0.50, 0.04)   # active latitudes
        sel = g.prod(g.smooth(sr[0], 0.70, 0.78), belt, near)
        d, pl = sunspot_group(g, P, sc, g.madd(sr[1], 0.014, 0.011))
        dark, plage = g.mul(d, sel), g.mul(pl, sel)
    for k, (centre, ru) in enumerate(placed):
        d, pl = sunspot_group(g, P, tuple(centre), ru, seed=5.0 + k)
        dark, plage = g.m("MAXIMUM", dark, d), g.m("MAXIMUM", plage, pl)
    if spots or placed:
        inten = g.mul(inten, g.madd(plage, 0.26, 1.0))
        inten = g.mul(inten, g.sub(1.0, g.m("MINIMUM", dark, 0.9)))
    return inten


TEXSETS = {
    # maps: name -> "color" (an RGB colour map) or a tuple of up to 3 scalar channels
    "moon": {"fn": tex_moon, "maps": {"a": ("albedo", "height", "maria")}},
    "mars": {"fn": tex_mars, "maps": {"a": "color", "b": ("height", None, None)}},
    "earth_geo": {"fn": tex_earth_geo, "maps": {"a": ("field", "alpine", "climate")},
                  "res": 1536, "interp": "Cubic"},
    "earth": {"fn": tex_earth, "maps": {"a": "color", "b": ("height", "ocean", "clouds")},
              "needs": ("earth_geo",)},
    "jupiter": {"fn": tex_jupiter, "maps": {"a": "color"}},
    "saturn": {"fn": tex_saturn, "maps": {"a": "color"}},
}


# ======================================================================================
# Scene plumbing
# ======================================================================================
def setup_scene(width, height, samples, denoise, transparent=True, filter_box=False):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    try:
        scene.render.engine = "CYCLES"
    except TypeError:
        import addon_utils
        addon_utils.enable("cycles", default_set=True)
        scene.render.engine = "CYCLES"
    r, c = scene.render, scene.cycles
    c.device = "CPU"                       # EEVEE needs a GPU; Cycles runs on plain CPUs
    r.resolution_x, r.resolution_y, r.resolution_percentage = width, height, 100
    r.film_transparent = transparent
    r.use_persistent_data = True           # keep BVH / textures between turntable frames
    r.dither_intensity = 1.0
    c.samples = samples
    c.use_adaptive_sampling = False
    c.max_bounces = 2                      # direct sunlight only: crisp, noise-free, fast
    c.diffuse_bounces = 0
    c.glossy_bounces = 0
    c.transmission_bounces = 0
    c.volume_bounces = 0
    c.transparent_max_bounces = 8
    c.caustics_reflective = False
    c.caustics_refractive = False
    c.use_light_tree = False
    c.pixel_filter_type = "BOX" if filter_box else "BLACKMAN_HARRIS"
    c.use_denoising = False
    if denoise:
        try:
            c.denoiser = "OPENIMAGEDENOISE"
            c.denoising_input_passes = "RGB_ALBEDO_NORMAL"
            c.denoising_prefilter = "FAST"
            c.use_denoising = True
        except Exception as exc:               # OIDN missing from this build: more samples instead
            c.use_denoising = False
            c.samples = samples * 3
            log(f"  (OpenImageDenoise unavailable: {exc}; using {c.samples} samples instead)")
    for vt in ("Standard",):
        try:
            scene.view_settings.view_transform = vt
            break
        except TypeError:
            pass
    try:
        scene.view_settings.look = "None"
    except TypeError:
        pass
    scene.view_settings.exposure = 0.0
    scene.view_settings.gamma = 1.0
    world = bpy.data.worlds.new("Space")
    if world.node_tree is None:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            world.use_nodes = True
    for n in world.node_tree.nodes:
        if n.bl_idname == "ShaderNodeBackground":
            n.inputs[0].default_value = (0, 0, 0, 1)
            n.inputs[1].default_value = 0.0
    scene.world = world
    return scene


def set_output_png(scene):
    s = scene.render.image_settings
    if hasattr(s, "media_type"):
        s.media_type = "IMAGE"
    s.file_format = "PNG"
    s.color_mode = "RGBA"
    s.color_depth = "8"
    s.compression = 30


def set_output_exr(scene):
    s = scene.render.image_settings
    if hasattr(s, "media_type"):
        s.media_type = "IMAGE"
    s.file_format = "OPEN_EXR"
    s.color_mode = "RGB"
    s.color_depth = "32"
    s.exr_codec = "ZIP"


def add_object(scene, name, data):
    ob = bpy.data.objects.new(name, data)
    scene.collection.objects.link(ob)
    return ob


def add_sphere(scene, name, radius=1.0, segments=256, rings=128, material=None):
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=segments, v_segments=rings, radius=1.0)
    for f in bm.faces:
        f.smooth = True
    bm.to_mesh(me)
    bm.free()
    ob = add_object(scene, name, me)
    ob.scale = (radius, radius, radius)      # object coords stay on the unit sphere
    if material is not None:
        me.materials.append(material)
    return ob


def add_plane_xz(scene, name, half_w, half_h, y=0.0, material=None):
    me = bpy.data.meshes.new(name)
    me.from_pydata([(-half_w, y, -half_h), (half_w, y, -half_h), (half_w, y, half_h),
                    (-half_w, y, half_h)], [], [(0, 1, 2, 3)])
    me.update()
    ob = add_object(scene, name, me)
    if material is not None:
        me.materials.append(material)
    return ob


def add_annulus(scene, name, r0, r1, segments=512, material=None):
    verts, faces = [], []
    for i in range(segments):
        a = 2 * PI * i / segments
        ca, sa = math.cos(a), math.sin(a)
        verts += [(r0 * ca, r0 * sa, 0.0), (r1 * ca, r1 * sa, 0.0)]
    for i in range(segments):
        j = (i + 1) % segments
        faces.append((2 * i, 2 * i + 1, 2 * j + 1, 2 * j))
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.update()
    for p in me.polygons:
        p.use_smooth = True
    ob = add_object(scene, name, me)
    if material is not None:
        me.materials.append(material)
    return ob


def add_camera(scene, width_units, centre=(0.0, 0.0)):
    """Orthographic camera on -Y looking along +Y; `width_units` = world width of the frame."""
    cam = bpy.data.cameras.new("Camera")
    cam.type = "ORTHO"
    cam.sensor_fit = "HORIZONTAL"
    cam.ortho_scale = width_units
    cam.clip_start, cam.clip_end = 0.1, 200.0
    ob = add_object(scene, "Camera", cam)
    ob.location = (centre[0], -50.0, centre[1])
    ob.rotation_euler = (math.radians(90.0), 0.0, 0.0)
    scene.camera = ob
    return ob


def add_sunlight(scene, energy):
    li = bpy.data.lights.new("SunLamp", "SUN")
    li.energy = energy
    li.angle = math.radians(0.55)            # real solar disc: crisp terminator
    ob = add_object(scene, "SunLamp", li)
    ob.rotation_euler = LIGHT_DIR.to_track_quat("Z", "Y").to_euler()
    return ob


# ======================================================================================
# Baking procedural node graphs to equirectangular float maps
# ======================================================================================
def _cache_key(name, res, samples):
    spec = TEXSETS[name]
    src = inspect.getsource(spec["fn"])
    for helper in (crater_layer, ray_system, vortex_twist, blob_field, sunspot_group, _lat_ramp, G):
        src += inspect.getsource(helper)
    src += repr((MOON_MARIA, MOON_RAY_CRATERS, GRS_LAT, GRS_LON, GRS_A, GRS_B, JUPITER_BANDS,
                 JUPITER_TURB, SATURN_BANDS, SATURN_STORM, CRATER_PROFILE, EARTH_LAND_BLOBS, EARTH_ALPINE,
                 EARTH_DRY, EARTH_WET, [tuple(v) for v in (MARS_CANYON_A, MARS_CANYON_B)],
                 [(tuple(c), r) for c, r in MARS_VOLCANOES], res, samples, spec["maps"]))
    for dep in spec.get("needs", ()):
        src += _cache_key(dep, TEXSETS[dep].get("res", res), samples)
    return hashlib.sha1(src.encode()).hexdigest()[:10]


def bake_texset(name, args):
    """
    Evaluate the procedural graph of `name` into equirectangular float EXR maps by rendering
    an emissive plane whose shader feeds longitude/latitude -> unit-sphere position into the
    graph.  Results are cached on disk (keyed by a hash of the generating source).
    Returns the seconds spent; the map paths land in args.baked[name].
    """
    spec = TEXSETS[name]
    spent = sum(bake_texset(dep, args) for dep in spec.get("needs", ()))
    res = spec.get("res", args.bake_res)
    key = _cache_key(name, res, args.bake_samples)
    os.makedirs(args.cache, exist_ok=True)
    paths = {mk: os.path.join(args.cache, f"{name}_{mk}_{res}_{key}.exr") for mk in spec["maps"]}
    args.baked[name] = paths
    if all(os.path.exists(p) for p in paths.values()) and not args.rebake:
        return spent
    t0 = time.time()
    scene = setup_scene(res, res // 2, args.bake_samples, denoise=False, transparent=False,
                        filter_box=True)
    scene.cycles.max_bounces = 0
    set_output_exr(scene)
    plane = add_plane_xz(scene, "BakePlane", 1.0, 0.5)
    add_camera(scene, 2.0)
    for mk, chans in spec["maps"].items():
        mat, g, out = new_material(f"bake_{name}_{mk}")
        # plane coords -> longitude / latitude -> direction on the unit sphere
        px, _, pz = g.xyz(g.object_coords())
        lon, lat = g.mul(px, PI), g.mul(pz, PI)
        cl = g.m("COSINE", lat)
        P = g.vec(g.mul(cl, g.m("COSINE", lon)), g.mul(cl, g.m("SINE", lon)), g.m("SINE", lat))
        ch = spec["fn"](g, P)
        if chans == "color":
            col = ch["color"]
        else:
            col = g.vec(*[ch[c] if c else 0.0 for c in chans])
        em = g.node("ShaderNodeEmission")
        g.put(em.inputs["Color"], col)
        g.put(em.inputs["Strength"], 1.0)
        g.links.new(em.outputs[0], out.inputs["Surface"])
        plane.data.materials.clear()
        plane.data.materials.append(mat)
        scene.render.filepath = paths[mk]
        with quiet(not args.verbose):
            bpy.ops.render.render(write_still=True)
    return spent + time.time() - t0


def channels(g, P, name, args, want, interp=None):
    """Sockets for the requested channels of a texture set (baked lookup or live nodes)."""
    spec = TEXSETS[name]
    if args.direct:
        return spec["fn"](g, P)
    paths = args.baked[name]
    Pn = g.v("NORMALIZE", P)
    x, y, z = g.xyz(Pn)
    u = g.add(g.div(g.m("ARCTAN2", y, x), 2 * PI), 0.5)
    v = g.add(g.div(g.m("ARCSINE", z), PI), 0.5)
    uv = g.vec(u, v, 0.0)
    res = {}
    for mk, chans in spec["maps"].items():
        names = ["color"] if chans == "color" else [c for c in chans if c]
        if not any(n in want for n in names):
            continue
        img = bpy.data.images.load(paths[mk], check_existing=True)
        img.colorspace_settings.name = "Non-Color"         # raw scene-linear floats
        mode = interp or spec.get("interp") or ("Cubic" if "height" in names else "Linear")
        tex = g.node("ShaderNodeTexImage", interpolation=mode, extension="REPEAT")
        tex.image = img
        g.links.new(uv, tex.inputs["Vector"])
        if chans == "color":
            res["color"] = tex.outputs["Color"]
        else:
            comp = g.xyz(tex.outputs["Color"])
            for i, cname in enumerate(chans):
                if cname:
                    res[cname] = comp[i]
    return res


# ======================================================================================
# Materials
# ======================================================================================
def mat_rocky(name, texset, args, bump_distance, roughness=1.0, veil=None):
    """Dusty regolith: Oren-Nayar diffuse + bump from the height channel (+ optional haze)."""
    mat, g, out = new_material(name)
    ch = channels(g, g.object_coords(), texset, args, ("color", "height"))
    bsdf = g.node("ShaderNodeBsdfDiffuse")
    g.put(bsdf.inputs["Color"], ch["color"])
    g.put(bsdf.inputs["Roughness"], roughness)
    g.links.new(g.bump(ch["height"], bump_distance), bsdf.inputs["Normal"])
    shader = bsdf.outputs[0]
    if veil:
        shader = add_veil(g, shader, **veil)
    g.links.new(shader, out.inputs["Surface"])
    return mat


def mat_moon(args, bump_distance):
    mat, g, out = new_material("Moon")
    ch = channels(g, g.object_coords(), "moon", args, ("albedo", "height", "maria"))
    warm = (1.00, 0.965, 0.915, 1.0)       # highland regolith: slightly warm grey
    cool = (0.955, 0.975, 1.00, 1.0)       # titanium-rich mare basalt: slightly bluish
    bsdf = g.node("ShaderNodeBsdfDiffuse")
    g.put(bsdf.inputs["Color"], g.tint(g.mix(ch["maria"], warm, cool), ch["albedo"]))
    g.put(bsdf.inputs["Roughness"], 1.0)                 # Oren-Nayar: flat, dusty look
    g.links.new(g.bump(ch["height"], bump_distance), bsdf.inputs["Normal"])
    g.links.new(bsdf.outputs[0], out.inputs["Surface"])
    return mat


def mat_gas(name, texset, args, roughness=0.3):
    mat, g, out = new_material(name)
    ch = channels(g, g.object_coords(), texset, args, ("color",))
    bsdf = g.node("ShaderNodeBsdfDiffuse")
    g.put(bsdf.inputs["Color"], ch["color"])
    g.put(bsdf.inputs["Roughness"], roughness)
    g.links.new(bsdf.outputs[0], out.inputs["Surface"])
    return mat


def mat_earth_surface(args):
    mat, g, out = new_material("EarthSurface")
    ch = channels(g, g.object_coords(), "earth", args, ("color", "height", "ocean"))
    bsdf = g.node("ShaderNodeBsdfPrincipled", distribution="GGX")
    g.put(bsdf.inputs["Base Color"], ch["color"])
    g.put(bsdf.inputs["Roughness"], g.lerp(ch["ocean"], 0.90, 0.40))       # sun glint on water only
    g.put(G._sock(bsdf.inputs, "Specular IOR Level", "Specular"), g.lerp(ch["ocean"], 0.10, 0.30))
    g.links.new(g.bump(ch["height"], 0.012), bsdf.inputs["Normal"])
    g.links.new(bsdf.outputs[0], out.inputs["Surface"])
    return mat


def mat_earth_clouds(args):
    mat, g, out = new_material("EarthClouds")
    ch = channels(g, g.object_coords(), "earth", args, ("clouds",), interp="Linear")
    dens = ch["clouds"]
    white = g.node("ShaderNodeBsdfDiffuse")
    g.put(white.inputs["Color"], (0.93, 0.94, 0.95, 1.0))
    g.put(white.inputs["Roughness"], 0.6)
    g.links.new(g.bump(dens, 0.006), white.inputs["Normal"])
    clear = g.node("ShaderNodeBsdfTransparent")
    mixs = g.node("ShaderNodeMixShader")
    g.put(mixs.inputs[0], g.sat(g.mul(g.pow(dens, 0.75), 0.97)))
    g.links.new(clear.outputs[0], mixs.inputs[1])
    g.links.new(white.outputs[0], mixs.inputs[2])
    # the cloud shell is the outermost surface, so the blue air-light veil goes on top of it
    shader = add_veil(g, mixs.outputs[0], **EARTH_AIR)
    g.links.new(shader, out.inputs["Surface"])
    return mat


def add_veil(g, shader, tau, col_thin, col_thick, strength=1.0):
    """
    Air-light veil laid over a planet (or cloud-shell) shader.  Opacity follows the air mass
    along the line of sight, 1 - exp(-tau / mu), so it is faint at the disc centre and
    thickens to a bright band at the limb; brightness follows the sun with a soft wrap past
    the terminator.  Emissive + noise free.  Returns the new shader socket.
    """
    geo = g.node("ShaderNodeNewGeometry")
    lp = g.node("ShaderNodeLightPath")
    N = geo.outputs["Normal"]
    mu = g.m("MAXIMUM", g.m("ABSOLUTE", g.v("DOT_PRODUCT", N, geo.outputs["Incoming"])), 0.03)
    veil = g.sub(1.0, g.m("EXPONENT", g.div(-tau, mu)))
    lit = g.smooth(g.v("DOT_PRODUCT", N, tuple(LIGHT_DIR)), -0.10, 0.34)
    fac = g.sat(g.prod(veil, lit, lp.outputs["Is Camera Ray"], g.sub(1.0, geo.outputs["Backfacing"])))
    em = g.node("ShaderNodeEmission")
    g.put(em.inputs["Color"], g.mix(g.smooth(veil, 0.08, 0.80), col_thin, col_thick))
    g.put(em.inputs["Strength"], strength)
    mixs = g.node("ShaderNodeMixShader")
    g.put(mixs.inputs[0], fac)
    g.links.new(shader, mixs.inputs[1])
    g.links.new(em.outputs[0], mixs.inputs[2])
    return mixs.outputs[0]


def mat_limb_glow(shell_h, scale_h, color, strength=1.0, rim=1.0):
    """
    Camera-facing plane through the planet centre (the globe hides its middle): the thin
    shell of air seen edge-on beyond the solid limb, decaying exponentially with altitude
    and lit only on the sunward side.  Costs nothing for pixels on the disc.
    """
    mat, g, out = new_material("LimbGlow")
    px, _, pz = g.xyz(g.object_coords())
    r = g.m("MAXIMUM", g.m("SQRT", g.add(g.mul(px, px), g.mul(pz, pz))), 1e-4)
    alt = g.m("MAXIMUM", g.sub(r, 1.0), 0.0)
    glow = g.prod(g.m("EXPONENT", g.div(alt, -scale_h)), g.smooth(alt, shell_h, shell_h * 0.45), rim)
    ndl = g.div(g.add(g.mul(px, LIGHT_DIR.x), g.mul(pz, LIGHT_DIR.z)), r)
    fac = g.sat(g.mul(glow, g.smooth(ndl, -0.10, 0.34)))
    em = g.node("ShaderNodeEmission")
    g.put(em.inputs["Color"], color)
    g.put(em.inputs["Strength"], strength)
    clear = g.node("ShaderNodeBsdfTransparent")
    mixs = g.node("ShaderNodeMixShader")
    g.put(mixs.inputs[0], fac)
    g.links.new(clear.outputs[0], mixs.inputs[1])
    g.links.new(em.outputs[0], mixs.inputs[2])
    g.links.new(mixs.outputs[0], out.inputs["Surface"])
    return mat


def add_limb_glow(scene, shell_h, scale_h, color, strength=1.0, rim=1.0):
    half = 1.0 + shell_h * 1.5
    ob = add_plane_xz(scene, "LimbGlow", half, half,
                      material=mat_limb_glow(shell_h, scale_h, color, strength, rim))
    ob.visible_shadow = False
    return ob


def mat_rings():
    """Saturn's rings: every property is a function of radius only (1-D noise ringlets)."""
    mat, g, out = new_material("SaturnRings")
    r = g.v("LENGTH", g.object_coords())
    t = g.lin(r, RING_R0, RING_R1, 0.0, 1.0)
    span = RING_R1 - RING_R0
    opac = g.ramp(t, [((rr - RING_R0) / span, o) for rr, o in RING_OPACITY])
    col = g.ramp(t, [((rr - RING_R0) / span, c) for rr, c in RING_COLOR])
    fine = g.noise(None, 150.0, detail=4.0, rough=0.75, w=r, dims="1D")
    med = g.noise(None, 34.0, detail=2.0, rough=0.6, w=r, dims="1D")
    ringlets = g.sum(g.mul(g.sub(fine, 0.5), 0.75), g.mul(g.sub(med, 0.5), 0.45))
    opac = g.sat(g.mul(opac, g.add(1.0, ringlets)))
    col = g.tint(col, g.madd(ringlets, 0.35, 1.0))
    # ice particles back-scatter strongly; a flat Lambert sheet lit at a grazing angle would
    # be far too dark, so the albedo is boosted to bring the B ring up to the globe's brightness
    lit = g.node("ShaderNodeBsdfDiffuse")
    g.put(lit.inputs["Color"], g.tint(col, RING_GAIN))
    back = g.node("ShaderNodeBsdfTranslucent")
    g.put(back.inputs["Color"], g.tint(col, 0.5))
    both = g.node("ShaderNodeAddShader")
    g.links.new(lit.outputs[0], both.inputs[0])
    g.links.new(back.outputs[0], both.inputs[1])
    clear = g.node("ShaderNodeBsdfTransparent")
    mixs = g.node("ShaderNodeMixShader")
    g.put(mixs.inputs[0], opac)
    g.links.new(clear.outputs[0], mixs.inputs[1])
    g.links.new(both.outputs[0], mixs.inputs[2])
    g.links.new(mixs.outputs[0], out.inputs["Surface"])
    return mat


def mat_sun(gran_scale, spots=True, gain=1.0, placed=()):
    """Emissive photosphere with limb darkening.  Returns (material, on_frame(i, n))."""
    mat, g, out = new_material("Sun")
    breath = g.node("ShaderNodeValue")
    wtime = g.node("ShaderNodeValue")
    breath.outputs[0].default_value = 1.0
    inten = tex_sun(g, g.object_coords(), breath.outputs[0], wtime.outputs[0], gran_scale, spots,
                    placed)
    geo = g.node("ShaderNodeNewGeometry")
    mu = g.sat(g.v("DOT_PRODUCT", geo.outputs["Normal"], geo.outputs["Incoming"]))
    limb = g.madd(g.pow(mu, 0.60), 0.86, 0.14)                              # limb darkening
    heat = g.ramp(g.prod(inten, limb, gain), SUN_HEAT, "EASE")
    em = g.node("ShaderNodeEmission")
    g.put(em.inputs["Color"], heat)
    g.put(em.inputs["Strength"], 1.0)
    g.links.new(em.outputs[0], out.inputs["Surface"])
    radius = 0.30 / gran_scale       # radius of the loop through noise space (in lookup units)

    def on_frame(i, n):
        th = 2 * PI * i / n
        breath.outputs[0].default_value = 1.0 + radius * math.cos(th)
        wtime.outputs[0].default_value = radius * math.sin(th)

    on_frame(0, N_FRAMES)
    return mat, on_frame


def mat_sun_glow(r_fade0, r_fade1, detail=False):
    """
    Camera-facing plane through the Sun's centre: soft corona / bloom outside the limb.
    Works in polar coordinates of the plane (radius in solar radii).  `detail` adds the
    close-up extras: spicule fuzz on the limb and faint streamers.
    """
    mat, g, out = new_material("SunGlow")
    px, _, pz = g.xyz(g.object_coords())
    r = g.m("SQRT", g.add(g.mul(px, px), g.mul(pz, pz)))
    alt = g.m("MAXIMUM", g.sub(r, 1.0), 0.0)
    dirv = g.vec(g.div(px, r), g.div(pz, r), 0.0)                 # seamless angular coordinate
    streams = g.noise(g.v("ADD", g.v("SCALE", dirv, s=2.6), g.vec(0.0, 0.0, g.mul(alt, 0.8))),
                      1.0, detail=3.0, rough=0.6)
    inner = g.mul(g.m("EXPONENT", g.div(alt, -0.011)), 0.48)
    mid = g.mul(g.m("EXPONENT", g.div(alt, -0.048)), 0.34)
    outer = g.prod(g.m("EXPONENT", g.div(alt, -0.160)), 0.20, g.madd(streams, 1.3, 0.35))
    glow = g.sum(inner, mid, outer)
    if detail:
        # spicule forest: thin radial jets of varying height standing on the limb
        j1 = g.noise(g.v("SCALE", dirv, s=520.0), 1.0, detail=2.0, rough=0.7)
        j2 = g.noise(g.v("SCALE", dirv, s=150.0), 1.0, detail=3.0, rough=0.7)
        h1 = g.madd(g.pow(j1, 2.0), 0.022, 0.0015)
        h2 = g.madd(g.pow(g.smooth(j2, 0.45, 0.85), 2.0), 0.050, 0.0)
        jets = g.m("MAXIMUM", g.smooth(alt, h1, g.mul(h1, 0.15)),
                   g.mul(g.smooth(alt, h2, g.mul(h2, 0.10)), 0.8))
        glow = g.add(glow, g.mul(jets, 0.42))
        phi = g.m("ARCTAN2", px, pz)                       # angle along the limb, 0 = top
        wisp = g.snoise(g.vec(g.mul(px, 30.0), g.mul(pz, 30.0), 0.0), 1.0, detail=5.0, rough=0.68)
        knots = g.noise(g.vec(g.mul(px, 85.0), g.mul(pz, 85.0), 3.0), 1.0, detail=3.0, rough=0.7)
        for phi0, half, height, strands, lean, gain in SUN_PROMINENCES:
            # arches: thin elliptical loops rooted on the limb, leaning, several strands of
            # different size and brightness, torn and knotted by noise
            s_ = g.sub(g.div(g.sub(phi, phi0), half), g.mul(g.div(alt, height), lean))
            e = g.add(g.m("SQRT", g.add(g.mul(s_, s_), g.pow(g.div(alt, height), 2.0))),
                      g.mul(wisp, 0.19))
            arch = 0.0
            for k in range(strands):
                arch = g.m("MAXIMUM", arch, g.mul(g.gauss(g.mul(e, (1.0, 1.33, 1.82)[k]), 1.0, 0.07),
                                                 (1.0, 0.72, 0.5)[k]))
            arch = g.prod(arch, g.madd(knots, 1.25, 0.25), g.smooth(alt, 0.0, 0.004))
            glow = g.add(glow, g.mul(arch, gain))
    glow = g.mul(glow, g.smooth(r, r_fade1, r_fade0))
    alpha = g.sat(glow)
    # colours stay below the limb's own brightness so the disc edge melts into the glow
    col = g.ramp(glow, [(0.00, (0.95, 0.15, 0.008)), (0.35, (1.00, 0.22, 0.014)),
                        (0.80, (1.00, 0.31, 0.026)), (1.30, (1.00, 0.44, 0.060))])
    em = g.node("ShaderNodeEmission")
    g.put(em.inputs["Color"], col)
    g.put(em.inputs["Strength"], 1.0)
    clear = g.node("ShaderNodeBsdfTransparent")
    mixs = g.node("ShaderNodeMixShader")
    g.put(mixs.inputs[0], alpha)
    g.links.new(clear.outputs[0], mixs.inputs[1])
    g.links.new(em.outputs[0], mixs.inputs[2])
    g.links.new(mixs.outputs[0], out.inputs["Surface"])
    return mat


# ======================================================================================
# Assets
# ======================================================================================
def tight_width(extent_units, width_px):
    """World width of the frame so that +-extent_units fills it minus the pixel margin."""
    return 2.0 * extent_units * width_px / (width_px - 2.0 * MARGIN_PX)


class Asset:
    def __init__(self, name, scene, size, radius_px, spin=(), rot0=0.0, on_frame=None, meta=None):
        self.name, self.scene, self.size, self.radius_px = name, scene, size, radius_px
        self.spin, self.rot0, self.on_frame = list(spin), rot0, on_frame
        self.meta = meta or {}

    def set_frame(self, i, n=N_FRAMES):
        ang = math.radians(self.rot0) + 2 * PI * i / n      # prograde: features drift left -> right
        for ob in self.spin:
            ob.rotation_euler[2] = ang
        if self.on_frame:
            self.on_frame(i, n)


def build_moon(args):
    W = H = 640
    scene = setup_scene(W, H, args.samples, args.denoise)
    width = tight_width(1.0, W)
    add_camera(scene, width)
    add_sunlight(scene, 5.4)
    globe = add_sphere(scene, "Moon", material=mat_moon(args, bump_distance=0.025))
    return Asset("moon", scene, (W, H), W / width, spin=[globe], rot0=-8.0,
                 meta={"equator": "horizontal through the centre"})


MARS_AIR = dict(tau=0.022, col_thin=(0.60, 0.50, 0.44, 1.0), col_thick=(0.78, 0.76, 0.80, 1.0),
                strength=0.80)
EARTH_AIR = dict(tau=0.080, col_thin=(0.10, 0.30, 1.00, 1.0), col_thick=(0.34, 0.60, 1.00, 1.0),
                 strength=1.10)


def build_mars(args):
    W = H = 640
    shell = 0.010
    scene = setup_scene(W, H, args.samples, args.denoise)
    width = tight_width(1.0 + shell, W)
    add_camera(scene, width)
    add_sunlight(scene, 4.7)
    globe = add_sphere(scene, "Mars", material=mat_rocky("Mars", "mars", args, bump_distance=0.012,
                                                         veil=MARS_AIR))
    add_limb_glow(scene, shell, 0.003, (0.78, 0.76, 0.80, 1.0), strength=0.8, rim=0.45)
    return Asset("mars", scene, (W, H), W / width, spin=[globe], rot0=20.0,
                 meta={"equator": "horizontal through the centre"})


def build_earth(args):
    W = H = 640
    shell = 0.020
    scene = setup_scene(W, H, args.samples, args.denoise)
    width = tight_width(1.0 + shell, W)
    add_camera(scene, width)
    add_sunlight(scene, 4.6)
    globe = add_sphere(scene, "Earth", material=mat_earth_surface(args))
    clouds = add_sphere(scene, "EarthClouds", radius=1.006, material=mat_earth_clouds(args))
    add_limb_glow(scene, shell, 0.0048, (0.34, 0.60, 1.00, 1.0), strength=1.10, rim=0.95)
    return Asset("earth", scene, (W, H), W / width, spin=[globe, clouds],
                 rot0=-90.0 - EARTH_HERO_LON,
                 meta={"equator": "horizontal through the centre",
                       "note": "blue atmosphere glow extends ~2 % beyond the solid radius"})


def build_jupiter(args):
    W = H = 640
    scene = setup_scene(W, H, args.samples, args.denoise)
    width = tight_width(1.0, W)
    add_camera(scene, width)
    add_sunlight(scene, 4.5)
    globe = add_sphere(scene, "Jupiter", material=mat_gas("Jupiter", "jupiter", args))
    globe.scale = (1.0, 1.0, 0.935)          # oblate: polar radius 6.5 % shorter
    return Asset("jupiter", scene, (W, H), W / width, spin=[globe], rot0=-24.0,
                 meta={"equator": "horizontal through the centre", "polar_radius_ratio": 0.935})


SATURN_OPEN_DEG = 24.0      # ring opening angle: north pole tipped towards the camera
SATURN_ROLL_DEG = -8.0      # roll in the image plane (negative: pole leans towards the light)


def build_saturn(args):
    W, H = 900, 640
    scene = setup_scene(W, H, args.samples, args.denoise)
    B, roll = math.radians(SATURN_OPEN_DEG), math.radians(SATURN_ROLL_DEG)
    a, bq = RING_R1 - 0.02, (RING_R1 - 0.02) * math.sin(B)
    half_w = math.sqrt((a * math.cos(roll)) ** 2 + (bq * math.sin(roll)) ** 2)
    half_h = max(math.sqrt((a * math.sin(roll)) ** 2 + (bq * math.cos(roll)) ** 2), 1.0)
    px_per_unit = min((W / 2 - MARGIN_PX) / half_w, (H / 2 - MARGIN_PX) / half_h)
    add_camera(scene, W / px_per_unit)
    add_sunlight(scene, 4.8)
    tilt = add_object(scene, "SaturnTilt", None)
    tilt.rotation_euler = (B, roll, 0.0)
    globe = add_sphere(scene, "Saturn", material=mat_gas("Saturn", "saturn", args))
    globe.scale = (1.0, 1.0, 0.902)          # the most oblate planet
    globe.parent = tilt
    rings = add_annulus(scene, "Rings", RING_R0, RING_R1, material=mat_rings())
    rings.parent = tilt
    return Asset("saturn", scene, (W, H), px_per_unit, spin=[globe], rot0=0.0,
                 meta={"ring_opening_deg": SATURN_OPEN_DEG, "roll_deg": SATURN_ROLL_DEG,
                       "ring_outer_radius_px": round(RING_R1 * px_per_unit, 1),
                       "polar_radius_ratio": 0.902})


SUN_DISC_FRACTION = 0.80    # disc diameter / frame width in the turntable (rest = glow)


def build_sun(args):
    W = H = 640
    scene = setup_scene(W, H, args.sun_samples, denoise=False)
    width = 2.0 / SUN_DISC_FRACTION
    add_camera(scene, width)
    mat, on_frame = mat_sun(gran_scale=62.0)
    add_sphere(scene, "Sun", material=mat)
    edge = width / 2.0
    add_plane_xz(scene, "SunGlow", 2.0, 2.0, material=mat_sun_glow(1.0 + (edge - 1.0) * 0.45, edge * 0.985))
    return Asset("sun", scene, (W, H), W / width, on_frame=on_frame,
                 meta={"note": "disc is 80 % of the frame; the rest is a soft glow that fades "
                               "to zero alpha at the frame edge. No rotation: 48-frame seamless "
                               "granulation loop."})


# prominences on the limb close-up: (angle from the top in rad, half-width in rad,
# height in solar radii, strands, sideways lean, brightness)
SUN_PROMINENCES = [(-0.150, 0.040, 0.052, 3, 0.30, 0.85), (0.215, 0.020, 0.024, 2, -0.25, 0.60)]
SUN_LIMB_RADIUS_PX = 1600.0   # apparent solar radius in the 1080x1920 still
SUN_LIMB_TOP_FRAC = 1.0 / 3   # top of the limb arc sits one third up the frame


def build_sun_limb(args):
    W, H = 1080, 1920
    scene = setup_scene(W, H, args.limb_samples, denoise=False)
    px = SUN_LIMB_RADIUS_PX
    cz = 1.0 + (H / 2 - H * SUN_LIMB_TOP_FRAC) / px      # frame centre above the limb top
    add_camera(scene, W / px, centre=(0.0, cz))
    # one hand-placed active region, foreshortened near the limb, inside the frame
    group = Vector((0.13, -0.585, 0.800)).normalized()
    mat, on_frame = mat_sun(gran_scale=235.0, spots=True, placed=[(group, 0.011)])
    add_sphere(scene, "Sun", segments=512, rings=256, material=mat)
    top = cz + (H / 2) / px
    add_plane_xz(scene, "SunGlow", 4.0, 4.0, material=mat_sun_glow(1.0 + (top - 1.0) * 0.55, top * 1.0,
                                                               detail=True))
    return Asset("sun_limb", scene, (W, H), px, on_frame=on_frame,
                 meta={"limb_top_y_from_bottom_px": round(H * SUN_LIMB_TOP_FRAC),
                       "sun_centre_below_frame_bottom_px": round(px - H * SUN_LIMB_TOP_FRAC)})


BUILDERS = {"moon": build_moon, "mars": build_mars, "earth": build_earth, "jupiter": build_jupiter,
            "saturn": build_saturn, "sun": build_sun, "sun_limb": build_sun_limb}


# ======================================================================================
# Rendering
# ======================================================================================
def frame_path(out, name, i):
    if name == "sun_limb":
        return os.path.join(out, "sun_limb.png")
    return os.path.join(out, name, f"{i:04d}.png")


def render_asset(name, frames, args, stats):
    if name in TEXSETS and not args.direct:
        dt = bake_texset(name, args)
        stats.setdefault(name, {})["bake_s"] = round(dt, 1)
        log(f"[{name}] procedural maps {'baked in %.1fs' % dt if dt else 'found in cache'}")
    if name == "sun_limb":
        frames = [0]
    todo = [i for i in frames if not (args.resume and os.path.exists(frame_path(args.out, name, i)))]
    if not todo:
        log(f"[{name}] nothing to do")
        return
    t0 = time.time()
    asset = BUILDERS[name](args)
    set_output_png(asset.scene)
    os.makedirs(os.path.dirname(frame_path(args.out, name, 0)), exist_ok=True)
    times = []
    for i in todo:
        asset.set_frame(i)
        asset.scene.frame_set(i + 1)
        asset.scene.render.filepath = frame_path(args.out, name, i)
        t = time.time()
        with quiet(not args.verbose):
            bpy.ops.render.render(write_still=True)
        times.append(time.time() - t)
        log(f"[{name}] frame {i:04d}  {times[-1]:5.2f}s")
    st = stats.setdefault(name, {})
    st.update({"frames_rendered": len(todo), "first_frame_s": round(times[0], 2),
               "avg_frame_s": round(sum(times) / len(times), 2),
               "total_s": round(time.time() - t0, 1),
               "samples": asset.scene.cycles.samples,
               "denoised": bool(asset.scene.cycles.use_denoising)})
    args.manifest[name] = {
        "size": list(asset.size),
        "frames": 1 if name == "sun_limb" else N_FRAMES,
        "path": "sun_limb.png" if name == "sun_limb" else f"{name}/%04d.png",
        "body_radius_px": round(asset.radius_px, 2),
        "body_centre_px": [asset.size[0] / 2, asset.size[1] / 2] if name != "sun_limb" else None,
        **asset.meta,
    }


def write_manifest(args):
    path = os.path.join(args.out, "manifest.json")
    data = {}
    if os.path.exists(path):
        try:
            with open(path) as fh:
                data = json.load(fh)
        except Exception:
            data = {}
    data.setdefault("assets", {}).update(args.manifest)
    data["lighting"] = {"phase_angle_deg": PHASE_DEG, "lit_fraction": round((1 + math.cos(_a)) / 2, 3),
                        "light_from": "front-left, %.0f deg above the equator" % LIGHT_ELEV_DEG}
    data["turntable"] = {"frames": N_FRAMES, "rotation": "360 deg, prograde (left to right), loops"}
    with open(path, "w") as fh:
        json.dump(data, fh, indent=1)


def write_times(args, stats, run_seconds):
    """render_times.json: per-asset timings (merged over partial runs) + their grand total."""
    path = os.path.join(args.out, "render_times.json")
    data = {}
    if os.path.exists(path):
        try:
            with open(path) as fh:
                data = {k: v for k, v in json.load(fh).items() if not k.startswith("_")}
        except Exception:
            data = {}
    for name, st in stats.items():
        if st.get("frames_rendered"):
            if not st.get("bake_s") and data.get(name, {}).get("bake_s"):
                st["bake_s"] = data[name]["bake_s"]          # cached this time: keep the cold figure
            data[name] = st
    data["_total_s"] = round(sum(v.get("bake_s", 0) + v.get("total_s", 0) for v in data.values()), 1)
    data["_last_run_s"] = round(run_seconds, 1)
    data["_note"] = ("per asset: bake_s = one-off procedural bake (cold cache), total_s = scene build "
                     "+ all frames; _total_s = sum over the assets listed (a full cold run)")
    with open(path, "w") as fh:
        json.dump(data, fh, indent=1)


def contact_sheet(out):
    """Frame 0 of every asset over a dark checker, with labels."""
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        log("contact sheet skipped: Pillow not installed (pip install pillow)")
        return None
    cell, pad, head = 640, 16, 44
    names = [n for n in ASSET_ORDER if n != "sun_limb"]
    limb_path = frame_path(out, "sun_limb", 0)
    cols, rows = 3, 2
    grid_w, grid_h = cols * (cell + pad) + pad, rows * (cell + head + pad) + pad
    limb_h = grid_h - 2 * pad - head
    limb_w = int(limb_h * 1080 / 1920)
    sheet_w = grid_w + (limb_w + pad if os.path.exists(limb_path) else 0)
    sheet = Image.new("RGBA", (sheet_w, grid_h), (0, 0, 0, 255))
    px = sheet.load()
    for yy in range(grid_h):                     # dark checker so alpha is visible
        for xx in range(sheet_w):
            px[xx, yy] = (17, 19, 24, 255) if ((xx // 20) + (yy // 20)) % 2 else (10, 11, 15, 255)
    draw = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.load_default(size=26)
    except TypeError:
        font = ImageFont.load_default()

    def paste(path, x, y, w, h, label):
        draw.text((x + 4, y + 6), label, fill=(235, 235, 235, 255), font=font)
        if not os.path.exists(path):
            draw.text((x + 4, y + head + 10), "(not rendered)", fill=(200, 80, 80, 255), font=font)
            return
        im = Image.open(path).convert("RGBA")
        s = min(w / im.width, h / im.height)
        im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
        sheet.alpha_composite(im, (x + (w - im.width) // 2, y + head + (h - im.height) // 2))

    for k, name in enumerate(names):
        cx = pad + (k % cols) * (cell + pad)
        cy = pad + (k // cols) * (cell + head + pad)
        p = frame_path(out, name, 0)
        size = ""
        if os.path.exists(p):
            with Image.open(p) as im:
                size = f"  {im.width}x{im.height}"
        paste(p, cx, cy, cell, cell, f"{name}/0000.png{size}")
    if os.path.exists(limb_path):
        paste(limb_path, grid_w, pad, limb_w, limb_h, "sun_limb.png  1080x1920")
    dst = os.path.join(out, "contact.png")
    sheet.convert("RGB").save(dst)
    return dst


def parse_frames(spec):
    frames = []
    for part in spec.split(","):
        part = part.strip()
        if "-" in part:
            a, b = part.split("-")
            frames += list(range(int(a), int(b) + 1))
        elif part:
            frames.append(int(part))
    return [f for f in frames if 0 <= f < N_FRAMES]


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=os.path.join(HERE, "assets"))
    ap.add_argument("--only", default="", help="comma list of assets (default: all)")
    ap.add_argument("--frames", default=f"0-{N_FRAMES - 1}")
    ap.add_argument("--test", action="store_true", help="only frame 0 of every asset")
    ap.add_argument("--resume", action="store_true", help="skip frames already on disk")
    ap.add_argument("--samples", type=int, default=8, help="planet samples per pixel")
    ap.add_argument("--sun-samples", type=int, default=6, help="sun turntable samples (emissive)")
    ap.add_argument("--limb-samples", type=int, default=16, help="sun_limb still samples")
    ap.add_argument("--no-denoise", dest="denoise", action="store_false")
    ap.add_argument("--direct", action="store_true", help="no bake: live procedural nodes")
    ap.add_argument("--bake-res", type=int, default=4096, help="equirect bake width (height = half)")
    ap.add_argument("--bake-samples", type=int, default=1)
    ap.add_argument("--rebake", action="store_true")
    ap.add_argument("--cache", default=os.path.join(tempfile.gettempdir(), "planets_bpy_cache"),
                    help="where baked EXR maps are kept (safe to delete)")
    ap.add_argument("--contact-only", action="store_true")
    ap.add_argument("--no-contact", action="store_true")
    ap.add_argument("--verbose", action="store_true", help="show Blender's render log")
    args = ap.parse_args(argv)
    args.baked, args.manifest = {}, {}
    global CFG
    CFG = args

    names = [n.strip() for n in args.only.split(",") if n.strip()] or list(ASSET_ORDER)
    for n in names:
        if n not in BUILDERS:
            ap.error(f"unknown asset '{n}' (choose from {', '.join(ASSET_ORDER)})")
    frames = [0] if args.test else parse_frames(args.frames)
    os.makedirs(args.out, exist_ok=True)
    stats = {}
    t_all = time.time()
    if not args.contact_only:
        log(f"Blender {bpy.app.version_string} | Cycles CPU | {os.cpu_count()} threads | "
            f"{args.samples} spp{' + OIDN' if args.denoise else ''} | "
            f"{'live procedural' if args.direct else 'baked procedural %d px' % args.bake_res}")
        for n in names:
            render_asset(n, frames, args, stats)
        write_manifest(args)
        log("timing: " + json.dumps(stats))
        write_times(args, stats, time.time() - t_all)
    if not args.no_contact:
        dst = contact_sheet(args.out)
        if dst:
            log(f"contact sheet: {dst}")
    log(f"done in {time.time() - t_all:.1f}s")


if __name__ == "__main__":
    main()
