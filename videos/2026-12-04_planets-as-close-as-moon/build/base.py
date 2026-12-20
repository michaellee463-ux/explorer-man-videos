import json, math, sys, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
START, END = 0.03, 0.12
BLACK = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
POP_B = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
_fc = {}
def F(p, s):
    if (p, s) not in _fc: _fc[(p, s)] = ImageFont.truetype(p, s)
    return _fc[(p, s)]
WHITE = (255, 255, 255); GOLD = (255, 205, 90); CYAN = (90, 215, 255); GREY = (190, 198, 218); RED = (255, 90, 90); GREEN = (120, 235, 140)

def ease(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)
def ramp(t, a, b): return min(max((t - a) / (b - a), 0), 1)
def lerp(a, b, u): return a + (b - a) * u

AUD = json.load(open('aud.json')); LINES = json.load(open('lines.json'))
T0 = []; _t = START
for a in AUD: T0.append(_t); _t += a['dur'] + a['pause']
TOTAL = _t + END
KEYS = [l['key'] for l in LINES]
def st(k): return T0[KEYS.index(k)]
def en(k): i = KEYS.index(k); return T0[i] + AUD[i]['dur']
def nx(k):
    i = KEYS.index(k); return T0[i + 1] if i + 1 < len(T0) else TOTAL
def cur(t):
    k = 0
    for i, a in enumerate(T0):
        if t >= a - 0.08: k = i
    return k

# ---------------------------------------------------------------- background
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
rng = np.random.default_rng(11); kk = (yy / H)[..., None]
BGA = np.array([0.008, 0.012, 0.04]) * (1 - kk) + np.array([0.025, 0.02, 0.07]) * kk
BGA = BGA + np.exp(-(((xx - 250) / 520) ** 2 + ((yy - 600) / 420) ** 2))[..., None] * np.array([0.07, 0.03, 0.11])
BGA = BGA + np.exp(-(((xx - 880) / 420) ** 2 + ((yy - 1500) / 360) ** 2))[..., None] * np.array([0.02, 0.05, 0.10])
for _ in range(1300):
    x, y = rng.integers(0, W), rng.integers(0, H); BGA[y, x] += rng.uniform(0.12, 0.7)
BG = Image.fromarray((np.clip(BGA, 0, 1) * 255).astype(np.uint8)).convert('RGBA')

# ---------------------------------------------------------------- text helpers
def text(im, xy, s, size, col=WHITE, font=BLACK, anchor='mm', stroke=None, alpha=1.0):
    if alpha <= 0.004 or not s: return
    if stroke is None: stroke = max(4, size // 10)
    f = F(font, size); d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = d.textbbox(xy, s, font=f, anchor=anchor, stroke_width=stroke)
    x0, y0 = int(x0) - 2, int(y0) - 2
    lay = Image.new('RGBA', (int(x1) - x0 + 4, int(y1) - y0 + 4), (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((xy[0] - x0, xy[1] - y0), s, font=f, fill=tuple(col) + (255,), anchor=anchor, stroke_width=stroke, stroke_fill=(3, 5, 14, 255))
    if alpha < 0.999: lay.putalpha(lay.getchannel('A').point(lambda v: int(v * alpha)))
    im.alpha_composite(lay, (x0, y0))

def fit(s, size, maxw, font=BLACK):
    while size > 20 and F(font, size).getlength(s) > maxw: size -= 2
    return size

def wrap(s, size, maxw, font=BLACK):
    words = s.split(); out = []; line = ''
    for w_ in words:
        tryl = (line + ' ' + w_).strip()
        if F(font, size).getlength(tryl) <= maxw or not line: line = tryl
        else: out.append(line); line = w_
    out.append(line); return out

def headline(im, t, key, y=300, size=92, col=WHITE, maxw=1000):
    """big screen text for the line `key`, popped in at its start"""
    s = LINES[KEYS.index(key)]['screen']
    a = st(key); pop = 0.82 + 0.18 * ease(ramp(t, a - 0.05, a + 0.17))
    parts = s.split('\n'); yy_ = y
    for j, p in enumerate(parts):
        sz = size if len(parts) == 1 or j == len(parts) - 1 else int(size * 0.56)
        lines = wrap(p, sz, maxw) if (len(parts) == 1 or j == len(parts) - 1) else [p]
        if len(lines) > 2: sz = int(sz * 0.85); lines = wrap(p, sz, maxw)
        c = col if (len(parts) == 1 or j == len(parts) - 1) else GREY
        for ln in lines:
            s2 = fit(ln, int(sz * pop), maxw); text(im, (540, yy_), ln, s2, c); yy_ += int(sz * 1.08)
        yy_ += 8
    return yy_

def subline(im, t, key, y, size=38, col=GREY):
    s = LINES[KEYS.index(key)]['sub']
    if not s: return
    al = ease(ramp(t, st(key) + 0.15, st(key) + 0.45))
    for j, ln in enumerate(wrap(s, size, 980, POP_B)):
        text(im, (540, y + j * int(size * 1.25)), ln, size, col, POP_B, stroke=4, alpha=al)

def pill(im, cx, cy, s, size, bg, fg=WHITE, alpha=1.0):
    if alpha <= 0.004: return
    d = ImageDraw.Draw(im); f = F(BLACK, size); w = f.getlength(s) + size * 1.2; h = size * 1.65
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), h / 2, fill=tuple(bg) + (int(235 * alpha),))
    im.alpha_composite(lay); text(im, (cx, cy), s, size, fg, BLACK, stroke=0, alpha=alpha)

def fade(spr, a):
    if a >= 0.999: return spr
    s = spr.copy(); s.putalpha(s.getchannel('A').point(lambda v: int(v * a))); return s

def paste_c(im, spr, cx, cy, alpha=1.0):
    if alpha <= 0.004: return
    im.alpha_composite(fade(spr, alpha), (int(cx - spr.width / 2), int(cy - spr.height / 2)))

_cache = {}
def sp(key, fn):
    if key not in _cache: _cache[key] = fn()
    return _cache[key]

def load(name): return sp(('ld', name), lambda: Image.open(f'assets/{name}').convert('RGBA'))
def scaled(name, w):
    w = max(2, int(w))
    def mk():
        im = load(name); bb = im.getchannel('A').point(lambda v: 255 if v > 128 else 0).getbbox(); im = im.crop(bb)  # size by the solid body, not its glow
        k = w / max(im.width, im.height)   # the larger dimension = equatorial diameter (or ring span)
        return im.resize((max(2, int(im.width * k)), max(2, int(im.height * k))), Image.LANCZOS)
    return sp(('sc', name, w), mk)

