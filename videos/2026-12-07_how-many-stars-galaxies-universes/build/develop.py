"""Develop scene-linear float renders (.npy from bl_common.render_np) to sRGB images: bloom + filmic-style tone curve."""
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter

def blur(a, sigma):
    """Gaussian blur of a float (H,W,C) array (per channel)."""
    return gaussian_filter(a, sigma=(sigma, sigma, 0), mode='constant')

def tonemap(lin, exposure=1.0, bloom=((3, 0.35), (12, 0.25), (40, 0.18)), gamma=2.2, sat=1.0):
    x = lin[..., :3].astype(np.float32) * exposure
    acc = x.copy()
    for s, wgt in bloom: acc += blur(np.minimum(x, 8.0), s) * wgt
    y = 1.0 - np.exp(-acc)                         # soft shoulder, keeps hue
    if sat != 1.0:
        l = y.mean(2, keepdims=True); y = np.clip(l + (y - l) * sat, 0, 1)
    return np.clip(y, 0, 1) ** (1 / gamma)

def to_img(srgb): return Image.fromarray((srgb * 255 + 0.5).astype(np.uint8))
