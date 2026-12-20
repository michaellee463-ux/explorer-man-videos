"""Shared constants, the narration timeline and drawing helpers (1920x1080, 30 fps)."""
import json, math, sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

W, H, FPS = 1920, 1080, 30
START, END = 0.03, 1.10
BLACK = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
BOLD = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
SEMI = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
_fc = {}
def F(p, s):
    s = int(s)
    if (p, s) not in _fc: _fc[(p, s)] = ImageFont.truetype(p, s)
    return _fc[(p, s)]
WHITE = (255, 255, 255); GOLD = (255, 205, 90); CYAN = (90, 215, 255); GREY = (196, 204, 224); RED = (255, 96, 96); GREEN = (110, 235, 140); INK = (3, 5, 14)
PURPLE = (190, 140, 255); ORANGE = (255, 150, 70); DIM = (120, 130, 156)

def ease(x): x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)
def ramp(t, a, b): return min(max((t - a) / (b - a), 0.0), 1.0)
def lerp(a, b, u): return a + (b - a) * u
def eramp(t, a, b): return ease(ramp(t, a, b))

HERE = os.path.dirname(os.path.abspath(__file__))
AUD = json.load(open(os.path.join(HERE, 'aud.json'))); LINES = json.load(open(os.path.join(HERE, 'lines.json')))
# Clip placement. 'pause' = silence wanted between the last audible sample of one line and the first audible sample of the next.
# Each clip keeps its own quiet head/tail and clips never overlap (>= 20 ms apart).
T0 = []; _t = START
for _i, a in enumerate(AUD):
    T0.append(_t)
    nxt_head = AUD[_i + 1]['head_q'] if _i + 1 < len(AUD) else 0.0
    _t = max(_t + a['dur'] + 0.02, _t + a['dur'] - a['tail_q'] + a['pause'] - nxt_head) if _i + 1 < len(AUD) else _t + a['dur']
TOTAL = _t + END
NFRAMES = int(round(TOTAL * FPS))
KEYS = [l['key'] for l in LINES]
def st(k): return T0[KEYS.index(k)]
def en(k): i = KEYS.index(k); return T0[i] + AUD[i]['dur'] - AUD[i]['tail_q']       # end of audible speech
def nx(k):
    i = KEYS.index(k); return T0[i + 1] if i + 1 < len(T0) else TOTAL
def L(k): return LINES[KEYS.index(k)]
CHAPTERS = [(l['ch'], T0[i]) for i, l in enumerate(LINES) if l.get('ch')]

