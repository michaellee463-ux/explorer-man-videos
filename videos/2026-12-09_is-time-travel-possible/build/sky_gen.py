"""Procedural skies (NumPy): two equirectangular star/nebula maps for Blender (tex/sky_a.png = our side, tex/sky_b.png = the other
side of the wormhole) and flat 16:9 backdrops for the 2D scenes (assets/bg_*.jpg). Illustrations, not photographs."""
import numpy as np, os
from PIL import Image
from scipy.ndimage import gaussian_filter
HERE = os.path.dirname(os.path.abspath(__file__))

def fbm(h, w, rng, octaves=6, base=None, wrap=True, persistence=0.55):
    out = np.zeros((h, w), np.float32); amp = 1.0; sig = base or w / 6
    for o in range(octaves):
        n = rng.standard_normal((h, w)).astype(np.float32)
        n = gaussian_filter(n, sig, mode=('nearest', 'wrap') if wrap else 'reflect'); n /= (n.std() + 1e-9)
        out += amp * n; amp *= persistence; sig /= 2.0
    out -= out.min(); out /= out.max(); return out

def stars(h, w, rng, n, sphere=True, bright=1.0):
    im = np.zeros((h, w, 3), np.float32)
    if sphere:
        z = rng.uniform(-1, 1, n); lat = np.arcsin(z); x = rng.uniform(0, w, n); y = (0.5 - lat / np.pi) * h
    else:
        x = rng.uniform(0, w, n); y = rng.uniform(0, h, n)
    mag = rng.pareto(2.2, n) + 0.15; mag = np.clip(mag * 0.16 * bright, 0, 6.0)
    tint = rng.uniform(0, 1, n); col = np.stack([0.75 + 0.5 * tint, 0.85 + 0.1 * tint, 1.25 - 0.5 * tint], 1)
    xi = np.clip(x.astype(int), 0, w - 1); yi = np.clip(y.astype(int), 0, h - 1)
    np.add.at(im, (yi, xi), col * mag[:, None])
    big = mag > 1.2
    glow = np.zeros_like(im); np.add.at(glow, (yi[big], xi[big]), col[big] * mag[big, None])
    im += gaussian_filter(glow, (1.6, 1.6, 0)) * 5.0 + gaussian_filter(glow, (5, 5, 0)) * 9.0
    return im + gaussian_filter(im, (0.6, 0.6, 0)) * 0.8

def nebula(h, w, rng, cols, thr=0.52, gamma=1.6, strength=1.0, wrap=True, base=None):
    out = np.zeros((h, w, 3), np.float32)
    for c in cols:
        d = np.clip(fbm(h, w, rng, wrap=wrap, base=base) - thr, 0, None) / (1 - thr); d = d ** gamma
        fil = np.clip(1.0 - np.abs(fbm(h, w, rng, octaves=5, wrap=wrap, base=(base or w / 6) / 2) - 0.5) * 5.5, 0, 1) ** 2      # filaments
        out += (d * (0.55 + 0.9 * fil))[..., None] * np.array(c, np.float32)
    return out * strength

def tone(x, gamma=2.2): return (np.clip(1 - np.exp(-x), 0, 1) ** (1 / gamma) * 255 + 0.5).astype(np.uint8)

def equirect(name, seed, cols, nstars, core=None, strength=1.0, thr=0.52):
    h, w = 2048, 4096; rng = np.random.default_rng(seed)
    im = stars(h, w, rng, nstars) + nebula(h, w, rng, cols, thr=thr, strength=strength)
    if core is not None:                                   # a bright galaxy-like core at (u, v) with a dusty disc
        u, v, col = core; yy, xx = np.mgrid[0:h, 0:w]; dx = (xx - u * w) / w * 2 * np.pi; dy = (yy - (1 - v) * h) / h * np.pi
        ang = 0.5; a = dx * np.cos(ang) + dy * np.sin(ang); b = -dx * np.sin(ang) + dy * np.cos(ang)
        r2 = (a / 0.55) ** 2 + (b / 0.16) ** 2
        disc = np.exp(-r2 * 1.6) * (0.55 + 0.45 * fbm(h, w, rng, octaves=6, base=w / 40)) + 2.2 * np.exp(-(a * a + b * b) / 0.012)
        im += disc[..., None] * np.array(col, np.float32)
    Image.fromarray(tone(im)).save(os.path.join(HERE, 'tex', name)); print(name, im.mean())

def flat(name, seed, cols, nstars, strength=1.0, thr=0.55, vign=0.55, size=(2304, 1296)):
    w, h = size; rng = np.random.default_rng(seed)
    im = stars(h, w, rng, nstars, sphere=False) + nebula(h, w, rng, cols, thr=thr, strength=strength, wrap=False, base=w / 4)
    yy, xx = np.mgrid[0:h, 0:w]; r = np.hypot((xx - w / 2) / (w / 2), (yy - h / 2) / (h / 2))
    im *= (1 - vign * np.clip(r - 0.25, 0, 1) ** 1.4)[..., None]; im += np.array([0.010, 0.013, 0.030], np.float32)
    Image.fromarray(tone(im)).save(os.path.join(HERE, 'assets', name), quality=93); print(name)

if __name__ == '__main__':
    equirect('sky_a.png', 11, [(0.05, 0.12, 0.55), (0.32, 0.08, 0.50), (0.02, 0.30, 0.42)], 42000, strength=0.85, thr=0.56)
    equirect('sky_b.png', 23, [(1.30, 0.62, 0.16), (0.95, 0.22, 0.30), (0.25, 0.55, 0.85)], 90000, core=(0.25, 0.5, (2.6, 2.0, 1.25)), strength=1.5, thr=0.46)
    flat('bg_blue.jpg', 5, [(0.04, 0.10, 0.42), (0.20, 0.06, 0.36)], 5200, strength=0.7)
    flat('bg_deep.jpg', 6, [(0.03, 0.06, 0.22)], 4200, strength=0.45, thr=0.6)
    flat('bg_violet.jpg', 7, [(0.26, 0.07, 0.42), (0.05, 0.13, 0.42)], 4600, strength=0.75)
    flat('bg_warm.jpg', 8, [(0.42, 0.16, 0.06), (0.22, 0.05, 0.20)], 4200, strength=0.55, thr=0.58)
