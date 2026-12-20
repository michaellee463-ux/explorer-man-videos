"""Scene-linear render -> display image: soft multi-scale glow, faint space tint, filmic shoulder that keeps hue."""
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, gaussian_filter1d
W, H = 1080, 1920
_bg = None
def backdrop():
    global _bg
    if _bg is None:
        rng = np.random.default_rng(3); small = rng.normal(size=(24, 14, 3)); small = gaussian_filter(small, (3, 3, 0), mode='wrap')
        small = (small - small.min()) / (small.max() - small.min())
        up = np.stack([np.asarray(Image.fromarray(small[..., c].astype(np.float32), 'F').resize((W, H), Image.BICUBIC)) for c in range(3)], -1)
        yy = np.linspace(0, 1, H)[:, None, None]
        _bg = (np.clip(up, 0, 1) ** 2.0 * np.array([0.012, 0.008, 0.034]) + np.array([0.0012, 0.0016, 0.006]) * (0.4 + 0.6 * yy)).astype(np.float32)
    return _bg

def pool(x, k): h, w, c = x.shape; return x[:h - h % k, :w - w % k].reshape(h // k, k, w // k, k, c).mean((1, 3))
def up(x, size): return np.stack([np.asarray(Image.fromarray(np.ascontiguousarray(x[..., c]), 'F').resize(size, Image.BILINEAR)) for c in range(3)], -1)

def develop(lin, exposure=1.0, glow=1.0, glints=()):
    x = lin.astype(np.float32) * exposure
    src = np.minimum(x, 14.0); acc = x + backdrop()
    for k, sig, wgt in ((2, 1.6, 0.34), (4, 2.2, 0.30), (8, 3.0, 0.26), (16, 4.0, 0.22), (32, 4.0, 0.12)):
        acc += up(gaussian_filter(pool(src, k), (sig, sig, 0)), (W, H)) * (wgt * glow)
    # thin four-point glint centred on each star (positions come from the render's own projection)
    for (gx, gy, gcol, gamp) in glints:
        if gamp <= 0.01: continue
        L = 170; x0, x1 = int(max(0, gx - L)), int(min(W, gx + L + 1)); y0, y1 = int(max(0, gy - L)), int(min(H, gy + L + 1))
        if x1 <= x0 or y1 <= y0: continue
        dx = np.arange(x0, x1)[None, :] - gx; dy = np.arange(y0, y1)[:, None] - gy
        g = np.exp(-np.abs(dx) / 42.0) * np.exp(-(dy / 2.0) ** 2) + np.exp(-np.abs(dy) / 42.0) * np.exp(-(dx / 2.0) ** 2) + 0.30 * np.exp(-np.sqrt(dx * dx + dy * dy) / 26.0)
        acc[y0:y1, x0:x1] += (2.8 * gamp * glow) * g[..., None] * (0.6 * np.asarray(gcol, np.float32) + 0.4)
    m = np.maximum(acc.max(2, keepdims=True), 1e-6)
    y = 0.50 * (acc * ((1.0 - np.exp(-m)) / m)) + 0.50 * (1.0 - np.exp(-acc))        # half hue-preserving shoulder: hot cores go white, glow keeps its colour
    l = y.mean(2, keepdims=True); y = np.clip(l + (y - l) * 1.10, 0, 1)
    return (np.clip(y, 0, 1) ** (1 / 2.2) * 255 + 0.5).astype(np.uint8)
