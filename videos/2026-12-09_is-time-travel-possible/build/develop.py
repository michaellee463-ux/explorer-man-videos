"""Develop scene-linear float Blender renders (raw/<name>.npy) to sRGB pictures.
tonemap(): opaque frames (bloom + soft shoulder).  develop_array(): sprites with straight alpha (glow gets alpha from its brightness)."""
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter


def blur(a, sigma):
    return gaussian_filter(a, sigma=(sigma, sigma, 0), mode='constant')


def tonemap(lin, exposure=1.0, bloom=((3, 0.35), (12, 0.25), (40, 0.18)), gamma=2.2, sat=1.0):
    x = np.clip(lin[..., :3].astype(np.float32), 0, None) * exposure
    acc = x.copy()
    for s, wgt in bloom: acc += blur(np.minimum(x, 8.0), s) * wgt
    y = 1.0 - np.exp(-acc)
    if sat != 1.0:
        l = y.mean(2, keepdims=True); y = np.clip(l + (y - l) * sat, 0, 1)
    return np.clip(y, 0, 1) ** (1 / gamma)


def to_img(srgb): return Image.fromarray((srgb * 255 + 0.5).astype(np.uint8))


def develop_array(a, exposure=1.0, bloom=0.0, sigma_frac=0.012, gamma=2.2, sat=1.0, bloom_thresh=0.0, shoulder=1.0, fade=None):
    a = a.astype(np.float32); rgb = np.clip(a[..., :3], 0, None) * exposure; al = np.clip(a[..., 3], 0, 1)
    if bloom > 0:
        sig = sigma_frac * a.shape[1]
        hi = np.clip(rgb - bloom_thresh, 0, None)
        b1 = gaussian_filter(hi, (sig, sig, 0)); b2 = gaussian_filter(hi, (sig * 4, sig * 4, 0))
        rgb = rgb + bloom * (b1 + 0.55 * b2)
    tm = 1 - np.exp(-rgb * shoulder)
    if sat != 1.0:
        g = tm.mean(axis=2, keepdims=True); tm = np.clip(g + (tm - g) * sat, 0, 1)
    lum = tm.max(axis=2)
    al2 = np.clip(np.maximum(al, lum), 0, 1)
    if fade:
        h, w = al2.shape; yy, xx = np.mgrid[0:h, 0:w]
        r = np.hypot((xx - (w - 1) / 2) / (w / 2), (yy - (h - 1) / 2) / (h / 2)); x = np.clip((r - fade[0]) / (fade[1] - fade[0]), 0, 1)
        al2 = al2 * (1 - x * x * (3 - 2 * x)).astype(np.float32)
    st = np.clip(tm / np.maximum(al2, 1e-4)[..., None], 0, 1) ** (1 / gamma)
    out = np.dstack([st, al2[..., None]])
    return (out * 255 + 0.5).astype(np.uint8)
