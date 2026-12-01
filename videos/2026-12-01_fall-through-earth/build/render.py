"""Explorer Man Short (2026-12-01): How long to fall through the Earth (How Long #3).
python3 render.py frame T out.jpg | python3 render.py video A B out.mp4
All model numbers come from ../facts.md / ../compute_output.txt (1 light-year = 45 m)."""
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
        return im.resize((w, max(2, int(im.height * w / im.width))), Image.LANCZOS)
    return sp(('sc', name, w), mk)

def glow(r, col, power=2.2):
    r = max(2, int(r))
    def mk():
        n = 2 * r; y, x = np.mgrid[0:n, 0:n].astype(np.float32)
        q = np.sqrt((x - r) ** 2 + (y - r) ** 2) / r; a = np.clip(1 - q, 0, 1) ** power
        arr = np.zeros((n, n, 4), np.float32); arr[..., :3] = np.array(col) / 255; arr[..., 3] = a
        return Image.fromarray((arr * 255).astype(np.uint8), 'RGBA')
    return sp(('gl', r, col, power), mk)

def dot(im, x, y, r, col, alpha=1.0, outline=None):
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.ellipse((x - r, y - r, x + r, y + r), fill=tuple(col) + (int(255 * alpha),), outline=outline)
    im.alpha_composite(lay)


# ---------------------------------------------------------------- physics (PREM, same as ../compute.py)
def rho(rk):
    x = rk / 6371.0
    if rk < 1221.5: return 13.0885 - 8.8381 * x ** 2
    if rk < 3480.0: return 12.5815 - 1.2638 * x - 3.6426 * x ** 2 - 5.5281 * x ** 3
    if rk < 5701.0: return 7.9565 - 6.4761 * x + 5.5283 * x ** 2 - 3.0807 * x ** 3
    if rk < 5771.0: return 5.3197 - 1.4836 * x
    if rk < 5971.0: return 11.2494 - 8.0298 * x
    if rk < 6151.0: return 7.1089 - 3.8045 * x
    if rk < 6346.6: return 2.6910 + 0.6924 * x
    if rk < 6356.0: return 2.9
    if rk < 6368.0: return 2.6
    return 1.02
_r = np.linspace(0, 6371.0, 20001); _rm = _r * 1000; _d = np.array([rho(v) for v in _r]) * 1000
_dm = 4 * np.pi * _rm ** 2 * _d; _M = np.concatenate([[0], np.cumsum((_dm[1:] + _dm[:-1]) / 2 * np.diff(_rm))])
_g = np.where(_rm > 0, 6.674e-11 * _M / np.maximum(_rm, 1) ** 2, 0.0)
_w = np.concatenate([[0], np.cumsum(((_g[1:] + _g[:-1]) / 2 * np.diff(_rm))[::-1])])[::-1]; _v = np.sqrt(2 * _w)
def phys(depth):
    """depth along the tunnel 0..12742 km -> (speed km/s, gravity in g)"""
    rk = abs(6371.0 - depth); i = min(int(rk / 6371.0 * 20000), 20000)
    return _v[i] / 1000, _g[i] / _g[-1]

# ---------------------------------------------------------------- Earth still geometry (earth_bpy.py: 2000 px, ortho 2.30, az 28 deg)
EIMG = 2000; ER = EIMG / 2.30; ECOS = math.cos(math.radians(28))
def earth_img(): return load('earth_cut.png')
# view = (cx_e, cy_e, R_screen): which Earth-image point sits at screen (540, CY) and how big Earth's radius is on screen
CY = 1080
def place(view):
    cx, cy, rs = view; s = rs / ER
    return s, 540 - cx * s, CY - cy * s
def e2s(view, ex, ey):
    s, ox, oy = place(view); return ox + ex * s, oy + ey * s
def depth_to_e(depth):  # point on the polar axis, depth km from the north pole
    return EIMG / 2, EIMG / 2 - ER + depth / 6371.0 * ER
