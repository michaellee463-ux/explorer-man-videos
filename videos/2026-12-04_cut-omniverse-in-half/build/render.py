"""Explorer Man long-form: Cutting the OMNIVERSE in Half Until the Planck Length.  Frame compositor (numpy / OpenCV / PIL).

The 'piece' is a square tile. A Blender-rendered sword slices it down the centre line (the blade really passes through the
tile: the renders carry a holdout for it); the half that holds the focus point stays and grows to fill the tile, the other
half falls away. Every picture inside the tile is drawn at its TRUE size relative to the piece (piece width = start / 2^cuts).
Usage: python3 render.py still FRAME OUT.png | seg A B OUT.mp4 | info"""
import os, sys, math, functools, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
from geom import W, H, FPS, P, CX, CY, TX0, TY0, HUD_X
from timeline import TL, U, PL, LY, AU, NT, WT, BITS, TBITS, focus, tfocus, TOTAL_CUTS, HEROES
HERE = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(HERE, 'assets'); CACHE = os.path.join(HERE, 'cache'); os.makedirs(CACHE, exist_ok=True)
R = 2 * P                                      # state images are rendered at twice the tile size (they get zoomed 2x)
FB = '/usr/share/fonts/opentype/inter/Inter-Black.otf'; FX = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
FD = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'; FS = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
WHITE = (255, 255, 255); GOLD = (255, 205, 90); CYAN = (90, 215, 255); GREY = (156, 166, 190); VIOLET = (190, 140, 255); INK = (10, 12, 24)


@functools.lru_cache(None)
def font(path, size): return ImageFont.truetype(path, max(6, int(round(size))))
def ease(x): x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)
def ramp(x, a, b): return min(max((x - a) / (b - a), 0.0), 1.0)


# ================================================================== rich text: *gold* spans and ^{nested superscripts}
def parse_rich(s):
    words = [[]]; level = 0; gold = False; i = 0; buf = ''
    def flush():
        nonlocal buf
        if buf: words[-1].append((buf, level, gold)); buf = ''
    while i < len(s):
        ch = s[i]
        if ch == '*': flush(); gold = not gold; i += 1
        elif s.startswith('^{', i): flush(); level += 1; i += 2
        elif ch == '}' and level > 0: flush(); level -= 1; i += 1
        elif ch == ' ' and level == 0: flush(); words.append([]); i += 1
        else: buf += ch; i += 1
    flush()
    return [w for w in words if w]
def run_geom(size, level, k=0.72, up=0.47, minsize=0):
    sz = size; y = 0.0
    for _ in range(level): y += up * sz; sz = max(minsize, sz * k)
    return sz, y
def word_w(word, fp, size, k, minsize): return sum(font(fp, run_geom(size, lv, k, minsize=minsize)[0]).getlength(t) for t, lv, g in word)
def line_w(words, fp, size, k=0.72, minsize=0):
    return sum(word_w(w, fp, size, k, minsize) for w in words) + font(fp, size).getlength(' ') * (len(words) - 1)
def rise(words, size, k=0.72):
    return max([run_geom(size, lv, k)[1] for w in words for t, lv, g in w] + [0])
def draw_words(d, x, y, words, fp, size, col=WHITE, gold=GOLD, k=0.72, minsize=0, alpha=1.0, stroke=None, anchor='l'):
    """Draw one line of rich text with its baseline at y. anchor: l / m / r."""
    if alpha <= 0.01: return 0
    wtot = line_w(words, fp, size, k, minsize)
    if anchor == 'm': x -= wtot / 2
    elif anchor == 'r': x -= wtot
    a = int(255 * alpha); sp = font(fp, size).getlength(' ')
    for wi, w in enumerate(words):
        for t, lv, g in w:
            sz, up = run_geom(size, lv, k, minsize=minsize); f = font(fp, sz)
            sw = max(2, int(sz / 14)) if stroke is None else stroke
            d.text((x, y - up), t, font=f, fill=tuple(gold if g else col) + (a,), anchor='ls', stroke_width=sw, stroke_fill=(4, 6, 14, a))
            x += f.getlength(t)
        x += sp
    return wtot
def rich(d, x, y, s, fp, size, **kw): return draw_words(d, x, y, parse_rich(s), fp, size, **kw)
def wrap_rich(s, fp, size, maxw, k=0.74, minsize=22):
    words = parse_rich(s); lines = [[]]
    for w in words:
        if lines[-1] and line_w(lines[-1] + [w], fp, size, k, minsize) > maxw: lines.append([w])
        else: lines[-1].append(w)
    if len(lines) == 2:                         # balance two lines so a single word is never left dangling
        best = None
        for i in range(1, len(words)):
            a, b = line_w(words[:i], fp, size, k, minsize), line_w(words[i:], fp, size, k, minsize)
            if a <= maxw and b <= maxw and (best is None or abs(a - b) < best[0]): best = (abs(a - b), i)
        if best: lines = [words[:best[1]], words[best[1]:]]
    return lines


# ================================================================== numbers
def sig(x, n=3):
    if x == 0: return '0'
    d = n - 1 - int(math.floor(math.log10(abs(x)))); v = round(x, d)
    if d <= 0: return f'{int(v):,}'
    s = f'{v:,.{d}f}'
    return s.rstrip('0').rstrip('.') if '.' in s else s
def sci(x, n=3):
    e = int(math.floor(math.log10(x))); m = round(x / 10 ** e, n - 1)
    if m >= 10: m /= 10; e += 1
    return f'{m:.{n - 1}f} × 10^{{{e}}}'.replace('-', '−') if False else f'{m:.{n - 1}f} × 10^{{{str(e).replace("-", "−")}}}'
def fmt_len(m):
    ly = m / LY
    if ly >= 1e15: return sci(ly) + ' light-years'
    if ly >= 1e12: return sig(ly / 1e12) + ' trillion light-years'
    if ly >= 1e9: return sig(ly / 1e9) + ' billion light-years'
    if ly >= 1e6: return sig(ly / 1e6) + ' million light-years'
    if ly >= 0.1: return sig(ly) + ' light-years'
    km = m / 1e3
    if km >= 1e12: return sig(km / 1e12) + ' trillion km'
    if km >= 1e9: return sig(km / 1e9) + ' billion km'
    if km >= 1e6: return sig(km / 1e6) + ' million km'
    if km >= 1: return sig(km) + ' km'
    for unit, f in (('m', 1.0), ('cm', 1e-2), ('mm', 1e-3), ('micrometers', 1e-6), ('nanometers', 1e-9), ('picometers', 1e-12), ('femtometers', 1e-15)):
        if m >= f * (1.0 if unit != 'femtometers' else 0.1): return sig(m / f) + ' ' + unit
    return sci(m) + ' m'


# ================================================================== background, textures, sprites
def make_bg():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); rng = np.random.default_rng(4)
    bg = np.zeros((H, W, 3), np.float32); bg[:] = (0.017, 0.021, 0.047)
    bg *= (1.32 - 1.05 * (((xx - W * 0.42) / W) ** 2 + ((yy - H * 0.47) / H) ** 2))[..., None]
    for _ in range(1300):
        x, y = rng.integers(0, W), rng.integers(0, H); bg[y, x] += rng.uniform(0.04, 0.34)
    return (np.clip(bg, 0, 1) * 255).astype(np.uint8)
BG = make_bg()


