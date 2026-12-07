import json, math, sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

W, H, FPS = 1080, 1920, 30
START, END = 0.03, 0.30
BLACK = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
BOLD = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
_fc = {}
def F(p, s):
    s = int(s)
    if (p, s) not in _fc: _fc[(p, s)] = ImageFont.truetype(p, s)
    return _fc[(p, s)]
WHITE = (255, 255, 255); GOLD = (255, 205, 90); CYAN = (90, 215, 255); GREY = (196, 204, 224); RED = (255, 96, 96); GREEN = (120, 235, 140); INK = (3, 5, 14)

def ease(x): x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)
def ramp(t, a, b): return min(max((t - a) / (b - a), 0.0), 1.0)
def lerp(a, b, u): return a + (b - a) * u
def eramp(t, a, b): return ease(ramp(t, a, b))

HERE = os.path.dirname(os.path.abspath(__file__))
AUD = json.load(open(os.path.join(HERE, 'aud.json'))); LINES = json.load(open(os.path.join(HERE, 'lines.json')))
# Clip placement. 'pause' = silence wanted between the last audible sample of one line and the first audible sample of the next.
# Each clip keeps its own quiet head/tail (nothing is trimmed here) and clips never overlap (>= 20 ms apart).
T0 = []; _t = START
for _i, a in enumerate(AUD):
    T0.append(_t)
    nxt_head = AUD[_i + 1]['head_q'] if _i + 1 < len(AUD) else 0.0
    _t = max(_t + a['dur'] + 0.02, _t + a['dur'] - a['tail_q'] + a['pause'] - nxt_head) if _i + 1 < len(AUD) else _t + a['dur']
TOTAL = _t + END
NFRAMES = int(round(TOTAL * FPS))
KEYS = [l['key'] for l in LINES]
def st(k): return T0[KEYS.index(k)]
def en(k): i = KEYS.index(k); return T0[i] + AUD[i]['dur']
def nx(k):
    i = KEYS.index(k); return T0[i + 1] if i + 1 < len(T0) else TOTAL
def L(k): return LINES[KEYS.index(k)]
def cur(t):
    k = 0
    for i, a in enumerate(T0):
        if t >= a - 0.06: k = i
    return KEYS[k]

