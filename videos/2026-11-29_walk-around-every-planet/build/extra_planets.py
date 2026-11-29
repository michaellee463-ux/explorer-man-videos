"""Procedural turntables (numpy) for worlds not rendered in Blender: Pluto, Mercury, Venus, Uranus, Neptune.
Same framing/lighting convention as the Blender assets: 640x640 RGBA, body radius 314 px, light from front-left."""
import numpy as np, os
from PIL import Image
S, R, N = 640, 314.0, 48
rng = np.random.default_rng(3)
TW, TH = 1024, 512

def fbm(oct=6, seed=0, base=4):
    r = np.random.default_rng(seed); out = np.zeros((TH, TW))
    for o in range(oct):
        f = base * 2 ** o; g = r.standard_normal((f // 2 + 2, f + 1)); g[:, -1] = g[:, 0]
        im = np.array(Image.fromarray(g.astype(np.float32)).resize((TW, TH), Image.BICUBIC))
        out += im / 2 ** o
    out -= out.min(); return out / out.max()

lat = np.linspace(90, -90, TH)[:, None] * np.ones((1, TW)); lon = np.ones((TH, 1)) * np.linspace(-180, 180, TW)[None, :]
def blob(lat0, lon0, rlat, rlon):
    return np.exp(-(((lat - lat0) / rlat) ** 2 + ((lon - lon0) / rlon) ** 2))
def mix(c1, c2, t): return np.array(c1)[None, None] * (1 - t[..., None]) + np.array(c2)[None, None] * t[..., None]

def tex(name):
    n = fbm(seed=hash(name) % 1000)
    if name == 'mercury':
        t = mix((0.42, 0.40, 0.38), (0.62, 0.58, 0.54), n)
        cr = fbm(3, 11, 48); t *= (0.88 + 0.18 * np.clip((cr - 0.55) * 6, 0, 1))[..., None]
    elif name == 'venus':
        sw = fbm(5, 21, 3); band = 0.5 + 0.5 * np.sin(np.radians(lat) * 5 + sw * 4)
        t = mix((0.86, 0.78, 0.58), (0.97, 0.92, 0.78), 0.6 * band + 0.4 * n)
    elif name == 'uranus':
        band = 0.5 + 0.5 * np.sin(np.radians(lat) * 9 + n * 0.8)
        t = mix((0.62, 0.84, 0.88), (0.74, 0.91, 0.93), 0.5 * band + 0.5 * n)
    elif name == 'neptune':
        band = 0.5 + 0.5 * np.sin(np.radians(lat) * 7 + n * 2.0)
        t = mix((0.16, 0.30, 0.78), (0.33, 0.52, 0.92), 0.55 * band + 0.45 * n)
        t = t * (1 - 0.45 * blob(-20, 40, 7, 14))[..., None]
        t = t + 0.5 * blob(-28, 60, 2.5, 9)[..., None]
    elif name == 'pluto':
        t = mix((0.55, 0.45, 0.36), (0.80, 0.70, 0.58), n)
        heart = np.clip(blob(15, 0, 22, 26) + blob(5, 25, 14, 14), 0, 1)
        t = t * (1 - heart[..., None]) + np.array([0.95, 0.92, 0.88])[None, None] * heart[..., None]
        dark = blob(-12, -75, 10, 45) * (1 - heart)
        t = t * (1 - 0.6 * dark[..., None]) + np.array([0.30, 0.17, 0.12])[None, None] * 0.6 * dark[..., None]
    return np.clip(t, 0, 1)

yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
X = (xx + 0.5 - S / 2) / R; Y = -(yy + 0.5 - S / 2) / R; rr = X ** 2 + Y ** 2; inside = rr <= 1
Z = np.sqrt(np.clip(1 - rr, 0, 1))
L = np.array([-np.sin(np.radians(66)), np.sin(np.radians(14)), np.cos(np.radians(66))]); L /= np.linalg.norm(L)
lam = np.clip(X * L[0] + Y * L[1] + Z * L[2], 0, 1)
plat = np.degrees(np.arcsin(np.clip(Y, -1, 1)))
edge = np.clip((1 - np.sqrt(rr)) * R / 1.5, 0, 1)

def render(name, out):
    T = tex(name); os.makedirs(out, exist_ok=True)
    limb = 0.75 + 0.25 * Z if name in ('uranus', 'neptune', 'venus') else 1.0
    for f in range(N):
        plon = np.degrees(np.arctan2(X, Z)) + f * 7.5
        u = ((plon + 180) % 360 / 360 * (TW - 1)).astype(int); v = ((90 - plat) / 180 * (TH - 1)).astype(int)
        c = T[v, u] * (0.03 + 0.97 * lam[..., None] ** 0.9) * (limb if np.isscalar(limb) else limb[..., None])
        a = (edge * inside)[..., None]
        img = np.concatenate([np.clip(c, 0, 1), a], -1)
        Image.fromarray((img * 255).astype(np.uint8), 'RGBA').save(f'{out}/{f:04d}.png')

if __name__ == '__main__':
    for n in ('pluto', 'mercury', 'venus', 'uranus', 'neptune'):
        render(n, f'assets/{n}'); print(n)