# ---------------------------------------------------------------- text helpers
def text(im, xy, s, size, col=WHITE, font=BLACK, anchor='mm', stroke=None, alpha=1.0, stroke_col=INK):
    if alpha <= 0.004 or not s: return
    size = int(size)
    if stroke is None: stroke = max(3, size // 12)
    f = F(font, size); d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = d.textbbox(xy, s, font=f, anchor=anchor, stroke_width=stroke)
    x0, y0 = int(x0) - 2, int(y0) - 2
    lay = Image.new('RGBA', (int(x1) - x0 + 4, int(y1) - y0 + 4), (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((xy[0] - x0, xy[1] - y0), s, font=f, fill=tuple(col) + (255,), anchor=anchor, stroke_width=stroke, stroke_fill=tuple(stroke_col) + (255,))
    if alpha < 0.999: lay.putalpha(lay.getchannel('A').point(lambda v: int(v * alpha)))
    _comp_clip(im, lay, x0, y0)

def _comp_clip(im, lay, x0, y0):
    x0 = int(x0); y0 = int(y0)
    sx, sy = max(0, -x0), max(0, -y0)
    ex, ey = min(lay.width, im.width - x0), min(lay.height, im.height - y0)
    if sx >= ex or sy >= ey: return
    if sx or sy or ex < lay.width or ey < lay.height: lay = lay.crop((sx, sy, ex, ey))
    im.alpha_composite(lay, (max(0, x0), max(0, y0)))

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

def pill(im, cx, cy, s, size, bg, fg=WHITE, alpha=1.0, pad=1.2, font=BLACK, anchor='m'):
    if alpha <= 0.004: return 0
    f = F(font, int(size)); w = f.getlength(s) + size * pad; h = size * 1.7
    if anchor == 'l': cx = cx + w / 2
    if anchor == 'r': cx = cx - w / 2
    lay = Image.new('RGBA', (int(w) + 4, int(h) + 4), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.rounded_rectangle((1, 1, w + 1, h + 1), h / 2, fill=tuple(bg) + (int(240 * alpha),))
    _comp_clip(im, lay, int(cx - w / 2 - 1), int(cy - h / 2 - 1)); text(im, (cx, cy), s, size, fg, font, stroke=0, alpha=alpha)
    return w

def fade(spr, a):
    if a >= 0.999: return spr
    s = spr.copy(); s.putalpha(s.getchannel('A').point(lambda v: int(v * a))); return s

def paste_c(im, spr, cx, cy, alpha=1.0):
    if alpha <= 0.004: return
    _comp_clip(im, fade(spr, alpha), int(round(cx - spr.width / 2)), int(round(cy - spr.height / 2)))

def ring(im, cx, cy, r, col=GOLD, width=5, alpha=1.0, dash=0):
    if alpha <= 0.004 or r < 2: return
    r = float(r); s = int(2 * r + width * 2 + 6)
    lay = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); c = s / 2
    if dash:
        n = max(8, int(2 * math.pi * r / dash / 2))
        for i in range(n):
            a0 = 360 * i / n; d.arc((c - r, c - r, c + r, c + r), a0, a0 + 180 / n, fill=tuple(col) + (int(255 * alpha),), width=width)
    else:
        d.ellipse((c - r, c - r, c + r, c + r), outline=tuple(col) + (int(255 * alpha),), width=width)
    _comp_clip(im, lay, int(cx - c), int(cy - c))

def rect_a(im, box, col, alpha, radius=0, outline=None, owidth=2):
    x0, y0, x1, y1 = [int(v) for v in box]
    if x1 <= x0 or y1 <= y0 or alpha <= 0.004: return
    lay = Image.new('RGBA', (x1 - x0, y1 - y0), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((0, 0, x1 - x0 - 1, y1 - y0 - 1), radius, fill=(tuple(col) + (int(255 * alpha),)) if col else None, outline=(tuple(outline) + (int(255 * alpha),)) if outline else None, width=owidth)
    _comp_clip(im, lay, x0, y0)

def line_a(im, pts, col, width=4, alpha=1.0):
    if alpha <= 0.004: return
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]; m = width + 4
    x0, y0 = int(min(xs)) - m, int(min(ys)) - m; x1, y1 = int(max(xs)) + m, int(max(ys)) + m
    lay = Image.new('RGBA', (max(1, x1 - x0), max(1, y1 - y0)), (0, 0, 0, 0))
    ImageDraw.Draw(lay).line([(p[0] - x0, p[1] - y0) for p in pts], fill=tuple(col) + (int(255 * alpha),), width=width, joint='curve')
    _comp_clip(im, lay, x0, y0)

def disc(im, cx, cy, r, col, alpha=1.0):
    if alpha <= 0.004 or r <= 0.2: return
    ss = 4; s = int(2 * r + 6); lay = Image.new('L', (s * ss, s * ss), 0)
    ImageDraw.Draw(lay).ellipse(((s / 2 - r) * ss, (s / 2 - r) * ss, (s / 2 + r) * ss, (s / 2 + r) * ss), fill=int(255 * alpha))
    lay = lay.resize((s, s), Image.LANCZOS); col_im = Image.new('RGBA', (s, s), tuple(col) + (0,)); col_im.putalpha(lay)
    _comp_clip(im, col_im, int(round(cx - s / 2)), int(round(cy - s / 2)))

_cache = {}
def sp(key, fn):
    if key not in _cache: _cache[key] = fn()
    return _cache[key]
def load(name, mode='RGB'): return sp(('ld', name, mode), lambda: Image.open(os.path.join(HERE, 'assets', name)).convert(mode))
def scaled(name, w, mode='RGBA'):
    w = int(w)
    def mk():
        im = load(name, mode); return im.resize((w, max(1, int(round(im.height * w / im.width)))), Image.LANCZOS)
    return sp(('sc', name, w, mode), mk)

def scrim(h, top=True, strength=200, w=W):
    def mk():
        a = np.linspace(1, 0, h) ** 1.5 if top else np.linspace(0, 1, h) ** 1.5
        arr = np.zeros((h, w, 4), np.uint8); arr[..., 2] = 8; arr[..., 3] = (a * strength).astype(np.uint8)[:, None]
        return Image.fromarray(arr, 'RGBA')
    return sp(('scrim', h, top, strength, w), mk)

def kenburns(name, t, t0, t1, z0=1.0, z1=1.08, cx0=0.5, cy0=0.5, cx1=0.5, cy1=0.5):
    """Slow push/pan on a full-frame picture (the picture is at least W x H). Returns an RGBA frame."""
    src = load(name, 'RGB'); u = ramp(t, t0, t1); z = lerp(z0, z1, u); cx = lerp(cx0, cx1, u) * src.width; cy = lerp(cy0, cy1, u) * src.height
    base_s = max(W / src.width, H / src.height); cw = W / (base_s * z); chh = H / (base_s * z)
    x0 = min(max(cx - cw / 2, 0), src.width - cw); y0 = min(max(cy - chh / 2, 0), src.height - chh)
    return src.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + chh)).convert('RGBA')

if __name__ == '__main__':
    print('TOTAL', round(TOTAL, 2), 's =', f'{int(TOTAL // 60)}:{TOTAL % 60:05.2f}', 'frames', NFRAMES)
    for k, t0, a in zip(KEYS, T0, AUD): print(f'{k:9s} {t0:7.2f}  {int(t0 // 60)}:{t0 % 60:05.2f}   dur {a["dur"]:.2f}   words {len(L(k)["say"].split())}')
    print('chapters'); [print(f'  {int(t // 60)}:{int(t % 60):02d} {c}') for c, t in CHAPTERS]