def draw_earth(im, view, alpha=1.0):
    s, ox, oy = place(view); src = earth_img()
    # crop the visible part of the source, then scale
    x0 = max(0, int(-ox / s) - 2); y0 = max(0, int(-oy / s) - 2); x1 = min(EIMG, int((W - ox) / s) + 2); y1 = min(EIMG, int((H - oy) / s) + 2)
    if x1 <= x0 or y1 <= y0: return
    crop = src.crop((x0, y0, x1, y1)); tw = max(1, int((x1 - x0) * s)); th = max(1, int((y1 - y0) * s))
    spr = crop.resize((tw, th), Image.BILINEAR if s > 1.2 else Image.LANCZOS)
    im.alpha_composite(fade(spr, alpha), (int(ox + x0 * s), int(oy + y0 * s)))

def tunnel(im, view, alpha=1.0, upto=None):
    (x0, y0) = e2s(view, *depth_to_e(0)); (x1, y1) = e2s(view, *depth_to_e(12742))
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    wpx = max(3, int(view[2] / 70))
    d.line((x0, y0, x1, y1), fill=(10, 14, 24, int(230 * alpha)), width=wpx + 6)
    d.line((x0, y0, x1, y1), fill=(120, 220, 255, int(200 * alpha)), width=max(2, wpx // 2))
    if upto is not None:
        yy_ = y0 + (y1 - y0) * upto / 12742
        d.line((x0, y0, x1, yy_), fill=(255, 235, 150, int(255 * alpha)), width=max(3, wpx // 2 + 2))
    im.alpha_composite(lay)

def person(im, x, y, size=34, alpha=1.0, flip=False):
    """simple glowing skydiver marker (not to scale)"""
    paste_c(im, glow(size * 1.6, (255, 240, 180)), x, y, 0.55 * alpha)
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); c = (255, 255, 255, int(255 * alpha)); k = size / 34
    sgn = -1 if flip else 1
    hx, hy = x, y - sgn * 16 * k
    d.ellipse((hx - 7 * k, hy - 7 * k, hx + 7 * k, hy + 7 * k), fill=c)
    d.line((x, y - sgn * 8 * k, x, y + sgn * 12 * k), fill=c, width=max(2, int(5 * k)))
    d.line((x - 14 * k, y - sgn * 14 * k, x, y - sgn * 2 * k, x + 14 * k, y - sgn * 14 * k), fill=c, width=max(2, int(4 * k)))
    d.line((x - 9 * k, y + sgn * 26 * k, x, y + sgn * 12 * k, x + 9 * k, y + sgn * 26 * k), fill=c, width=max(2, int(4 * k)))
    im.alpha_composite(lay)

# ---------------------------------------------------------------- timeline: depth of the faller and camera views
def keyed(t, pts):
    if t <= pts[0][0]: return pts[0][1]
    for (a, va), (b, vb) in zip(pts, pts[1:]):
        if t <= b:
            u = ease(ramp(t, a, b)) if isinstance(va, tuple) else ramp(t, a, b)
            if isinstance(va, tuple): return tuple(lerp(p, q, u) for p, q in zip(va, vb))
            return lerp(va, vb, u)
    return pts[-1][1]

def depth_at(t):
    if t >= st('share') - 0.1: return 0.0   # loop: back at the start
    pts = [(st('jump') + 0.15, 0.0), (st('kola'), 12.0), (st('togo') + 0.8, 120), (st('free'), 400), (st('weird'), 1400), (st('edge') + 0.6, 2891),
           (en('clock'), 2891), (st('tease'), 3100), (st('center') - 0.2, 6371), (st('heat'), 6500), (st('back'), 7000), (en('arrive'), 12742)]
    # speed-feel: interpolate linearly (no ease) so motion is continuous
    if t <= pts[0][0]: return 0.0
    for (a, va), (b, vb) in zip(pts, pts[1:]):
        if t <= b: return lerp(va, vb, ramp(t, a, b))
    return 12742.0

FULL = (1000, 1000, 480)
def view_at(t):
    if t >= st('share') - 0.1: return FULL
    def fol(d, rs, off=0.0):
        ex, ey = depth_to_e(d); return (ex, ey + off * ER, rs)
    dd = depth_at(t)
    pts = [(0, FULL), (st('jump'), FULL), (st('kola') + 0.4, fol(30, 1400, 0.25)), (st('free'), fol(500, 1200, 0.15)), (st('weird'), fol(1600, 900, 0.1)),
           (st('edge'), (1000, 1000 - 0.3 * ER, 640)), (en('clock'), (1000, 1000 - 0.3 * ER, 640)), (st('center') - 0.3, (1000, 1000, 980)),
           (en('heat'), (1000, 1000, 980)), (st('arrive'), fol(10500, 700, -0.1)), (en('arrive'), fol(12742, 700, -0.35)), (st('grab') + 0.6, FULL),
           (st('setup'), (1000, 1000, 400)), (st('bonus'), (1000, 1000, 400)), (st('share') - 0.1, FULL)]
    return keyed(t, pts)

# ---------------------------------------------------------------- HUD (bottom)
def hud(im, t):
    a = ease(ramp(t, st('jump'), st('jump') + 0.3)) * (1 - ease(ramp(t, st('setup') - 0.2, st('setup'))))
    if a <= 0: return
    d_ = depth_at(t); v, g = phys(d_)
    y = 1745; lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.rounded_rectangle((40, y - 85, 1040, y + 85), 34, fill=(6, 9, 22, int(215 * a)), outline=(90, 170, 230, int(200 * a)), width=4); im.alpha_composite(lay)
    cols = [('DISTANCE', f'{d_:,.0f} km', WHITE), ('SPEED', f'{v:.1f} km/s', CYAN), ('GRAVITY', f'{g:.2f} g', GOLD if g > 1.03 else GREEN)]
    tm = '≈13 MIN' if st('clock') - 0.1 <= t < nx('clock') else '?'
    cols.append(('TIME', tm, RED if tm == '?' else GOLD))
    for i, (lab, val, c) in enumerate(cols):
        x = 40 + 125 + i * 250
        text(im, (x, y - 38), lab, 26, GREY, POP_B, stroke=0, alpha=a)
        text(im, (x, y + 18), val, 46 if len(val) < 9 else 40, c, BLACK, stroke=4, alpha=a)

def labels_layers(im, view, alpha):
    if alpha <= 0: return
    for ry, lab, col in ((0.02, 'INNER CORE (solid)', (255, 240, 170)), (0.37, 'OUTER CORE (liquid)', (255, 190, 110)), (0.77, 'MANTLE', (255, 160, 120)), (0.985, 'CRUST', (230, 210, 170))):
        x, y = e2s(view, 1000 + 18, 1000 + ry * ER)
        text(im, (x, y), lab, 34 if lab != 'CRUST' else 28, col, POP_B, anchor='lm', stroke=5, alpha=alpha)

def ring(im, view, r, col, alpha=1.0, width=6):
    if alpha <= 0: return
    cx, cy = e2s(view, 1000, 1000); s = place(view)[0]
    rx, ry = r * ER * ECOS * s, r * ER * s
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).ellipse((cx - rx, cy - ry, cx + rx, cy + ry), outline=col + (int(255 * alpha),), width=width)
    im.alpha_composite(lay)

def bars(im, t, rows, y, alpha, title=None, maxv=None):
    """horizontal to-scale bars: rows = [(label, value, col, valtext)]"""
    if alpha <= 0: return
    maxv = maxv or max(r[1] for r in rows); h = 110 + 95 * len(rows)
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle((50, y, 1030, y + h), 30, fill=(6, 9, 22, int(225 * alpha)), outline=(255, 205, 90, int(200 * alpha)), width=4)
    im.alpha_composite(lay)
    if title: text(im, (540, y + 45), title, 32, GREY, POP_B, stroke=0, alpha=alpha)
    for i, (lab, val, col, vt) in enumerate(rows):
        yy_ = y + 110 + i * 95; L = 900 * val / maxv * ease(ramp(t, 0, 1) if False else 1)
        d = ImageDraw.Draw(im); d.rectangle((90, yy_ - 4, 90 + max(1, round(L)) - 1, yy_ + 26), fill=col + (int(255 * alpha),))
        text(im, (92, yy_ - 26), lab, 28, WHITE, POP_B, anchor='lm', stroke=3, alpha=alpha)
        text(im, (990, yy_ - 26), vt, 30, col, BLACK, anchor='rm', stroke=3, alpha=alpha)

def chords(im, view, t, alpha):
    if alpha <= 0: return
    cx, cy = e2s(view, 1000, 1000); s = place(view)[0]; rx, ry = ER * ECOS * s, ER * s
    angs = [(100, 150), (200, 330), (20, 250), (60, 120), (160, 290)]
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i, (a1, a2) in enumerate(angs):
        u = ease(ramp(t, st('bonus') + 0.3 + i * 0.45, st('bonus') + 0.9 + i * 0.45))
        if u <= 0: continue
        p1 = (cx + rx * math.cos(math.radians(a1)), cy - ry * math.sin(math.radians(a1))); p2 = (cx + rx * math.cos(math.radians(a2)), cy - ry * math.sin(math.radians(a2)))
        q = (lerp(p1[0], p2[0], u), lerp(p1[1], p2[1], u))
        d.line((p1, q), fill=(120, 230, 255, int(240 * alpha)), width=7)
        for p in (p1, q): d.ellipse((p[0] - 9, p[1] - 9, p[0] + 9, p[1] + 9), fill=(255, 235, 150, int(255 * alpha)))
    im.alpha_composite(lay)

# ---------------------------------------------------------------- main frame
def scene(im, t):
    k = KEYS[cur(t)]; view = view_at(t); dd = depth_at(t)
    draw_earth(im, view)
    ring(im, view, 0.546, (255, 205, 90), (ease(ramp(t, st('edge'), st('edge') + 0.3)) * (1 - ease(ramp(t, nx('clock'), nx('clock') + 0.3)))) * (0.75 + 0.25 * math.sin(t * 9)), 8)
    tunnel(im, view, 1.0, upto=dd if st('jump') <= t < st('share') - 0.1 else None)
    # hook: light pulse down the tunnel
    if t < st('rules'):
        u = (t % 1.6) / 1.6; px, py = e2s(view, *depth_to_e(u * 12742)); paste_c(im, glow(30, (160, 235, 255)), px, py, 0.8 * math.sin(math.pi * u))
    labels_layers(im, view, ease(ramp(t, st('rules') + 0.2, st('rules') + 0.5)) * (1 - ease(ramp(t, st('jump'), st('jump') + 0.25))))
    # center heat glow
    hg = ease(ramp(t, st('heat') - 0.1, st('heat') + 0.4)) * (1 - ease(ramp(t, nx('heat'), nx('heat') + 0.4)))
    if hg > 0:
        cx, cy = e2s(view, 1000, 1000); paste_c(im, glow(260, (255, 230, 150), 1.6), cx, cy, hg * (0.7 + 0.3 * math.sin(t * 10)))
    chords(im, view, t, 1.0 if st('bonus') <= t < st('share') - 0.1 else 0.0)
    # person
    flip = dd > 6371
    if not (st('setup') <= t < st('share') - 0.1):
        px, py = e2s(view, *depth_to_e(dd))
        if t < st('jump'): py -= 26 * view[2] / 455   # standing on the rim
        person(im, px, py, 30 if view[2] < 700 else 38, 1.0, flip)
    im.alpha_composite(TOPG)
    # top text
    if k == 'hook' or (k == 'loop' and False):
        text(im, (540, 250), 'HOW LONG TO FALL', 92, WHITE); text(im, (540, 375), 'THROUGH THE EARTH?', fit('THROUGH THE EARTH?', 118, 1020), GOLD)
        text(im, (540, 470), '≈12,700 km straight through, pole to pole', 36, GREY, POP_B, stroke=4)
    else:
        big = k in ('reveal',)
        col = GOLD if k in ('reveal', 'edge', 'center', 'bonus') else (CYAN if k in ('iss', 'arrive') else WHITE)
        if k == 'reveal':
            pop = 0.6 + 0.4 * ease(ramp(t, st('reveal') - 0.05, st('reveal') + 0.25))
            text(im, (540, 330), '38', int(330 * pop), GOLD); text(im, (540, 560), 'MINUTES', int(130 * pop), WHITE)
            subline(im, t, 'reveal', 660, 40)
        elif k == 'twist':
            text(im, (540, 250), 'TEXTBOOKS SAID:', 70, GREY)
            text(im, (540, 400), '42 MINUTES', 120, WHITE)
            u = ease(ramp(t, st('twist') + 1.4, st('twist') + 1.8))
            if u > 0: ImageDraw.Draw(im).line((170, 400, 170 + 740 * u, 400), fill=RED, width=16)
            text(im, (540, 545), 'REAL EARTH: 38', 80, GOLD, alpha=u)
            subline(im, t, 'twist', 640, 38)
        else:
            yb = headline(im, t, k, y=230, size=96, col=col)
            subline(im, t, k, yb + 10, 36)
    if k == 'setup':
        cx, cy = e2s(view, 1000, 1000); text(im, (cx, cy), '?', 300, WHITE, alpha=0.9)
    # Kola: to-scale bar (12 km vs 12,742 km)
    ka = ease(ramp(t, st('kola') + 0.2, st('kola') + 0.5)) * (1 - ease(ramp(t, nx('togo'), nx('togo') + 0.3)))
    if ka > 0:
        bars(im, t, [('DEEPEST HOLE EVER (KOLA)', 12.262, RED, '12 km'), ('STRAIGHT THROUGH EARTH', 12742, CYAN, '12,742 km')], 1240, ka, 'drawn to scale · the 12 km bar is under 1 pixel wide')
    ia = ease(ramp(t, st('iss') + 0.1, st('iss') + 0.4)) * (1 - ease(ramp(t, nx('iss'), nx('iss') + 0.3)))
    if ia > 0:
        bars(im, t, [('YOU, AT THE CENTER', 9.9, GOLD, '≈9.9 km/s'), ('SPACE STATION', 7.7, CYAN, '≈7.7 km/s')], 1240, ia, 'speed, drawn to scale')
    if k == 'heat':
        pill(im, 540, 1500, '≈5,200 °C  ·  AS HOT AS THE SUN\'S SURFACE', 34, (120, 40, 10), WHITE, ease(ramp(t, st('heat') + 0.2, st('heat') + 0.5)))
    if k in ('ask', 'loop'):
        a2 = ease(ramp(t, st('ask'), st('ask') + 0.3))
        pill(im, 330, 1500, 'YES', 90, (30, 150, 70), WHITE, a2); pill(im, 750, 1500, 'NO', 90, (170, 40, 40), WHITE, a2)
    if k == 'bonus':
        pill(im, 540, 1560, 'ANY CITY → ANY CITY: 38–42 MIN', 40, (20, 70, 120), WHITE, ease(ramp(t, st('bonus') + 2.0, st('bonus') + 2.4)))

TOPG = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), (np.clip(1 - np.arange(H) / 760, 0, 1) ** 1.3 * 200).astype(np.uint8)[:, None].repeat(W, 1)]), 'RGBA')
def frame(t):
    im = BG.copy(); scene(im, t); hud(im, t)
    if t < st('jump') or t >= st('share') - 0.1:
        pass
    return im.convert('RGB')

if __name__ == '__main__':
    if sys.argv[1] == 'frame':
        frame(float(sys.argv[2])).save(sys.argv[3], quality=92)
    elif sys.argv[1] == 'info':
        print('TOTAL', TOTAL); [print(k, round(st(k), 2)) for k in KEYS]
    else:
        A, B, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; tmp = out[:-4] + '.part.mp4'
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
        for f in range(A, B): p.stdin.write(frame(f / FPS).tobytes())
        p.stdin.close(); p.wait()
        if p.returncode == 0: os.replace(tmp, out)