# ---------------------------------------------------------------- text helpers
def text(im, xy, s, size, col=WHITE, font=BLACK, anchor='mm', stroke=None, alpha=1.0, stroke_col=INK):
    if alpha <= 0.004 or not s: return
    size = int(size)
    if stroke is None: stroke = max(4, size // 10)
    f = F(font, size); d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = d.textbbox(xy, s, font=f, anchor=anchor, stroke_width=stroke)
    x0, y0 = int(x0) - 2, int(y0) - 2
    lay = Image.new('RGBA', (int(x1) - x0 + 4, int(y1) - y0 + 4), (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((xy[0] - x0, xy[1] - y0), s, font=f, fill=tuple(col) + (255,), anchor=anchor, stroke_width=stroke, stroke_fill=tuple(stroke_col) + (255,))
    if alpha < 0.999: lay.putalpha(lay.getchannel('A').point(lambda v: int(v * alpha)))
    im.alpha_composite(lay, (max(-lay.width, x0), max(-lay.height, y0))) if (x0 >= 0 and y0 >= 0) else _comp_clip(im, lay, x0, y0)

def _comp_clip(im, lay, x0, y0):
    sx, sy = max(0, -x0), max(0, -y0)
    if sx >= lay.width or sy >= lay.height: return
    im.alpha_composite(lay.crop((sx, sy, lay.width, lay.height)), (max(0, x0), max(0, y0)))

def tw(s, size, font=BLACK): return F(font, int(size)).getlength(s)
def fit(s, size, maxw, font=BLACK):
    size = int(size)
    while size > 18 and F(font, size).getlength(s) > maxw: size -= 2
    return size
def wrap(s, size, maxw, font=BLACK):
    words = s.split(); out = []; line = ''
    for w_ in words:
        tryl = (line + ' ' + w_).strip()
        if F(font, int(size)).getlength(tryl) <= maxw or not line: line = tryl
        else: out.append(line); line = w_
    out.append(line); return out

def headline(im, t, key, y=250, size=96, col=WHITE, kcol=GREY, maxw=1000, pop=True, alpha=1.0, main=None, kicker=None, t0=None):
    """two-part screen text for line `key`: small kicker line(s) + big main line (the last one)"""
    s = L(key)['screen']; parts = s.split('\n')
    if main is not None: parts = ([kicker] if kicker else []) + [main]
    a = st(key) if t0 is None else t0
    p = 0.84 + 0.16 * ease(ramp(t, a - 0.04, a + 0.16)) if pop else 1.0
    yy_ = y
    for j, part in enumerate(parts):
        last = (j == len(parts) - 1)
        sz = size if last else int(size * 0.56)
        if last:
            lines = wrap(part, sz, maxw)
            if len(lines) > 2: sz = int(sz * 0.84); lines = wrap(part, sz, maxw)
        else: lines = [part]
        for ln in lines:
            s2 = fit(ln, int(sz * p), maxw); text(im, (540, yy_), ln, s2, col if last else kcol, alpha=alpha); yy_ += int(sz * 1.1)
        yy_ += 6
    return yy_

def subline(im, t, key, y=1258, size=31, col=GREY, s=None, t0=None, alpha=1.0):
    s = L(key)['sub'] if s is None else s
    if not s: return
    a = (st(key) if t0 is None else t0)
    al = ease(ramp(t, a + 0.12, a + 0.4)) * alpha
    lines = wrap(s, size, 990, BOLD)
    for j, ln in enumerate(lines):
        text(im, (540, y - (len(lines) - 1 - j) * int(size * 1.28)), ln, size, col, BOLD, stroke=5, alpha=al)

def pill(im, cx, cy, s, size, bg, fg=WHITE, alpha=1.0, pad=1.2):
    if alpha <= 0.004: return
    f = F(BLACK, int(size)); w = f.getlength(s) + size * pad; h = size * 1.7
    lay = Image.new('RGBA', (int(w) + 4, int(h) + 4), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.rounded_rectangle((1, 1, w + 1, h + 1), h / 2, fill=tuple(bg) + (int(238 * alpha),))
    _comp_clip(im, lay, int(cx - w / 2 - 1), int(cy - h / 2 - 1)); text(im, (cx, cy), s, size, fg, BLACK, stroke=0, alpha=alpha)

def fade(spr, a):
    if a >= 0.999: return spr
    s = spr.copy(); s.putalpha(s.getchannel('A').point(lambda v: int(v * a))); return s

def paste_c(im, spr, cx, cy, alpha=1.0):
    if alpha <= 0.004: return
    _comp_clip(im, fade(spr, alpha), int(round(cx - spr.width / 2)), int(round(cy - spr.height / 2)))

def ring(im, cx, cy, r, col=GOLD, width=5, alpha=1.0):
    if alpha <= 0.004 or r < 2: return
    r = float(r); s = int(2 * r + width * 2 + 6)
    lay = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); c = s / 2
    d.ellipse((c - r - 2, c - r - 2, c + r + 2, c + r + 2), outline=INK + (int(200 * alpha),), width=width + 4)
    d.ellipse((c - r, c - r, c + r, c + r), outline=tuple(col) + (int(255 * alpha),), width=width)
    _comp_clip(im, lay, int(cx - c), int(cy - c))

def rect_a(im, box, col, alpha, radius=0, outline=None, owidth=2):
    x0, y0, x1, y1 = [int(v) for v in box]
    if x1 <= x0 or y1 <= y0 or alpha <= 0.004: return
    lay = Image.new('RGBA', (x1 - x0, y1 - y0), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((0, 0, x1 - x0 - 1, y1 - y0 - 1), radius, fill=tuple(col) + (int(255 * alpha),), outline=(tuple(outline) + (int(255 * alpha),)) if outline else None, width=owidth)
    _comp_clip(im, lay, x0, y0)

_cache = {}
def sp(key, fn):
    if key not in _cache: _cache[key] = fn()
    return _cache[key]
def load(name, mode='RGB'): return sp(('ld', name, mode), lambda: Image.open(os.path.join(HERE, 'assets', name)).convert(mode))

def scrim(h, top=True, strength=200):
    def mk():
        a = np.linspace(1, 0, h) ** 1.5 if top else np.linspace(0, 1, h) ** 1.5
        arr = np.zeros((h, W, 4), np.uint8); arr[..., 2] = 8; arr[..., 3] = (a * strength).astype(np.uint8)[:, None]
        return Image.fromarray(arr, 'RGBA')
    return sp(('scrim', h, top, strength), mk)