def _tile(name):
    p = os.path.join(CACHE, name + '.npy')
    if os.path.exists(p): return np.load(p)
    from scipy.ndimage import gaussian_filter
    S = 1024; rng = np.random.default_rng({'web': 3, 'stars': 5, 'dust': 9}[name]); img = np.zeros((S, S), np.float32)
    if name == 'web':                            # galaxies strung along a 2D cosmic web (decorative)
        from scipy.spatial import cKDTree
        seeds = rng.uniform(0, 1, (46, 2)); S9 = np.concatenate([seeds + (dx, dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1)]); tree = cKDTree(S9)
        C = rng.uniform(0, 1, (900000, 2)); d, _ = tree.query(C, k=3)
        p_ = 0.012 + 0.9 * np.exp(-(d[:, 1] - d[:, 0]) / 0.011) + 0.7 * np.exp(-(d[:, 2] - d[:, 0]) / 0.028)
        C = C[rng.uniform(0, 1.7, len(C)) < p_]
        np.add.at(img, ((C[:, 1] * S).astype(int) % S, (C[:, 0] * S).astype(int) % S), rng.uniform(0.25, 1.0, len(C)).astype(np.float32))
        img = gaussian_filter(img, 0.8, mode='wrap') * 2.2 + gaussian_filter(img, 5, mode='wrap') * 3.0
    elif name == 'stars':
        n = 3200; xs, ys = rng.integers(0, S, n), rng.integers(0, S, n); b = rng.uniform(0, 1, n) ** 3.2
        np.add.at(img, (ys, xs), (0.5 + 6 * b).astype(np.float32)); small = gaussian_filter(img, 0.9, mode='wrap') * 3.0
        big = np.zeros_like(img); k = b > 0.55; np.add.at(big, (ys[k], xs[k]), (b[k] * 30).astype(np.float32))
        img = small + gaussian_filter(big, 2.6, mode='wrap')
    else:
        n = 260; xs, ys = rng.integers(0, S, n), rng.integers(0, S, n); np.add.at(img, (ys, xs), rng.uniform(4, 16, n).astype(np.float32))
        img = gaussian_filter(img, 7, mode='wrap') * 40 + gaussian_filter(img, 1.6, mode='wrap') * 2
    img = np.clip(img / np.percentile(img, 99.7), 0, 1).astype(np.float32); np.save(p, img); return img
