"""Turn a linear Blender render (raw/<name>.npy, premultiplied RGBA float) into an sRGB PNG sprite with straight alpha.
Bloom is added in linear light; glow outside the solid body gets alpha from its own brightness (so it composites like light).
Usage: python3 develop.py <name> [exposure] [bloom] [sigma_frac] [out_name]"""
import os, sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, 'raw'); OUT = os.path.join(HERE, 'assets')


def develop_array(a, exposure=1.0, bloom=0.0, sigma_frac=0.012, gamma=2.2, sat=1.0, bloom_thresh=0.0, shoulder=1.0, fade=None):
    a = a.astype(np.float32); rgb = np.clip(a[..., :3], 0, None) * exposure; al = np.clip(a[..., 3], 0, 1)
    if bloom > 0:
        sig = sigma_frac * a.shape[1]
        hi = np.clip(rgb - bloom_thresh, 0, None)
        b1 = gaussian_filter(hi, (sig, sig, 0)); b2 = gaussian_filter(hi, (sig * 4, sig * 4, 0))
        rgb = rgb + bloom * (b1 + 0.55 * b2)
    tm = 1 - np.exp(-rgb * shoulder)                      # soft shoulder, premultiplied
    if sat != 1.0:
        g = tm.mean(axis=2, keepdims=True); tm = np.clip(g + (tm - g) * sat, 0, 1)
    lum = tm.max(axis=2)
    al2 = np.clip(np.maximum(al, lum), 0, 1)
    if fade:                                              # glow must reach zero before the picture's border (no faint square)
        h, w = al2.shape; yy, xx = np.mgrid[0:h, 0:w]
        r = np.hypot((xx - (w - 1) / 2) / (w / 2), (yy - (h - 1) / 2) / (h / 2)); x = np.clip((r - fade[0]) / (fade[1] - fade[0]), 0, 1)
        al2 = al2 * (1 - x * x * (3 - 2 * x)).astype(np.float32)
    st = np.clip(tm / np.maximum(al2, 1e-4)[..., None], 0, 1) ** (1 / gamma)
    out = np.dstack([st, al2[..., None]])
    return (out * 255 + 0.5).astype(np.uint8)


def develop(name, out_name=None, **kw):
    a = np.load(os.path.join(RAW, name + '.npy'))
    im = Image.fromarray(develop_array(a, **kw), 'RGBA')
    os.makedirs(OUT, exist_ok=True); p = os.path.join(OUT, (out_name or name) + '.png'); im.save(p)
    return p


if __name__ == '__main__':
    n = sys.argv[1]; ex = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0; bl = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
    sf = float(sys.argv[4]) if len(sys.argv) > 4 else 0.012
    print(develop(n, sys.argv[5] if len(sys.argv) > 5 else None, exposure=ex, bloom=bl, sigma_frac=sf))
