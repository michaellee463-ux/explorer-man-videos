"""Explorer Man Short (2026-11-30): If the Milky Way were as wide as the USA.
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

# ---------------------------------------------------------------- galaxy illustration (procedural barred spiral)
def make_galaxy(n=1100, seed=3, tint=(1.0, 0.95, 0.85)):
    r_ = np.random.default_rng(seed); y, x = np.mgrid[0:n, 0:n].astype(np.float32)
    u = (x - n / 2) / (n / 2); v = (y - n / 2) / (n / 2); R = np.sqrt(u * u + v * v) + 1e-6; th = np.arctan2(v, u)
    img = np.zeros((n, n, 3), np.float32)
    disk = np.exp(-R / 0.33) * (R < 1.0)
    bar_a = 0.45; ub = u * math.cos(bar_a) + v * math.sin(bar_a); vb = -u * math.sin(bar_a) + v * math.cos(bar_a)
    bar = np.exp(-((ub / 0.28) ** 2 + (vb / 0.09) ** 2))
    bulge = np.exp(-(R / 0.10) ** 2)
    arms = np.zeros_like(R); pitch = math.radians(13)
    for k in range(2):
        ph = th - k * math.pi - bar_a
        lr = np.log(np.clip(R, 0.05, 2) / 0.28) / math.tan(pitch)
        dphi = np.mod(ph - lr + math.pi, 2 * math.pi) - math.pi
        arms += np.exp(-(dphi / 0.42) ** 2) * (R > 0.22)
    for k in range(2):   # weaker spurs
        ph = th - k * math.pi - bar_a - 1.3
        lr = np.log(np.clip(R, 0.05, 2) / 0.32) / math.tan(pitch)
        dphi = np.mod(ph - lr + math.pi, 2 * math.pi) - math.pi
        arms += 0.45 * np.exp(-(dphi / 0.3) ** 2) * (R > 0.35)
    noise = np.array(Image.fromarray((r_.random((90, 90)) * 255).astype(np.uint8)).resize((n, n), Image.BICUBIC), np.float32) / 255
    noise2 = np.array(Image.fromarray((r_.random((260, 260)) * 255).astype(np.uint8)).resize((n, n), Image.BICUBIC), np.float32) / 255
    armd = arms * np.exp(-R / 0.45) * (0.6 + 0.8 * noise) * np.clip((1.02 - R) / 0.25, 0, 1)
    img += disk[..., None] * np.array([0.35, 0.33, 0.42]) * 0.9
    img += armd[..., None] * np.array([0.55, 0.68, 1.0]) * 1.35
    img += (bar * 0.9 + bulge * 1.6)[..., None] * np.array([1.0, 0.85, 0.6])
    # dust lanes on the inner edge of the arms + pink HII knots
    dust = np.zeros_like(R)
    for k in range(2):
        ph = th - k * math.pi - bar_a - 0.28
        lr = np.log(np.clip(R, 0.05, 2) / 0.28) / math.tan(pitch)
        dphi = np.mod(ph - lr + math.pi, 2 * math.pi) - math.pi
        dust += np.exp(-(dphi / 0.16) ** 2) * (R > 0.18) * (R < 0.85)
    img *= (1 - 0.55 * np.clip(dust * (0.5 + noise2), 0, 1))[..., None]
    knots = (noise2 > 0.82) * armd
    img += (knots * 1.2)[..., None] * np.array([1.0, 0.35, 0.6])
    stars = r_.random((n, n)) < 0.012 * np.clip(armd * 2 + disk, 0, 1)
    img[stars] += r_.uniform(0.3, 1.0, (stars.sum(), 1))
    img = np.clip(img * np.array(tint), 0, None)
    a = np.clip(img.max(-1) * 1.4, 0, 1)
    rgb = np.clip(img / np.maximum(img.max(-1, keepdims=True), 1e-3), 0, 1)
    out = Image.fromarray((np.concatenate([rgb, a[..., None]], -1) * 255).astype(np.uint8), 'RGBA')
    return out.filter(ImageFilter.GaussianBlur(0.6))

def galaxy(w): return sp(('gal', int(w)), lambda: load_gal().resize((int(w), int(w)), Image.LANCZOS))
def load_gal():
    p = 'assets/galaxy.png'
    if not os.path.exists(p): make_galaxy().save(p)
    return load('galaxy.png')

# ---------------------------------------------------------------- US map (lower 48), km coordinates (equirectangular at 39 N)
LAT0, LON0, RE = 39.0, -96.5, 6371.0
def proj(lon, lat): return (RE * math.radians(lon - LON0) * math.cos(math.radians(LAT0)), -RE * math.radians(lat - LAT0))
def polys(path, keep):
    out = []
    for f in json.load(open(path))['features']:
        if not keep(f['properties']): continue
        g = f['geometry']; cs = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
        for poly in cs:
            ring = poly[0]
            if len(ring) > 3: out.append([proj(a, b) for a, b in ring])
    return out
US = polys('assets/states.geojson', lambda p: p.get('iso_a2') == 'US' and p.get('name') not in ('Alaska', 'Hawaii'))
NB = polys('assets/countries.geojson', lambda p: (p.get('ADMIN') or p.get('admin') or p.get('NAME') or '') in ('Canada', 'Mexico', 'Cuba', 'Bahamas'))
xs = [x for p in US for x, _ in p]; ys = [y for p in US for _, y in p]
US_X0, US_X1, US_Y0, US_Y1 = min(xs), max(xs), min(ys), max(ys)
US_W = US_X1 - US_X0            # projected outline width (km) — galaxy is drawn this wide
US_CX, US_CY = (US_X0 + US_X1) / 2, (US_Y0 + US_Y1) / 2

def map_layer(cx, cy, pxkm, alpha=1.0):
    key = ('map', round(cx), round(cy), round(pxkm, 5))
    def mk():
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        def P(p): return [(cx + (x - US_CX) * pxkm, cy + (y - US_CY) * pxkm) for x, y in p]
        for p in NB: d.polygon(P(p), fill=(30, 38, 62, 150), outline=(70, 85, 120, 160))
        for p in US: d.polygon(P(p), fill=(34, 70, 120, 215), outline=(120, 170, 235, 255))
        return lay
    if pxkm > 0.05: lay = sp(key, mk) if len(_cache) < 400 else mk()
    else: lay = mk()
    return fade(lay, alpha)

MAP_PX = 980 / US_W; MAP_C = (540, 1040)
SUN_MAP = (MAP_C[0] - 0.62 * 980 / 2 * 0.80, MAP_C[1] + 0.10 * 980 / 2)   # ~1,150 km from galaxy centre (25-27k ly)
def sun_map_pos():
    # place the Sun 1,170 km (26,000 ly x 45 m) from the galaxy centre, inside an arm, toward the lower left
    ang = math.radians(150); r = 1170 * MAP_PX
    return (MAP_C[0] + r * math.cos(ang), MAP_C[1] + r * math.sin(ang) * 0.95)

def map_scene(im, t, gal_alpha=1.0, arrow=True, map_alpha=1.0):
    im.alpha_composite(map_layer(MAP_C[0], MAP_C[1], MAP_PX, map_alpha))
    g = galaxy(980); lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); lay.alpha_composite(fade(g, 0.92 * gal_alpha), (MAP_C[0] - 490, MAP_C[1] - 490))
    im.alpha_composite(lay)
    if arrow:
        d = ImageDraw.Draw(im); y = MAP_C[1] + 520; x0, x1 = MAP_C[0] - 490, MAP_C[0] + 490
        d.line((x0, y, x1, y), fill=(255, 205, 90, 255), width=6)
        for xe, s in ((x0, 1), (x1, -1)): d.polygon([(xe, y), (xe + s * 26, y - 14), (xe + s * 26, y + 14)], fill=(255, 205, 90, 255))
        text(im, (540, y + 44), '≈ 4,500 km coast to coast  =  ≈ 100,000 light-years', 34, GOLD, POP_B, stroke=4)
    text(im, (MAP_C[0] + 470, MAP_C[1] - 470), 'galaxy: illustration', 24, GREY, POP_B, anchor='rm', stroke=3, alpha=0.8)

# ---------------------------------------------------------------- micro panels (to scale inside each panel)
def panel_rbc(im, cx, cy, s, alpha=1.0):
    """Sun 6.6 um vs red blood cell 7.7 um; s = px per micrometre"""
    rb = scaled('rbc.png', 7.7 * s); paste_c(im, rb, cx + 4.6 * s, cy, alpha)
    sun = scaled('sun.png', 6.62 * s); paste_c(im, glow(6.62 * s * 0.75, (255, 170, 60)), cx - 4.4 * s, cy, 0.5 * alpha); paste_c(im, sun, cx - 4.4 * s, cy, alpha)
    return (cx - 4.4 * s, cx + 4.6 * s)

def scalebar(im, x, y, px, label, alpha=1.0, col=WHITE):
    d = ImageDraw.Draw(im); c = tuple(col) + (int(255 * alpha),)
    d.line((x, y, x + px, y), fill=c, width=5); d.line((x, y - 12, x, y + 12), fill=c, width=5); d.line((x + px, y - 12, x + px, y + 12), fill=c, width=5)
    text(im, (x + px / 2, y + 34), label, 30, col, POP_B, stroke=3, alpha=alpha)

# ---------------------------------------------------------------- persistent HUD
LADDER = ['SUN', 'EARTH', 'SOLAR SYSTEM', 'NEAREST STAR', 'RADIO BUBBLE', 'MILKY WAY', 'ANDROMEDA', 'UNIVERSE']
LKEY = ['hook', 'earth', 'golf', 'star', 'radio', 'cross', 'andromeda', 'reveal']
def ladder_hud(im, t):
    a = ease(ramp(t, st('tease') + 0.2, st('tease') + 0.6)) * (1 - ease(ramp(t, st('billion') + 1.2, st('billion') + 1.6)))
    if a <= 0: return
    y = 1660; x0, x1 = 90, 990; d = ImageDraw.Draw(im)
    done = sum(1 for k in LKEY if t >= st(k) - 0.05)
    d.line((x0, y, x1, y), fill=(90, 100, 130, int(200 * a)), width=4)
    for i, lab in enumerate(LADDER):
        x = x0 + (x1 - x0) * i / (len(LADDER) - 1); on = i < done; last = i == len(LADDER) - 1
        col = GOLD if (last and t >= st('reveal')) else (CYAN if on else (110, 118, 145))
        r = 13 if not last else 17 + (4 * math.sin(t * 8) if t < st('reveal') else 0)
        dot(im, x, y, r, col, a)
        if i == done - 1 or (last and t < st('reveal')):
            text(im, (min(x, 930), y - 38 if not (last and t < st('reveal')) else y + 40), lab if not (last and t < st('reveal')) else 'UNIVERSE ?', 26, col, POP_B, stroke=3, alpha=a)

def badge(im, t):
    a = ease(ramp(t, en('scale') - 0.3, en('scale') + 0.1)) * (1 - ease(ramp(t, st('setup'), st('setup') + 0.3)))
    if a > 0: pill(im, 540, 158, '1 LIGHT-YEAR = 45 m', 32, (20, 60, 110), WHITE, a)

# ---------------------------------------------------------------- scenes
def sc_hook(im, t):
    a = st('hook'); dive = ease(ramp(t, a + 3.0, a + 3.8))
    map_scene(im, t, 1 - 0.85 * dive, arrow=dive < 0.5, map_alpha=1 - 0.85 * dive)
    # inset: from frame 0 a small magnifier on the Sun's spot, growing into a full panel
    sx, sy = sun_map_pos(); r_in = lerp(150, 430, dive); cx = lerp(830, 540, dive); cy = lerp(1390, 1060, dive)
    d = ImageDraw.Draw(im)
    if dive < 0.6: d.line((sx, sy, cx - r_in * 0.7, cy - r_in * 0.7), fill=(255, 205, 90, int(255 * (1 - dive / 0.6))), width=4); dot(im, sx, sy, 9, GOLD, 1 - dive)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.ellipse((cx - r_in, cy - r_in, cx + r_in, cy + r_in), fill=(8, 10, 24, 245), outline=(255, 205, 90, 255), width=6)
    im.alpha_composite(lay)
    s = r_in * 2 * 0.80 / 17.0   # px per um: Sun + cell fit in 80% of the circle
    panel_rbc(im, cx, cy - r_in * 0.05, s)
    text(im, (cx - 4.4 * s, cy + 3.9 * s), 'SUN', int(lerp(26, 44, dive)), GOLD, stroke=4)
    text(im, (cx + 4.6 * s, cy + 3.9 * s), 'RED BLOOD CELL', int(lerp(20, 38, dive)), (255, 130, 130), stroke=4)
    if dive > 0.5:
        al = ease(ramp(dive, 0.5, 1)); text(im, (cx - 4.4 * s, cy - 4.3 * s), '6.6 µm', 36, WHITE, POP_B, stroke=4, alpha=al)
        text(im, (cx + 4.6 * s, cy - 4.3 * s), '≈ 7.7 µm', 36, WHITE, POP_B, stroke=4, alpha=al)
        text(im, (540, cy + r_in + 50), 'to scale · hugely magnified', 32, GREY, POP_B, stroke=3, alpha=al)
    headline(im, t, 'hook', 250, 104)

def sc_earth(im, t):
    a = st('earth'); s = 5.2   # px per nm
    v = scaled('virus.png', 100 * s); e = scaled('earth.png', 61 * s)
    u = ease(ramp(t, a - 0.1, a + 0.4))
    paste_c(im, glow(61 * s * 0.62, (90, 160, 255)), 300, 1030, 0.35 * u); paste_c(im, e, 300, 1030, u)
    paste_c(im, v, 770, 1030, u)
    text(im, (300, 1030 + 61 * s / 2 + 60), 'EARTH ≈ 61 nm', 40, CYAN, stroke=4, alpha=u)
    text(im, (770, 1030 + 100 * s / 2 + 40), 'FLU VIRUS 85–120 nm', 40, (255, 175, 110), stroke=4, alpha=u)
    scalebar(im, 440, 1440, 50 * s, '50 nm', u)
    text(im, (540, 1560), 'to scale · hugely magnified', 30, GREY, POP_B, stroke=3, alpha=u)
    headline(im, t, 'earth', 330, 110)

def sc_gap(im, t):
    a = st('gap'); u = ease(ramp(t, a - 0.1, a + 0.35)); pxmm = 900   # px per mm
    x0, y = 110, 1000; d = ImageDraw.Draw(im)
    # ruler 0-1 mm
    d.rectangle((x0 - 20, y + 120, x0 + pxmm + 20, y + 230), fill=(235, 220, 170, int(240 * u)))
    for i in range(11):
        x = x0 + i * pxmm / 10; L = 70 if i in (0, 5, 10) else 40
        d.line((x, y + 120, x, y + 120 + L), fill=(30, 30, 30, int(255 * u)), width=4)
    text(im, (x0, y + 210), '0', 30, (30, 30, 30), POP_B, stroke=0, alpha=u); text(im, (x0 + pxmm, y + 210), '1 mm', 30, (30, 30, 30), POP_B, stroke=0, alpha=u)
    # orbit arc (radius 0.71 mm about the Sun) and dots (enlarged)
    R = 0.71 * pxmm; d.arc((x0 - R, y - R, x0 + R, y + R), -70, 70, fill=(90, 215, 255, int(170 * u)), width=3)
    paste_c(im, glow(70, (255, 180, 80)), x0, y, u); dot(im, x0, y, 16, (255, 220, 120), u)
    pr = ease(ramp(t, a + 0.3, a + 1.2)); ex = x0 + R * pr
    d.line((x0, y + 60, ex, y + 60), fill=(255, 205, 90, int(255 * u)), width=5)
    dot(im, x0 + R, y, 10, (110, 170, 255), u * ease(ramp(t, a + 1.0, a + 1.3)))
    text(im, (x0, y - 60), 'SUN', 40, GOLD, alpha=u); text(im, (x0 + R, y - 60), 'EARTH', 40, CYAN, alpha=u * ease(ramp(t, a + 1.0, a + 1.3)))
    text(im, ((x0 + ex) / 2 + 20, y + 95), '0.71 mm', 44, WHITE, alpha=u * pr)
    text(im, (540, 1330), 'distance to scale · dots enlarged', 30, GREY, POP_B, stroke=3, alpha=u)
    headline(im, t, 'gap', 330, 104)

ORB = [(0.387, (200, 200, 200)), (0.723, (240, 210, 150)), (1.0, (110, 170, 255)), (1.524, (230, 120, 80)), (5.20, (230, 190, 150)), (9.58, (235, 210, 150)), (19.2, (160, 230, 235)), (30.07, (100, 140, 255))]
def orbits(im, cx, cy, r_nep, alpha=1.0, labels=True):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for au, col in ORB:
        r = r_nep * au / 30.07
        if r < 1.5: continue
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=tuple(col) + (int(230 * alpha),), width=3 if au > 15 else 2)
    im.alpha_composite(lay)
    if labels:
        for au, name in ((30.07, 'NEPTUNE'), (19.2, 'URANUS'), (9.58, 'SATURN')):
            r = r_nep * au / 30.07; text(im, (cx + r * 0.707 + 8, cy - r * 0.707 - 8), name, 24, WHITE, POP_B, anchor='lb', stroke=3, alpha=alpha)

def sc_golf(im, t):
    a = st('golf'); u = ease(ramp(t, a - 0.1, a + 0.4)); pxcm = 165   # golf ball 4.27 cm -> 705 px
    g = scaled('golf.png', 4.267 * pxcm); paste_c(im, g, 540, 1050, u)
    o = ease(ramp(t, a + 0.8, a + 2.0))
    orbits(im, 540, 1050, 4.30 / 2 * pxcm, u * o)
    dot(im, 540, 1050, 5, (255, 220, 120), u * o)
    text(im, (540, 1490), 'golf ball 4.27 cm · Neptune\'s orbit ≈ 4.3 cm', 36, WHITE, POP_B, stroke=4, alpha=u)
    headline(im, t, 'golf', 300, 96)

def field(im, x, y_goal, pxm, alpha=1.0, n=1, vertical=True):
    """top-down American football field(s) from the goal line at y_goal going up; 100 yd = 91.44 m between goal lines"""
    L = 91.44 * pxm; wfield = 48.8 * pxm; lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k in range(n):
        y1 = y_goal - k * L; y0 = y1 - L
        d.rectangle((x - wfield / 2, y0, x + wfield / 2, y1), fill=(40, 120, 55, int(235 * alpha)))
        for j in range(0, 21):
            yy_ = y1 - j * L / 20; d.line((x - wfield / 2, yy_, x + wfield / 2, yy_), fill=(235, 245, 235, int((200 if j % 2 == 0 else 90) * alpha)), width=max(1, int(pxm * 0.25)))
        d.rectangle((x - wfield / 2, y0, x + wfield / 2, y1), outline=(240, 250, 240, int(230 * alpha)), width=max(1, int(pxm * 0.4)))
    im.alpha_composite(lay)

def sc_scale(im, t):
    a = st('scale'); u = ease(ramp(t, a - 0.1, a + 0.4)); pxm = 15.0   # 45 m -> 675 px
    yg = 1500; field(im, 540, yg, pxm, u)
    paste_c(im, scaled('golf.png', max(4, 0.0427 * pxm * 30)), 540, yg, u)   # golf ball marker (enlarged x30)
    text(im, (640, yg + 34), 'golf ball (enlarged)', 24, GREY, POP_B, anchor='lm', stroke=3, alpha=u)
    d = ImageDraw.Draw(im); x = 540 + 48.8 * pxm / 2 + 40
    d.line((x, yg, x, yg - 45 * pxm), fill=(255, 205, 90, int(255 * u)), width=8)
    pr = ease(ramp(t, a + 0.5, en('scale') + 0.2)); py = yg - 45 * pxm * pr
    paste_c(im, glow(40, (255, 255, 220)), x, py, u); dot(im, x, py, 9, WHITE, u)
    text(im, (x - 20, yg - 45 * pxm - 34), '45 m', 46, GOLD, anchor='mm', alpha=u)
    months = int(round(12 * pr)); text(im, (240, 760), f'{months} / 12 MONTHS', 40, WHITE, stroke=4, alpha=u)
    text(im, (240, 810), 'light, crawling', 28, GREY, POP_B, stroke=3, alpha=u)
    headline(im, t, 'scale', 300, 110)

def proxima_scene(im, t, u, zoom=0.0):
    pxm = lerp(4.0, 0.06, zoom); yg = lerp(1450, 1050, zoom)
    field(im, 540, yg, pxm, u, n=2)
    dist = 191 * pxm; d = ImageDraw.Draw(im)
    sx, sy = 540, yg; px, py = 540, yg - dist
    paste_c(im, glow(46, (255, 190, 90)), sx, sy, u); dot(im, sx, sy, 11, (255, 225, 140), u)
    paste_c(im, glow(46, (255, 120, 90)), px, py, u); dot(im, px, py, 11, (255, 140, 110), u)
    if zoom < 0.3:
        al = u * (1 - zoom / 0.3)
        text(im, (sx + 40, sy), 'SUN', 40, GOLD, anchor='lm', alpha=al)
        text(im, (px + 40, py), 'PROXIMA CENTAURI', 36, (255, 160, 140), anchor='lm', alpha=al)
        x = 540 - 48.8 * pxm / 2 - 50; d.line((x, sy, x, py), fill=(255, 205, 90, int(255 * al)), width=6)
        text(im, (x - 14, (sy + py) / 2), '≈190 m', 40, GOLD, anchor='rm', alpha=al)
        text(im, (540, 1560), 'distance to scale · star dots enlarged', 30, GREY, POP_B, stroke=3, alpha=al)

def sc_star(im, t):
    a = st('star'); u = ease(ramp(t, a - 0.1, a + 0.4)); proxima_scene(im, t, u)
    headline(im, t, 'star', 330, 96)

def sc_tease(im, t):
    a = st('tease'); proxima_scene(im, t, 1.0, ease(ramp(t, a + 0.8, nx('tease'))) * 0.4)
    headline(im, t, 'tease', 330, 100)

def sc_radio(im, t):
    a = st('radio'); u = ease(ramp(t, a - 0.15, a + 0.3)); cx, cy = 540, 1050
    Rb = 380; pxm = Rb / 5400.0   # bubble radius 5.4 km (120 ly)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.ellipse((cx - Rb, cy - Rb, cx + Rb, cy + Rb), fill=(60, 140, 255, int(55 * u)), outline=(120, 200, 255, int(255 * u)), width=5)
    for k in range(5):
        r = Rb * ((t * 0.35 + k / 5) % 1.0); d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(150, 220, 255, int(120 * u * (1 - r / Rb))), width=3)
    im.alpha_composite(lay)
    paste_c(im, glow(30, (255, 200, 100)), cx, cy, u); dot(im, cx, cy, 5, (255, 230, 150), u)
    text(im, (cx + 24, cy - 22), 'SUN + the two fields (≈200 m)', 26, GREY, POP_B, anchor='lm', stroke=3, alpha=u)
    d2 = ImageDraw.Draw(im); y = cy + Rb + 60
    d2.line((cx - Rb, y, cx + Rb, y), fill=(255, 205, 90, int(255 * u)), width=5)
    text(im, (cx, y + 44), '≈ 10 km across', 44, GOLD, alpha=u)
    headline(im, t, 'radio', 300, 92)

def sc_dot(im, t, key='dot'):
    map_scene(im, t, 1.0, arrow=False)
    sx, sy = sun_map_pos(); pul = 0.5 + 0.5 * math.sin(t * 7)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.ellipse((sx - 26, sy - 26, sx + 26, sy + 26), outline=(255, 205, 90, 255), width=5); d.ellipse((sx - 3, sy - 3, sx + 3, sy + 3), fill=(255, 240, 200, 255))
    im.alpha_composite(lay)
    d = ImageDraw.Draw(im); d.line((sx - 30, sy + 30, sx - 120, sy + 200), fill=(255, 205, 90, 255), width=5)
    text(im, (sx - 120, sy + 235), 'YOU ARE HERE', 34, GOLD, alpha=1.0)
    text(im, (sx - 120, sy + 275), '(radio bubble ≈ 2 px wide)', 24, GREY, POP_B, stroke=3)
    return sx, sy

def sc_dotk(im, t):
    sc_dot(im, t); headline(im, t, 'dot', 300, 110)

def sc_cross(im, t):
    a = st('cross'); sc_dot(im, t)
    pr = ease(ramp(t, a + 0.3, nx('cross') - 0.2)); x0 = MAP_C[0] - 490; x = x0 + 980 * pr; y = MAP_C[1]
    d = ImageDraw.Draw(im); d.line((x0, y, x, y), fill=(255, 255, 220, 200), width=4)
    paste_c(im, glow(50, (255, 255, 220)), x, y); dot(im, x, y, 9, WHITE)
    yrs = int(round(100000 * pr, -2)); text(im, (540, 1540), f'{yrs:,} YEARS', 64, WHITE)
    headline(im, t, 'cross', 300, 92)

def andromeda_spr(w):
    def mk():
        g = Image.open('assets/galaxy.png').convert('RGBA') if os.path.exists('assets/galaxy.png') else make_galaxy()
        g2 = make_galaxy(700, 9, (1.0, 0.92, 1.05)).resize((int(w), max(2, int(w * 0.32))), Image.LANCZOS).rotate(-35, expand=True, resample=Image.BICUBIC)
        return g2
    return sp(('and', int(w)), mk)

def row_scene(im, t, z):
    """z: 0 -> one map 980 px wide; 1 -> 25 widths fit in 960 px. Milky Way at left."""
    wmap = lerp(980, 960 / 26.0, ease(z)); x_mw = lerp(540, 60 + wmap / 2, ease(z)); cy = 1040
    n_show = 1 + int(24 * ramp(z, 0.15, 0.95))
    for k in range(n_show):
        x = x_mw + k * wmap
        if x - wmap / 2 > W: break
        if wmap > 200: im.alpha_composite(map_layer(x, cy, wmap / US_W, 1.0))
        else:
            d = ImageDraw.Draw(im); h = wmap * 0.58; d.rectangle((x - wmap / 2 + 1, cy - h / 2, x + wmap / 2 - 1, cy + h / 2), fill=(34, 70, 120, 200), outline=(120, 170, 235, 255))
    g = galaxy(max(8, int(wmap))); paste_c(im, g, x_mw, cy, 0.95)
    xa = x_mw + 25 * wmap
    if xa < W + 200:
        ua = ease(ramp(z, 0.8, 1.0)); spr = andromeda_spr(max(10, wmap * 2.0)); paste_c(im, spr, xa, cy, ua)
        if ua > 0: text(im, (xa - 10, cy + 120), 'ANDROMEDA', 34, (255, 190, 230), anchor='rm', alpha=ua)
    text(im, (max(110, x_mw), cy - (wmap * 0.35 + 60) if wmap < 300 else cy + 330), 'MILKY WAY', 34, CYAN, alpha=ease(z))
    cnt = max(1, int(round(1 + 24 * ramp(z, 0.15, 0.95))))
    text(im, (540, 1460), f'{cnt} × USA', 72, GOLD)

def sc_andromeda(im, t):
    a = st('andromeda'); z = ramp(t, a + 0.3, a + 4.6); row_scene(im, t, z)
    text(im, (540, 1540), 'spacing to scale · galaxies are illustrations', 28, GREY, POP_B, stroke=3)
    headline(im, t, 'andromeda', 300, 96)

def sc_neighbor(im, t):
    a = st('neighbor'); row_scene(im, t, 1.0)
    headline(im, t, 'neighbor', 330, 120)

def sc_setup(im, t):
    a = st('setup'); u = 1 - ease(ramp(t, a, a + 0.6))
    if u > 0:
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); row_scene(lay, t, 1.0); im.alpha_composite(fade(lay, u))
    paste_c(im, glow(30, (255, 255, 255)), 540, 1050, 1 - u); dot(im, 540, 1050, 4, WHITE, 1 - u)
    headline(im, t, 'setup', 330, 112)

SUNX, NEPX, BARY = 95, 1000, 1080
def ssline(im, t, bar=0.0, alpha=1.0):
    k = (NEPX - SUNX) / 30.07; d = ImageDraw.Draw(im)
    d.line((SUNX, BARY, NEPX + 40, BARY), fill=(120, 130, 160, int(180 * alpha)), width=3)
    paste_c(im, glow(110, (255, 170, 60)), SUNX, BARY, 0.7 * alpha); paste_c(im, scaled('sun.png', 90), SUNX, BARY, alpha)
    for au, name, col, r in ((1.0, 'EARTH', (110, 170, 255), 6), (5.2, 'JUPITER', (230, 190, 150), 10), (9.58, 'SATURN', (235, 210, 150), 9), (19.2, 'URANUS', (160, 230, 235), 8), (30.07, 'NEPTUNE', (100, 140, 255), 9)):
        x = SUNX + au * k; dot(im, x, BARY, r, col, alpha)
        if name in ('SATURN', 'URANUS', 'NEPTUNE'): text(im, (x, BARY + 52), name, 28, col, POP_B, stroke=3, alpha=alpha)
    text(im, (SUNX, BARY + 75), 'SUN', 30, GOLD, POP_B, stroke=3, alpha=alpha)
    if bar > 0:
        xe = SUNX + 28.0 * k * bar
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.rounded_rectangle((SUNX, BARY - 130, xe, BARY - 90), 18, fill=(255, 205, 90, int(235 * alpha)))
        im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0)))
        paste_c(im, glow(40, (255, 230, 150)), xe, BARY - 110, alpha)
        if bar > 0.98:
            text(im, ((SUNX + xe) / 2, BARY - 175), 'OBSERVABLE UNIVERSE (model)', 34, GOLD, alpha=alpha)
            text(im, (xe - 4, BARY - 60), '28 AU', 28, WHITE, POP_B, anchor='rm', stroke=3, alpha=alpha)
            text(im, (NEPX + 6, BARY - 60), '30 AU', 28, (150, 180, 255), POP_B, anchor='lm', stroke=3, alpha=alpha)
    text(im, (540, 1290), 'the REAL solar system · distances to scale · planets enlarged', 26, GREY, POP_B, stroke=3, alpha=alpha)

def sc_reveal(im, t):
    a = st('reveal'); u = ease(ramp(t, a - 0.1, a + 0.25)); bar = ease(ramp(t, a + 0.4, en('reveal') - 0.1))
    ssline(im, t, bar, u); headline(im, t, 'reveal', 320, 92)
    subline(im, t, 'reveal', 1420)

def sc_real(im, t):
    a = st('real'); ssline(im, t, 1.0)
    u = ease(ramp(t, a, a + 0.3)); g = scaled('golf.png', 150); paste_c(im, g, 540, 1530, u)
    d = ImageDraw.Draw(im); al = int(255 * ease(ramp(t, a + 0.7, a + 1.0)))
    d.line((460, 1450, 620, 1610), fill=(255, 80, 80, al), width=12); d.line((620, 1450, 460, 1610), fill=(255, 80, 80, al), width=12)
    headline(im, t, 'real', 320, 100)

def sc_billion(im, t):
    a = st('billion'); ssline(im, t, 1.0)
    v = 4.19 * ease(ramp(t, a, a + 1.0)); text(im, (540, 1500), f'≈ {v:.1f} BILLION km', 92, GOLD)
    text(im, (540, 1580), 'the whole observable universe, at 1 light-year = 45 m', 30, GREY, POP_B, stroke=3)
    headline(im, t, 'reveal', 320, 92)

def sc_share(im, t):
    sc_dot(im, t); headline(im, t, 'share', 300, 92)

def sc_ask(im, t):
    a = st('ask'); u = ease(ramp(t, a - 0.1, a + 0.3))
    e = scaled('earth.png', 190); v = scaled('virus.png', 310)
    paste_c(im, e, 200, 1000, u); paste_c(im, v, 410, 1000, u)
    text(im, (300, 1230), 'VIRUS', 110, (255, 175, 110), alpha=u)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((620, 960, 1000, 1000), 14, fill=(255, 205, 90, int(235 * u))); im.alpha_composite(lay)
    dot(im, 1030, 980, 9, (100, 140, 255), u); paste_c(im, glow(50, (255, 170, 60)), 610, 980, u)
    text(im, (800, 1230), 'UNIVERSE', 104, GOLD, alpha=u)
    text(im, (540, 1360), 'or', 60, WHITE, alpha=u)
    text(im, (540, 1470), 'COMMENT ONE WORD 👇'.replace(' 👇', ''), 56, WHITE, alpha=u)
    text(im, (540, 330), 'WHICH BLEW YOUR MIND?', fit('WHICH BLEW YOUR MIND?', 92, 990), WHITE)

def sc_loop(im, t):
    # settle into the frame-0 composition so the replay cut is seamless
    a = st('loop'); sc_hook_frame0(im)

def sc_hook_frame0(im):
    sc_hook(im, st('hook') + 0.0)

SCENES = {'hook': sc_hook, 'earth': sc_earth, 'gap': sc_gap, 'golf': sc_golf, 'scale': sc_scale, 'star': sc_star, 'tease': sc_tease,
          'radio': sc_radio, 'dot': sc_dotk, 'cross': sc_cross, 'andromeda': sc_andromeda, 'neighbor': sc_neighbor, 'setup': sc_setup,
          'reveal': sc_reveal, 'real': sc_real, 'billion': sc_billion, 'share': sc_share, 'ask': sc_ask, 'loop': sc_loop}

def frame(t):
    im = BG.copy(); i = cur(t); k = KEYS[i]
    SCENES[k](im, t)
    # short crossfade from the previous scene (inside the frame, no sound)
    if i > 0 and t < T0[i] + 0.12 and k not in ('loop',):
        prev = BG.copy(); SCENES[KEYS[i - 1]](prev, t); u = ease(ramp(t, T0[i] - 0.08, T0[i] + 0.12))
        im = Image.blend(prev, im, u)
    badge(im, t); ladder_hud(im, t)
    return im.convert('RGB')

if __name__ == '__main__':
    load_gal()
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