TILES = {}
@functools.lru_cache(64)
def tile_scaled(name, variant, period):
    if name not in TILES: TILES[name] = _tile(name)
    t = np.rot90(TILES[name], variant % 4)
    if (variant // 4) % 2: t = t[:, ::-1]
    return cv2.resize(np.ascontiguousarray(t), (period, period), interpolation=cv2.INTER_AREA if period < 1024 else cv2.INTER_LINEAR)
def add_field(canvas, name, z, fx, fy, color, strength=1.0):
    """Self-similar texture: octave j has a fixed physical scale, so zooming 2x about the focus maps z -> z+1 exactly."""
    n = canvas.shape[0]; col = np.asarray(color, np.float32)
    for dj, wgt in ((-1, 0.42), (0, 1.0), (1, 0.42)):
        j = z + dj; period = int(round(n * 0.5 * 2.0 ** (z - j))); t = tile_scaled(name, j % 8, period)
        xs = (np.arange(n) - int(round(fx))) % period; ys = (np.arange(n) - int(round(fy))) % period
        canvas += t[np.ix_(ys, xs)][..., None] * (col * (wgt * strength))


def add_grid(canvas, fx, fy, col=(0.31, 0.47, 0.78), a=0.085):
    n = canvas.shape[0]; g = n / 8.0; c = np.asarray(col, np.float32) * a
    for k in range(-9, 10):
        x = int(round(fx + k * g)); y = int(round(fy + k * g))
        if 0 <= x < n - 1: canvas[:, x:x + 2] += c
        if 0 <= y < n - 1: canvas[y:y + 2, :] += c


class Sprite:
    def __init__(self, name):
        a = np.asarray(Image.open(os.path.join(A, name + '.png')).convert('RGBA')).astype(np.float32) / 255
        self.levels = [np.dstack([a[..., :3] * a[..., 3:4], a[..., 3:4]])]
        while self.levels[-1].shape[0] > 80:
            self.levels.append(cv2.resize(self.levels[-1], None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA))
    def paste(self, canvas, cx, cy, size_px, alpha=1.0, squash=1.0, rot=0.0):
        """Composite onto a float RGB canvas; the sprite's full image spans size_px pixels, centred on (cx, cy)."""
        if size_px < 1.5 or alpha <= 0.004: return
        lv = 0
        while lv + 1 < len(self.levels) and self.levels[lv + 1].shape[0] >= size_px: lv += 1
        src = self.levels[lv]; n = src.shape[0]; s = size_px / n
        h, w = canvas.shape[:2]; half = size_px * (0.72 if rot else 0.5) + 2
        x0 = max(0, int(cx - half)); x1 = min(w, int(cx + half) + 1); y0 = max(0, int(cy - half)); y1 = min(h, int(cy + half) + 1)
        if x1 <= x0 or y1 <= y0: return
        c, sn = math.cos(rot), math.sin(rot)
        M = np.array([[s * c, -s * squash * sn, cx - x0 - (s * c * n / 2 - s * squash * sn * n / 2)],
                      [s * sn, s * squash * c, cy - y0 - (s * sn * n / 2 + s * squash * c * n / 2)]], np.float32)
        out = cv2.warpAffine(src, M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
        roi = canvas[y0:y1, x0:x1]; roi *= (1 - out[..., 3:4] * alpha); roi += out[..., :3] * alpha
SPR = {}
def spr(name):
    if name not in SPR: SPR[name] = Sprite(name)
    return SPR[name]


# ================================================================== what is in the piece
# size = true width in metres; fill = fraction of the sprite image the object's body spans; off = (x, y) offset of its centre
# from the focus in metres (the focus is 'us'); hi = (ratio at which it starts to fade, ratio where it is gone)
OBJ = [
 dict(key='universe', size=U, sprite='universe', off=((0.5 - focus(0)) * U, 0), label='THE OBSERVABLE UNIVERSE', sub='93 billion light-years across', hero=0, hi=(2.4, 6.0), lo=(0, 1e-9)),
 dict(key='laniakea', size=520e6 * LY, sprite='laniakea', off=(145e6 * LY, 0), label='LANIAKEA SUPERCLUSTER', sub='about 520 million light-years across', hero=7),
 dict(key='andromeda', size=2.5e6 * LY, kind='andromeda', label='MILKY WAY → ANDROMEDA', sub='2.5 million light-years apart', hero=14),
 dict(key='milkyway', size=100_000 * LY, sprite='milkyway', off=(0, -26_000 * LY), label='THE MILKY WAY', sub='about 100,000 light-years across', hero=19, lo=(0.0, 1e-9)),
 dict(key='proxima', size=4.2465 * LY, kind='proxima', label='SUN → PROXIMA CENTAURI', sub='about 4.2 light-years apart', hero=33),
 dict(key='orbits', size=2 * 30.07 * AU, kind='orbits', label='THE PLANETS’ ORBITS', sub='Neptune’s orbit: 9 billion km across', hero=46),
 dict(key='sun', size=2 * 695_700e3, sprite='sun', label='THE SUN', sub='1.39 million km wide', hero=58, hi=(1.0, 1.9)),
 dict(key='earthmoon', size=384_400e3, kind='earthmoon', label='EARTH → MOON', sub='384,400 km apart (average)', hero=60, lo=(0.2, 0.45), hi=(1.2, 2.2)),
 dict(key='earth', size=2 * 6_371e3, sprite='earth', label='EARTH', sub='12,742 km wide', hero=65, lo=(0.008, 0.016)),
 dict(key='person', size=1.7, sprite='person', label='YOU', sub='about 1.7 m tall', hero=88),
 dict(key='rbc', size=7.8e-6, sprite='rbc', label='A RED BLOOD CELL', sub='about 7.8 micrometers wide', hero=106),
 dict(key='virus', size=100e-9, sprite='virus', label='A FLU VIRUS', sub='about 100 nanometers wide', hero=112, lo=(0.07, 0.14)),
 dict(key='dna', size=2.0e-9, sprite='dna', fill=0.30, label='DNA', sub='the double helix is 2 nanometers wide', hero=118, lo=(0.24, 0.36), hi=(2.4, 4.5)),
 dict(key='atom', size=2 * 0.529177e-10, sprite='atom', fill=0.30, label='A HYDROGEN ATOM', sub='ring: about 0.1 nanometers · dots: where its electron can be', hero=121, lo=(0.12, 0.25), hi=(2.2, 4.5)),
 dict(key='proton', size=2 * 0.8408e-15, sprite='proton', label='A PROTON', sub='about 1.7 femtometers wide', hero=138),
 dict(key='probe', size=1e-20, kind='probe', label='DEEPEST WE HAVE PROBED', sub='about 10^{−20} meters', hero=156),
 dict(key='planck', size=PL, kind='planck', label='THE PLANCK LENGTH', sub='1.6 × 10^{−35} meters · picture: artist’s impression', hero=205),
]
OBJK = {o['key']: o for o in OBJ}
for o in OBJ: o['hr'] = o['size'] / (U / 2 ** o['hero'])      # share of the piece it spans at its own stop
REG = [(0, 'web', (0.50, 0.62, 1.0), 0.55), (9, 'web', (0.50, 0.62, 1.0), 0.50), (13, 'stars', (0.70, 0.80, 1.0), 1.05), (27, 'stars', (0.70, 0.80, 1.0), 1.0), (32, 'stars', (0.70, 0.80, 1.0), 0.36),
       (35, 'stars', (0.70, 0.80, 1.0), 0.36), (41, 'stars', (0.70, 0.80, 1.0), 1.0),
       (50, 'stars', (0.75, 0.82, 1.0), 0.60), (64, 'stars', (0.70, 0.85, 1.0), 0.45), (70, 'dust', (0.35, 0.62, 0.50), 0.50), (92, 'dust', (0.85, 0.62, 0.38), 0.50),
       (100, 'dust', (1.0, 0.32, 0.34), 0.60), (114, 'dust', (0.95, 0.38, 0.55), 0.55), (120, 'dust', (0.30, 0.78, 1.0), 0.55), (136, 'dust', (1.0, 0.60, 0.32), 0.50),
       (146, 'dust', (0.62, 0.42, 1.0), 0.55), (206, 'dust', (0.62, 0.42, 1.0), 0.55)]
def regime(n):
    for (a, ta, ca, sa), (b, tb, cb, sb) in zip(REG, REG[1:]):
        if n < b:
            x = (n - a) / (b - a); return ta, tuple(ca[i] + (cb[i] - ca[i]) * x for i in range(3)), sa + (sb - sa) * x
    return REG[-1][1], REG[-1][2], REG[-1][3]


class Overlay:
    """Lazy PIL layer for labels and line art drawn inside the piece (they zoom with it)."""
    def __init__(self): self.im = None; self.d = None
    def draw(self):
        if self.im is None: self.im = Image.new('RGBA', (R, R), (0, 0, 0, 0)); self.d = ImageDraw.Draw(self.im)
        return self.d
    def onto(self, canvas):
        if self.im is None: return
        a = np.asarray(self.im).astype(np.float32) / 255; al = a[..., 3:4]
        canvas *= (1 - al); canvas += a[..., :3] * al
def tag(d, xy, s, size, col, anchor='lm', alpha=1.0):
    if alpha <= 0.02: return
    d.text(xy, s, font=font(FD, size), fill=tuple(col) + (int(255 * alpha),), anchor=anchor, stroke_width=max(2, size // 9), stroke_fill=(4, 6, 14, int(255 * alpha)))
def here_marker(d, fx, fy, alpha, text='YOU ARE HERE'):
    if alpha <= 0.02: return
    a = int(255 * alpha)
    d.ellipse((fx - 15, fy - 15, fx + 15, fy + 15), outline=GOLD + (a,), width=4); d.ellipse((fx - 4, fy - 4, fx + 4, fy + 4), fill=GOLD + (a,))
    d.line((fx + 12, fy + 12, fx + 44, fy + 52), fill=GOLD + (a,), width=3); tag(d, (fx + 50, fy + 62), text, 34, GOLD, 'lm', alpha)


def draw_objects(canvas, ov, Wn, fx, fy, n):
    """Everything that belongs in a piece Wn metres wide, at true scale (R pixels = Wn)."""
    ppm = R / Wn
    for o in OBJ:
        r = o['size'] / Wn                      # how much of the piece's width the thing spans
        lo = o.get('lo', (0.010, 0.028)); hi = o.get('hi', (3.0, 6.5)); k = o.get('kind', 'sprite')
        if k in ('probe',): continue
        a = ease(ramp(r, lo[0], lo[1])) * (1 - ease(ramp(r, hi[0], hi[1])))
        if k == 'planck': a = ease(ramp(r, 0.05, 0.45))
        if a <= 0.004: continue
        ox, oy = o.get('off', (0, 0)); cx = fx + ox * ppm; cy = fy + oy * ppm; px = o['size'] * ppm
        lab = a if o['hr'] / 1.45 <= r <= o['hr'] * 1.45 else 0.0     # words only at the thing's own stop (so they never double up in a zoom)
        if k == 'sprite':
            spr(o['sprite']).paste(canvas, cx, cy, px / o.get('fill', 0.8), a)
            if o['key'] == 'atom' and a > 0.3:   # the Bohr diameter, drawn to scale
                d = ov.draw(); rr = px / 2
                for wd, colr, al in ((11, (4, 6, 14), int(200 * a)), (5, GOLD, int(255 * a))):
                    for i in range(0, 48, 2): d.arc((cx - rr, cy - rr, cx + rr, cy + rr), i * 7.5, i * 7.5 + 7.5, fill=colr + (al,), width=wd)
                tag(d, (cx, cy - rr - 44), '0.1 nm', 52, GOLD, 'mm', lab)
        elif k == 'planck':
            spr('foam').paste(canvas, R / 2, R / 2, R * max(1.0, 1.25 * r / 0.945), a)
        elif k == 'andromeda':
            d = ov.draw(); x1 = cx + px                      # Milky Way at the focus, Andromeda 2.5 million ly to the right
            spr('milkyway').paste(canvas, x1, cy, 152_000 * LY * ppm / 0.8, a, squash=0.42, rot=math.radians(-35))
            for x in np.arange(cx + 0.05 * px, x1 - 0.07 * px, 30): d.line((x, cy, min(x + 16, x1), cy), fill=(150, 180, 230, int(210 * a)), width=4)
            tag(d, (x1, cy - 0.07 * px - 34), 'ANDROMEDA', 50, CYAN, 'mm', lab); tag(d, (cx, cy - 0.07 * px - 34), 'MILKY WAY', 50, CYAN, 'mm', lab)
            tag(d, ((cx + x1) / 2, cy + 56), '2.5 million light-years', 54, WHITE, 'mm', lab); tag(d, ((cx + x1) / 2, cy + 116), 'both galaxies drawn to scale', 44, GREY, 'mm', lab)
        elif k == 'proxima':
            d = ov.draw(); x1 = cx + px
            for x in np.arange(cx + 26, x1 - 26, 30): d.line((x, cy, min(x + 16, x1), cy), fill=(150, 180, 230, int(210 * a)), width=4)
            for (x, c, nm) in ((cx, (255, 222, 140), 'SUN'), (x1, (255, 130, 100), 'PROXIMA CENTAURI')):
                for rr, aa in ((30, 36), (17, 90), (9, 255)): d.ellipse((x - rr, cy - rr, x + rr, cy + rr), fill=c + (int(aa * a),))
                tag(d, (x, cy - 70), nm, 50, c, 'mm', lab)
            tag(d, ((cx + x1) / 2, cy + 60), '4.2 light-years', 54, WHITE, 'mm', lab); tag(d, ((cx + x1) / 2, cy + 120), 'star dots not to scale', 44, GREY, 'mm', lab)
        elif k == 'orbits':
            d = ov.draw(); al = int(255 * a)
            for au, col, nm in ((0.387, (200, 190, 180), ''), (0.723, (240, 200, 140), ''), (1.0, (110, 170, 255), ''), (1.524, (230, 120, 90), ''),
                                (5.203, (230, 190, 150), 'Jupiter'), (9.537, (235, 215, 160), 'Saturn'), (19.19, (150, 220, 230), 'Uranus'), (30.07, (120, 150, 255), 'Neptune')):
                rr = au * AU * ppm
                if rr < 3: continue
                d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=col + (int(al * 0.85),), width=4)
                an = {'Jupiter': 0.9, 'Saturn': 2.3, 'Uranus': 3.9, 'Neptune': 5.4}.get(nm, au * 7.0)
                px_, py_ = cx + rr * math.cos(an), cy - rr * math.sin(an); d.ellipse((px_ - 10, py_ - 10, px_ + 10, py_ + 10), fill=col + (al,))
                if nm: tag(d, (px_ + 18, py_ - 28), nm.upper(), 42, col, 'lm', lab)
            for rr, aa in ((18, 60), (9, 255)): d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=(255, 222, 130, int(aa * a)))
            tag(d, (cx, cy + 52), 'SUN', 40, (255, 222, 130), 'mm', lab); tag(d, (R / 2, R - 54), 'orbits to scale · planet dots not to scale', 44, GREY, 'mm', lab)
        elif k == 'earthmoon':
            d = ov.draw(); x1 = cx + px; es = 2 * 6_371e3 * ppm; ms = 2 * 1_737.4e3 * ppm
            for x in np.arange(cx + es / 2 + 12, x1 - ms / 2 - 12, 30): d.line((x, cy, min(x + 16, x1), cy), fill=(150, 180, 230, int(210 * a)), width=4)
            d.ellipse((x1 - ms / 2, cy - ms / 2, x1 + ms / 2, cy + ms / 2), fill=(196, 196, 200, int(255 * a)))
            tag(d, (x1, cy - ms / 2 - 40), 'MOON', 50, (210, 210, 220), 'mm', lab); tag(d, (cx, cy - es / 2 - 40), 'EARTH', 50, CYAN, 'mm', lab)
            tag(d, ((cx + x1) / 2, cy + 60), '384,400 km', 54, WHITE, 'mm', lab); tag(d, ((cx + x1) / 2, cy + 120), 'sizes and distance to scale', 44, GREY, 'mm', lab)
    if n is not None:
        if n >= 140:                               # below the proton: nothing has been measured
            aq = ease(ramp(n, 141, 156)) * (1 - ease(ramp(n, 198, 203)))
            if aq > 0.02:
                d = ov.draw(); d.text((R / 2, R / 2), '?', font=font(FB, 620), fill=(170, 120, 255, int(70 * aq)), anchor='mm')


@functools.lru_cache(8)
def state_img(zone, idx):
    """The piece at rest in a given state, R x R, uint8 RGB."""
    c = np.zeros((R, R, 3), np.float32); ov = Overlay()
    if zone == 'omni':
        im = np.asarray(Image.open(os.path.join(A, 'omniverse.png')).convert('RGB').resize((R, R), Image.LANCZOS)).astype(np.float32) / 255
        if idx % 2: im = im[:, ::-1]
        if (idx // 2) % 2: im = im[::-1]
        c[:] = im * 0.92
    elif zone in ('page', 'teg'):
        c[:] = (0.030, 0.012, 0.050) if zone == 'page' else (0.016, 0.018, 0.058)
        add_field(c, 'web', idx, R / 2, R / 2, (1.0, 0.42, 0.86) if zone == 'page' else (0.56, 0.52, 1.0), 0.62); add_grid(c, R / 2, R / 2, (0.6, 0.4, 0.9))
        if zone == 'teg' and idx == 0:           # the thought experiment: our whole observable universe ... and its exact copy
            d = ov.draw(); y = R * 0.5
            for x, nm in ((R * 0.2, 'EVERYTHING WE CAN SEE'), (R * 0.8, 'AN EXACT COPY')):
                spr('universe').paste(c, x, y, 170, 1.0); tag(d, (min(max(x, 345), R - 230), y - 130), nm, 46, WHITE, 'mm')
            for x in np.arange(R * 0.2 + 100, R * 0.8 - 100, 34): d.line((x, y, x + 18, y), fill=(200, 170, 255, 230), width=5)
            draw_words(d, R / 2, y + 130, parse_rich('about 10^{10^{115}} meters apart'), FD, 58, col=VIOLET, anchor='m')
            tag(d, (R / 2, y + 196), 'dots not to scale', 44, GREY, 'mm')
    elif zone == 'guth':
        x = idx / NT; c[:] = (0.018 - 0.004 * x, 0.016 + 0.004 * x, 0.056)
        fx = tfocus(idx) * R; col = tuple(a + (b - a) * x for a, b in zip((0.62, 0.50, 1.0), (0.50, 0.62, 1.0)))
        add_field(c, 'web', idx - NT, fx, R / 2, col, 0.58); add_grid(c, fx, R / 2, (0.45, 0.42, 0.85))
        r = 2.0 ** (idx - NT)
        if r > 0.003:
            a = ease(ramp(r, 0.003, 0.007)); spr('universe').paste(c, fx, R / 2, r * R / 0.8, a)
    else:
        n = idx; Wn = U / 2 ** n; name, col, st = regime(n); fx = focus(n) * R
        c[:] = (0.014, 0.020, 0.056)
        if n > 141: c += np.array((0.035, 0.008, 0.07), np.float32) * ease(ramp(n, 141, 156))
        near = min(abs(o['hero'] - n) for o in OBJ if o.get('kind') != 'probe')
        add_field(c, name, n, fx, R / 2, col, st * (0.45 + 0.55 * ease(ramp(near, 0.5, 3.0))) * (0.0 if n >= 204 else 1.0)); add_grid(c, fx, R / 2)
        draw_objects(c, ov, Wn, fx, R / 2, n)
    ov.onto(c)
    return (np.clip(c, 0, 1) * 255).astype(np.uint8)
@functools.lru_cache(8)
def state_small(zone, idx): return cv2.resize(state_img(zone, idx), (P, P), interpolation=cv2.INTER_AREA)


# ================================================================== per-frame event lookup
T = TL
NF = T.total
CUTS = sorted(T.cuts, key=lambda c: c['F'])
ACTIVE = [None] * NF
def _index():
    keys = sorted(T.state_keys, key=lambda k: k[0]); ki = 0; cur = keys[0][1]
    for f in range(NF):
        while ki + 1 < len(keys) and keys[ki + 1][0] <= f: ki += 1; cur = keys[ki][1]
        ACTIVE[f] = ('static', cur)
    for ci, c in enumerate(CUTS):
        if c['kind'] == 'hook':
            for f in range(0, c['F']): ACTIVE[f] = ('freeze', ci)
        for t in range(c['sl']):
            if c['F'] + t < NF: ACTIVE[c['F'] + t] = ('slice', ci, t)
        for t in range(c['tl']):
            if c['F'] + c['sl'] + t < NF: ACTIVE[c['F'] + c['sl'] + t] = ('trans', ci, t)
    for mi, m in enumerate(T.morphs):
        for t in range(m['n']):
            if m['F'] + t < NF: ACTIVE[m['F'] + t] = ('morph', mi, t)
_index()
CUTF = np.array([c['F'] for c in CUTS])
MEASF = np.array([c['F'] for c in CUTS if c['b'][0] == 'meas'])
GUTHF = np.array([c['F'] for c in CUTS if c['b'][0] == 'guth'])
CAPS = sorted(T.caps)
CAPS = [(a, min(b, CAPS[i + 1][0] - 2) if i + 1 < len(CAPS) else b, t) for i, (a, b, t) in enumerate(CAPS)]
HUDS = sorted(T.huds, key=lambda h: h[0])


# ================================================================== drawing helpers on the frame (uint8 RGB numpy)
def blend_rgba(frame, rgba, x, y, alpha=1.0):
    """Alpha-composite a uint8 RGBA array (straight alpha) at (x, y)."""
    h, w = rgba.shape[:2]; x0 = max(0, x); y0 = max(0, y); x1 = min(W, x + w); y1 = min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    src = rgba[y0 - y:y1 - y, x0 - x:x1 - x]; a = src[..., 3:4].astype(np.uint16)
    if alpha != 1.0: a = (a * alpha).astype(np.uint16)
    roi = frame[y0:y1, x0:x1]
    roi[:] = ((roi.astype(np.uint16) * (255 - a) + src[..., :3].astype(np.uint16) * a + 127) // 255).astype(np.uint8)
_prof = {}
def add_vline(frame, x, y0, y1, color, inten, sigma=7.0, core=1.6):
    """Additive glowing vertical line (white-hot core + coloured halo)."""
    if inten <= 0.01 or y1 <= y0: return
    hw = int(sigma * 3.5); key = (sigma, core)
    if key not in _prof:
        dx = np.arange(-hw, hw + 1, dtype=np.float32); _prof[key] = (np.exp(-(dx / sigma) ** 2), np.exp(-(dx / core) ** 2))
    halo, cor = _prof[key]; xa = int(round(x)); xs0 = max(0, xa - hw); xs1 = min(W, xa + hw + 1); y0 = max(0, int(y0)); y1 = min(H, int(y1))
    if xs1 <= xs0 or y1 <= y0: return
    sl = slice(xs0 - (xa - hw), xs1 - (xa - hw))
    add = (halo[sl][None, :, None] * np.asarray(color, np.float32)[None, None, :] * 0.75 + cor[sl][None, :, None] * 255.0) * inten
    roi = frame[y0:y1, xs0:xs1].astype(np.float32); roi += add; frame[y0:y1, xs0:xs1] = np.clip(roi, 0, 255).astype(np.uint8)
def glow_dot(frame, x, y, rad, color, inten):
    x0 = max(0, int(x - rad * 3)); x1 = min(W, int(x + rad * 3) + 1); y0 = max(0, int(y - rad * 3)); y1 = min(H, int(y + rad * 3) + 1)
    if x1 <= x0 or y1 <= y0: return
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32); g = np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (rad * rad))
    roi = frame[y0:y1, x0:x1].astype(np.float32); roi += g[..., None] * (np.asarray(color, np.float32) * inten + 255.0 * inten * g[..., None] ** 3)
    frame[y0:y1, x0:x1] = np.clip(roi, 0, 255).astype(np.uint8)
def sparks(frame, x, y, n, seed, scale=1.0):
    rng = np.random.default_rng(seed)
    for _ in range(n):
        an = rng.uniform(-math.pi, 0) if rng.uniform() < 0.75 else rng.uniform(0, math.pi); ln = rng.uniform(18, 70) * scale; st = rng.uniform(4, 18) * scale
        p0 = (int(x + math.cos(an) * st), int(y + math.sin(an) * st)); p1 = (int(x + math.cos(an) * (st + ln)), int(y + math.sin(an) * (st + ln)))
        cv2.line(frame, p0, p1, (255, int(rng.uniform(200, 250)), int(rng.uniform(120, 220))), 2 if rng.uniform() < 0.6 else 1, cv2.LINE_AA)
DEP = (22, -15)
def slab(frame, x0, y0, x1, y1, img, col, edge=1.0, faces=True):
    """A piece: content image, thin 3D top/right faces and a coloured rim."""
    x0, y0, x1, y1 = int(round(x0)), int(round(y0)), int(round(x1)), int(round(y1))
    if x1 - x0 < 2: return
    dx, dy = DEP
    if faces:
        cv2.fillPoly(frame, [np.array([(x0, y0), (x1, y0), (x1 + dx, y0 + dy), (x0 + dx, y0 + dy)], np.int32)], (36, 50, 96), cv2.LINE_AA)
        cv2.fillPoly(frame, [np.array([(x1, y0), (x1 + dx, y0 + dy), (x1 + dx, y1 + dy), (x1, y1)], np.int32)], (20, 28, 60), cv2.LINE_AA)
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    if xb > xa and yb > ya: frame[ya:yb, xa:xb] = img[ya - y0:yb - y0, xa - x0:xb - x0]
    c = tuple(int(v * edge) for v in col)
    cv2.rectangle(frame, (x0, y0), (x1, y1), c, 3, cv2.LINE_AA)
    if faces:
        c2 = tuple(int(v * 0.6) for v in c)
        for p, q in (((x1, y0), (x1 + dx, y0 + dy)), ((x0, y0), (x0 + dx, y0 + dy)), ((x0 + dx, y0 + dy), (x1 + dx, y0 + dy)), ((x1 + dx, y0 + dy), (x1 + dx, y1 + dy)), ((x1, y1), (x1 + dx, y1 + dy))):
            cv2.line(frame, p, q, c2, 2, cv2.LINE_AA)
def zone_col(zone, f=0):
    if zone == 'meas': return GOLD
    return VIOLET


# ================================================================== the tile
def kept_view(cut, s):
    """The kept half while it grows back to a full tile: old state zoomed about the focus, cross-fading to the new state."""
    keep = cut['keep']; A_ = state_img(*cut['a']); B_ = state_img(*cut['b'])
    wk = int(round(P * (1 + s) / 2)); hv = R / (1 + s)
    ya = int(round(R / 2 - hv / 2)); yb = int(round(R / 2 + hv / 2)); xa = 0 if keep == 0 else R // 2
    out = cv2.resize(A_[ya:yb, xa:xa + R // 2], (wk, P), interpolation=cv2.INTER_AREA if s < 0.25 else cv2.INTER_LINEAR)
    hb = min(P, wk); b = cv2.resize(B_, (wk, wk), interpolation=cv2.INTER_AREA)
    if wk > P: b = b[(wk - P) // 2:(wk - P) // 2 + P]
    y0 = (P - hb) // 2; wB = np.full((hb, 1, 1), s, np.float32)
    if hb < P:
        fz = max(4, int(hb * 0.14)); rp = np.linspace(0, 1, fz, dtype=np.float32) ** 1.0; wB[:fz, 0, 0] *= rp; wB[-fz:, 0, 0] *= rp[::-1]
    seg = out[y0:y0 + hb].astype(np.float32); seg += (b.astype(np.float32) - seg) * wB; out[y0:y0 + hb] = seg.astype(np.uint8)
    return out


def draw_tile(frame, f):
    """Returns (cut, tau, phase) for effects."""
    act = ACTIVE[f]; kind = act[0]
    if kind == 'static':
        z = act[1]; slab(frame, TX0, TY0, TX0 + P, TY0 + P, state_small(*z), zone_col(z[0]), edge=0.88 + 0.12 * math.sin(f * 2 * math.pi / 75))   # the rim breathes while the piece rests
        return None
    if kind == 'morph':
        m = T.morphs[act[1]]; x = ease((act[2] + 1) / m['n']); a = state_img(*m['a']); b = state_small(*m['b'])
        if m['style'] == 'zoom':
            zf = 1 + 5 * x * x; half = R / zf / 2; c0 = int(R / 2 - half); c1 = int(R / 2 + half)
            av = cv2.resize(a[c0:c1, c0:c1], (P, P), interpolation=cv2.INTER_LINEAR)
        else: av = state_small(*m['a'])
        img = cv2.addWeighted(av, 1 - x, b, x, 0)
        ca = np.array(zone_col(m['a'][0]), np.float32); cb = np.array(zone_col(m['b'][0]), np.float32)
        slab(frame, TX0, TY0, TX0 + P, TY0 + P, img, tuple(ca + (cb - ca) * x))
        return None
    cut = CUTS[act[1]]; col = zone_col(cut['a'][0])
    if kind in ('freeze', 'slice'):
        slab(frame, TX0, TY0, TX0 + P, TY0 + P, state_small(*cut['a']), col)
        return (cut, act[2] if kind == 'slice' else -1, kind)
    t = act[2]; s = ease((t + 1) / cut['tl']); keep = cut['keep']; old = state_small(*cut['a'])
    # the half that is thrown away: slides off, drops, tips over and fades
    dirx = 1 if keep == 0 else -1; hx0 = P // 2 if keep == 0 else 0; half = old[:, hx0:hx0 + P // 2]
    al = (1 - s) ** 1.3
    if al > 0.02:
        ox = dirx * (0.11 * P * (1 - (1 - s) ** 2)); oy = 0.52 * P * s * s; ang = -dirx * 14 * s; sc = 1 - 0.10 * s
        cxh = TX0 + hx0 + P / 4 + ox; cyh = CY + oy
        bw, bh = int(P * 0.5 + 260), int(P + 260)
        M = cv2.getRotationMatrix2D((P / 4, P / 2), ang, sc); M[0, 2] += bw / 2 - P / 4; M[1, 2] += bh / 2 - P / 2
        rgba = np.dstack([half, np.full((P, P // 2, 1), 255, np.uint8)]); cv2.rectangle(rgba, (0, 0), (P // 2 - 1, P - 1), tuple(int(v * 0.6) for v in GREY) + (255,), 3)
        warped = cv2.warpAffine(rgba, M, (bw, bh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
        blend_rgba(frame, warped, int(cxh - bw / 2), int(cyh - bh / 2), al)
    # the half that stays grows back into a full piece
    wk = int(round(P * (1 + s) / 2)); cxk = (CX - P / 4 if keep == 0 else CX + P / 4) * (1 - s) + CX * s
    x0 = int(round(cxk - wk / 2)); slab(frame, x0, TY0, x0 + wk, TY0 + P, kept_view(cut, s), col)
    return (cut, t, 'trans', x0, wk)


# ================================================================== the sword
SWN = ['rest', 'hero', 'w1', 'w2', 'w3', 'w4', 's1', 's2', 's3', 'ft', 'r1', 'r2', 'r3', 'r4', 'r5', 'in', 'out', 'f1', 'f2', 'ff']
SW = {}
def sword(name):
    if name not in SW:
        a = np.asarray(Image.open(os.path.join(A, 'sw_' + name + '.png')).convert('RGBA'))
        ys, xs = np.where(a[..., 3] > 2)
        if len(xs) == 0: SW[name] = (np.zeros((1, 1, 4), np.uint8), 0, 0)
        else: SW[name] = (np.ascontiguousarray(a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]), int(xs.min()), int(ys.min()))
    return SW[name]
POST = {'slow': ['s1', 's2', 's3', 'ft', 'r1', 'r2', 'r3', 'r4', 'r5'], 'med': ['s1', 's2', 's3', 'ft', 'r1', 'r2', 'r4', 'r5'], 'fast': ['f1', 'f2', 'out'], 'vfast': ['ff', 'out'],
        'hook': ['f2', 'ft', 'r1', 'r2', 'r3', 'r4', 'r5']}
PRE = {'slow': ['w1', 'w2', 'w3', 'w4'], 'med': ['w2', 'w3', 'w4'], 'fast': ['in'], 'vfast': ['in'], 'hook': []}
POST['slow2'] = POST['slow']; PRE['slow2'] = PRE['slow']
CALM = ('slow', 'slow2', 'med', 'hook')
def sword_at(f):
    """-> (sprite name or None, alpha)."""
    i = int(np.searchsorted(CUTF, f, side='right')) - 1
    prev = CUTS[i] if i >= 0 else None; nxt = CUTS[i + 1] if i + 1 < len(CUTS) else None
    if nxt is not None and nxt['kind'] == 'hook' and f < nxt['F']: return 'hero', 1.0
    if prev is not None:
        tp = f - prev['F']
        if tp < len(POST[prev['kind']]) and not (nxt is not None and nxt['F'] - f <= len(PRE[nxt['kind']])): return POST[prev['kind']][tp], 1.0
    if nxt is not None:
        tn = nxt['F'] - f; pre = PRE[nxt['kind']]
        if tn <= len(pre): return pre[len(pre) - tn], 1.0
    def calm(g):
        j = int(np.searchsorted(CUTF, g, side='right')) - 1
        p = CUTS[j] if j >= 0 else None; q = CUTS[j + 1] if j + 1 < len(CUTS) else None
        okp = p is None or p['kind'] in CALM or g - p['F'] >= 14
        okn = q is None or q['kind'] in CALM or q['F'] - g >= 14
        return okp and okn
    a = sum(1.0 for g in range(f - 3, f + 1) if g >= 0 and calm(g)) / 4.0
    return ('rest', a) if a > 0 else (None, 0)


# ================================================================== read-outs
def pill(d, x, y, s, size, bgc, fg=INK, alpha=1.0, anchor='l', fp=FD):
    if alpha <= 0.02: return 0
    words = parse_rich(s); w = line_w(words, fp, size) + size * 1.1; h = size * 1.6
    x0 = x - w / 2 if anchor == 'm' else x
    d.rounded_rectangle((x0, y - h / 2, x0 + w, y + h / 2), h / 2, fill=tuple(bgc) + (int(238 * alpha),))
    draw_words(d, x0 + size * 0.55, y + size * 0.36, words, fp, size, col=fg, gold=fg, alpha=alpha, stroke=0)
    return w
def n_meas(f): return int(np.searchsorted(MEASF, f, side='right'))
def n_guth(f): return int(np.searchsorted(GUTHF, f, side='right'))
def hud_state(f):
    cur = None; t0 = 0
    for hf, h in HUDS:
        if hf <= f: cur = h; t0 = hf
        else: break
    return cur, t0
REVEAL_F = T.marks['reveal']; LAND_F = T.marks['landing']


def draw_hud(d, f):
    h, t0 = hud_state(f)
    if h is None: return
    a = ease(ramp(f, t0, t0 + 8)); X = HUD_X; mode = h['mode']
    if mode == 'hook':
        a = 1 - ease(ramp(f, T.marks['hook1'] - 12, T.marks['hook1'] - 2)); xc = X + 360
        draw_words(d, xc, 228, parse_rich('CUT THE'), FB, 96, alpha=a, anchor='m')
        draw_words(d, xc, 366, parse_rich('OMNIVERSE'), FB, 118, col=GOLD, alpha=a, anchor='m')
        draw_words(d, xc, 472, parse_rich('IN HALF'), FB, 96, alpha=a, anchor='m')
        draw_words(d, xc, 540, parse_rich('again. and again. and again.'), FD, 38, col=GREY, alpha=a, anchor='m')
        for i, ln in enumerate(('HOW MANY CUTS UNTIL', 'THE SMALLEST LENGTH', 'PHYSICS CAN DESCRIBE?')):
            draw_words(d, xc, 664 + i * 64, parse_rich(ln), FB, 52, col=WHITE, alpha=a, anchor='m')
        return
    if mode in ('theory', 'guth'):
        if mode == 'guth':
            k = n_guth(f); h = dict(h, title='OUR WHOLE UNIVERSE (at least)', value=None, live=fmt_len(WT / 2 ** k), unit=None,
                                    sub=['inflation theory (Alan Guth’s worked example): at least 10^{23} × larger than what we can see', 'its true size is unknown'], cuts=f'{k} / 77')
        pill(d, X, 112, h.get('tag', 'THEORY ZONE'), 24, VIOLET, alpha=a)
        rich(d, X, 188, h['title'], FX, 36, col=WHITE, alpha=a)
        if h.get('value'):
            words = parse_rich(h['value']); vs = h.get('vsize', 150)
            while line_w(words, FB, vs) > 730: vs *= 0.94
            draw_words(d, X, 430, words, FB, vs, col=VIOLET if '?' not in h['value'] or len(h['value']) > 3 else WHITE, alpha=a)
            ys = 492
        else:
            words = parse_rich(h['live']); vs = 64
            while line_w(words, FB, vs) > 730: vs *= 0.95
            pill(d, X, 262, 'WIDTH OF THE PIECE', 22, (60, 46, 110), fg=(225, 210, 255), alpha=a)
            draw_words(d, X, 372, words, FB, vs, col=WHITE, alpha=a)
            ys = 400
        if h.get('unit'): rich(d, X, ys, h['unit'], FD, 40, col=WHITE, alpha=a)
        y = ys + 62
        for s_ in h.get('sub', []):
            for ln in wrap_rich(s_, FS, 30, 735, k=0.72, minsize=0):
                draw_words(d, X, y, ln, FS, 30, col=GREY, alpha=a, stroke=2); y += 42
            y += 6
        if h.get('cuts') is not None:
            rich(d, X, 716, 'CUTS MADE', FD, 26, col=GREY, alpha=a); rich(d, X, 784, h['cuts'], FB, 58, col=GOLD, alpha=a)
        return
    if mode == 'summary':
        rich(d, X, 170, 'OMNIVERSE → WHAT WE CAN SEE', FX, 32, col=VIOLET, alpha=a)
        draw_words(d, X, 330, parse_rich('> 10^{10^{122}}'), FB, 112, col=VIOLET, alpha=a); rich(d, X, 386, 'cuts · using one of the biggest sizes ever calculated', FS, 28, col=GREY, alpha=a, stroke=2)
        rich(d, X, 520, 'WHAT WE CAN SEE → PLANCK LENGTH', FX, 32, col=GOLD, alpha=a)
        w205 = rich(d, X, 690, '205', FB, 190, col=GOLD, alpha=a); rich(d, X + w205 + 26, 690, 'cuts', FB, 64, col=WHITE, alpha=a)
        rich(d, X, 748, 'every one of them shown, drawn to scale', FS, 28, col=GREY, alpha=a, stroke=2)
        return
    # ---------------- measured mode
    n = n_meas(f); revealed = f >= REVEAL_F
    rich(d, X, 150, 'CUT', FD, 42, col=GREY, alpha=a)
    wn = rich(d, X, 318, f'{n}', FB, 196, col=GOLD, alpha=a)
    rich(d, X + wn + 26, 318, '/ 205' if revealed else '/ ?', FB, 64, col=WHITE if revealed else GREY, alpha=a)
    rich(d, X, 420, 'WIDTH OF THE PIECE', FD, 28, col=GREY, alpha=a)
    words = parse_rich(fmt_len(U / 2 ** n)); vs = 54
    while line_w(words, FB, vs) > 730: vs *= 0.95
    draw_words(d, X, 492, words, FB, vs, col=WHITE, alpha=a)
    best = None
    for o in OBJ:
        dn = n - o['hero']
        if -3 <= dn <= 1 and (best is None or abs(dn) < abs(n - best['hero'])): best = o
    if best is not None:
        dn = n - best['hero']; ap = a * (1.0 if dn in (-1, 0) else 0.55 if dn in (-2, 1) else 0.28)
        colp = VIOLET if best['key'] in ('probe', 'planck') else CYAN
        pre = '' if best['key'] in ('universe', 'probe', 'planck') else '≈ '
        pill(d, X, 566, pre + best['label'], 30, colp, alpha=ap)
        for i, ln in enumerate(wrap_rich(best['sub'], FS, 30, 735, k=0.72, minsize=0)[:2]):
            draw_words(d, X, 632 + i * 40, ln, FS, 30, col=WHITE, alpha=ap * 0.95, stroke=2)
    elif 157 <= n < 203:
        pill(d, X, 566, 'NOBODY HAS EVER LOOKED THIS SMALL', 26, VIOLET, alpha=a)
    bx0, bx1, by = X, X + 730, 742                    # progress: 0 -> 205, total hidden until the reveal
    d.rounded_rectangle((bx0, by - 7, bx1, by + 7), 7, fill=(40, 52, 86, int(255 * a)))
    pos = bx0 + (bx1 - bx0) * n / 205.0
    d.rounded_rectangle((bx0, by - 7, max(bx0 + 14, pos), by + 7), 7, fill=GOLD + (int(255 * a),))
    for o in OBJ:
        if o['hero'] == 0: continue
        x = bx0 + (bx1 - bx0) * o['hero'] / 205.0; passed = n >= o['hero']
        d.line((x, by - 15, x, by + 15), fill=(WHITE if passed else (92, 102, 132)) + (int(255 * a),), width=2)
        if o['key'] == 'person' and passed: d.text((x, by + 36), 'YOU', font=font(FB, 22), fill=GOLD + (int(255 * a),), anchor='mm')
    d.text((bx0, by + 36), '0', font=font(FD, 22), fill=GREY + (int(255 * a),), anchor='mm')
    d.text((bx1, by + 36), '205' if revealed else '?', font=font(FB, 24), fill=(WHITE if revealed else GREY) + (int(255 * a),), anchor='mm')


def draw_caption(d, f):
    for a0, a1, text in CAPS:
        if a0 <= f < a1:
            al = ease(ramp(f, a0 - 1, a0 + 4)) * (1 - ease(ramp(f, a1 - 5, a1)))
            lines = wrap_rich(text, FD, 48, 1560); yb = H - 52 - (len(lines) - 1) * 76
            for i, ln in enumerate(lines):
                wl = line_w(ln, FD, 48, 0.74, 22); up = rise(ln, 48, 0.74); y = yb + i * 76
                d.rounded_rectangle((W / 2 - wl / 2 - 26, y - 46 - up * 0.72, W / 2 + wl / 2 + 26, y + 20), 14, fill=(0, 0, 0, int(176 * al)))
                draw_words(d, W / 2, y, ln, FD, 48, k=0.74, minsize=22, alpha=al, stroke=2, anchor='m')
            return


def draw_extras(d, f):
    d.text((W - 40, 50), 'EXPLORER MAN', font=font(FD, 24), fill=(200, 210, 230, 216), anchor='rm')
    ci = None
    for cf, ct in T.chapters:
        if cf <= f: ci = (cf, ct)
    if ci and ci[0] > 0:
        a = ease(ramp(f, ci[0], ci[0] + 10)) * (1 - ease(ramp(f, ci[0] + 110, ci[0] + 126)))
        zc = GOLD if f >= LAND_F else VIOLET
        pill(d, TX0, 84, ci[1].upper(), 25, zc, alpha=a)
    for f0, f1 in T.ff:
        if f0 <= f < f1 and ((f - f0) // 9) % 3 != 2:
            x, y = TX0 + 26, TY0 + 44; w = 318
            d.rounded_rectangle((x, y - 26, x + w, y + 26), 26, fill=(190, 140, 255, 240))
            for k in range(2): d.polygon([(x + 24 + k * 22, y - 13), (x + 24 + k * 22, y + 13), (x + 44 + k * 22, y)], fill=INK + (255,))
            d.text((x + 80, y + 1), 'FAST FORWARD', font=font(FB, 27), fill=INK + (255,), anchor='lm')


_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
FLASH = (np.exp(-(((_xx - CX) / 560.0) ** 2 + ((_yy - CY) / 470.0) ** 2))[..., None] * np.array([0.75, 0.9, 1.0], np.float32)[None, None, :]).astype(np.float32)
del _yy, _xx


def focus_screen(f):
    """Where the focus point is on screen right now -> (x, y, state, level, pixels per piece-width). Markers that must keep
    their size (YOU ARE HERE, the ring round the dot) are drawn here instead of inside the zooming piece."""
    act = ACTIVE[f]; kind = act[0]
    def fpos(st): return focus(st[1]) if st[0] == 'meas' else tfocus(st[1]) if st[0] == 'guth' else None
    if kind == 'static':
        st = act[1]; fp = fpos(st); return None if fp is None else (TX0 + fp * P, CY, st, float(st[1]), P)
    if kind == 'morph':
        m = T.morphs[act[1]]; fb = fpos(m['b'])
        if fb is None: return None
        return (TX0 + fb * P, CY, m['b'], float(m['b'][1]), P)
    c = CUTS[act[1]]; fp = fpos(c['a'])
    if fp is None: return None
    if kind in ('freeze', 'slice'): return (TX0 + fp * P, CY, c['a'], float(c['a'][1]), P)
    s = ease((act[2] + 1) / c['tl']); wk = P * (1 + s) / 2; cxk = (CX - P / 4 if c['keep'] == 0 else CX + P / 4) * (1 - s) + CX * s
    return (cxk - wk / 2 + (fp - 0.5 * c['keep']) * 2 * wk, CY, c['a'], c['a'][1] + math.log2(1 + s), P * (1 + s))


def draw_markers(d, f):
    fs = focus_screen(f)
    if fs is None: return
    x, y, st, lvl, scale = fs
    if not (TX0 + 6 < x < TX0 + P - 6): return
    if st[0] == 'meas':
        a = (1 - ease(ramp(lvl, 20.2, 22.5))) * (0.0 if f < LAND_F + 20 else ease(ramp(f, LAND_F + 20, LAND_F + 34)))
        a *= 1 - ease(ramp(lvl, 12.6, 13.4)) * (1 - ease(ramp(lvl, 15.6, 16.6)))
        if a > 0.02:
            al = int(255 * a)
            d.ellipse((x - 11, y - 11, x + 11, y + 11), outline=GOLD + (al,), width=3); d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=GOLD + (al,))
            left = x - 215 > TX0
            sx = -1 if left else 1
            d.line((x + sx * 9, y + 9, x + sx * 26, y + 30), fill=GOLD + (al,), width=2)
            d.text((x + sx * 30, y + 40), 'YOU ARE HERE', font=font(FD, 23), fill=GOLD + (al,), anchor='rm' if left else 'lm', stroke_width=3, stroke_fill=(4, 6, 14, al))
    elif st[0] == 'guth':
        r = 2.0 ** (lvl - NT)
        a = ease(ramp(r, 0.003, 0.006)) * (1 - ease(ramp(r, 0.12, 0.24)))
        if a > 0.02:
            al = int(255 * a); rr = max(20, 2.0 ** (st[1] - NT) * scale / 2 + 12)        # dot's radius on screen + a 12 px gap
            d.ellipse((x - rr, y - rr, x + rr, y + rr), outline=GOLD + (al,), width=3)
            tx = min(max(x, TX0 + 180), TX0 + P - 180)
            d.text((tx, y - rr - 24), 'EVERYTHING WE CAN SEE', font=font(FD, 25), fill=GOLD + (al,), anchor='mm', stroke_width=3, stroke_fill=(4, 6, 14, al))


# ================================================================== one frame
def frame(f):
    f = min(max(f, 0), NF - 1)
    fr = BG.copy()
    info = draw_tile(fr, f)
    name, sa = sword_at(f)
    cut_fx = None
    if info is not None:
        cut, t, phase = info[0], info[1], info[2]; hero = cut['kind'] in ('slow', 'slow2', 'hook')
        seed = cut['F'] * 31 + f
        if phase == 'freeze':
            yc = TY0 + P * 0.47; pulse = 0.85 + 0.15 * math.sin(f * 0.9)
            add_vline(fr, CX, TY0 - 6, yc, (120, 220, 255), 0.95 * pulse); glow_dot(fr, CX, yc, 16, (160, 230, 255), 0.9 * pulse); sparks(fr, CX, yc, 9, seed)
        elif phase == 'slice':
            frac = (t + 1) / cut['sl']; yc = TY0 + P * frac
            add_vline(fr, CX, TY0 - 6, yc + 6, (120, 220, 255), 1.0)
            if frac < 1: glow_dot(fr, CX, yc, 15, (160, 230, 255), 0.9)
            sparks(fr, CX, min(yc, TY0 + P), 12 if hero else 5, seed, 1.0 if hero else 0.7)
        else:
            s = (t + 1) / cut['tl']; x0, wk = info[3], info[4]; inten = (1 - s) ** 2
            xe = x0 + wk if cut['keep'] == 0 else x0                # the freshly cut edge of the kept half glows, then cools
            add_vline(fr, xe, TY0, TY0 + P, (120, 220, 255), 0.9 * inten, sigma=5.0)
            if t < 2 and hero: sparks(fr, CX, TY0 + P, 8, seed)
        cut_fx = (cut, t, phase, hero)
    if name is not None and sa > 0:
        img, sx, sy = sword(name)
        bob = int(round(4 * math.sin(f * 2 * math.pi / 96))) if name == 'rest' else 0
        blend_rgba(fr, img, sx, sy + bob, sa)
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    draw_markers(d, f); draw_hud(d, f); draw_extras(d, f); draw_caption(d, f)
    bb = ov.getbbox()
    if bb: blend_rgba(fr, np.asarray(ov.crop(bb)), bb[0], bb[1])
    if cut_fx is not None:
        cut, t, phase, hero = cut_fx
        if phase == 'slice' and hero:                              # impact: a burst of light around the piece and a 3-frame camera kick
            fl = (0.20, 0.10, 0.04)[min(t, 2)]; fr = np.clip(fr.astype(np.float32) + FLASH * (255.0 * fl), 0, 255).astype(np.uint8)
        if hero:
            tau = f - cut['F']; kick = {0: (6, -4), 1: (-5, 3), 2: (3, -2), 3: (-1, 1)}.get(tau)
            if kick: fr = np.roll(fr, kick, axis=(1, 0))
    if f < 3 * 0: pass
    return fr


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'info':
        print('frames', NF, 'seconds', NF / FPS, 'cuts', len(CUTS))
    elif cmd == 'still':
        for a_, out in zip(sys.argv[2::2], sys.argv[3::2]):
            Image.fromarray(frame(int(a_))).save(out); print('ok', a_, out)
    elif cmd == 'seg':
        a_, b_, out = int(sys.argv[2]), min(int(sys.argv[3]), NF), sys.argv[4]; tmp = out.replace('.mp4', '.part.mp4')
        ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                               '-vf', 'scale=in_range=full:out_range=tv:out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int',      # HD colours: BT.709, tagged
                               '-c:v', 'libx264', '-preset', 'medium', '-crf', '24', '-pix_fmt', 'yuv420p', '-g', '300', '-bf', '2',
                               '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', tmp], stdin=subprocess.PIPE)
        for k in range(a_, b_):
            ff.stdin.write(frame(k).tobytes())
            if (k - a_) % 300 == 0: print('frame', k, flush=True)
        ff.stdin.close(); rc = ff.wait()
        if rc == 0: os.replace(tmp, out); print('DONE', a_, b_, out, flush=True)
        else: print('FFMPEG FAILED', rc, flush=True); sys.exit(1)
