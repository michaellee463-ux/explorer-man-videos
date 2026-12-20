"""Explorer Man long-form: How Many Times Can You Cut the Universe in Half?
Frame renderer (PIL). A glowing slab = the piece. At each integer cut a blade slices it down the middle; the half that holds the
focus point stays and grows to fill the slab, the other half falls away. Objects are drawn centred on the focus point at their TRUE
size relative to the piece (piece width = U / 2^cut). Usage: python3 render.py frames START END  |  python3 render.py still T OUT"""
import json, math, sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(HERE, 'assets')
W, H, FPS = 1920, 1080, 30
LY = 9.4607304725808e15; AU = 1.495978707e11; U = 93e9 * LY; PL = 1.616255e-35
TOTAL_CUTS = math.log2(U / PL)  # 205.08
# ---------------------------------------------------------------- timeline
LINES = json.load(open(os.path.join(HERE, 'lines.json')))
AUD = json.load(open(os.path.join(HERE, 'aud.json'))) if os.path.exists(os.path.join(HERE, 'aud.json')) else [dict(dur=len(l['say'].split()) / 3.4, pause=l.get('pause', .35), file='') for l in LINES]
LEAD = 0.15
T0 = []; t = LEAD
for a in AUD: T0.append(t); t += a['dur'] + a['pause']
TOTAL = t + 1.2
T1 = [T0[i] + AUD[i]['dur'] for i in range(len(AUD))]
KEYS = [(0.0, 0.14)]  # frame 0: first blade already half-way through the universe
for i, l in enumerate(LINES):
    c = max(float(l['cut']), KEYS[-1][1])
    if l['cap'].startswith('Cut ') and c > KEYS[-1][1]:
        KEYS.append((T0[i] + 0.4 * AUD[i]['dur'], c)); KEYS.append((T1[i] + AUD[i]['pause'] * 0.5, c))
    else:
        KEYS.append((T1[i] + AUD[i]['pause'] * 0.5, c))
REVEAL_T = next((T0[i] for i, l in enumerate(LINES) if l.get('kind') == 'reveal' and float(l['cut']) >= 205), T0[-3])
def cut_at(t):
    if t <= KEYS[0][0]: return KEYS[0][1]
    for (ta, ca), (tb, cb) in zip(KEYS, KEYS[1:]):
        if t <= tb:
            if tb - ta < 1e-6 or ca == cb: return cb if t >= tb else ca
            x = (t - ta) / (tb - ta)
            # gentle ease at segment ends only when the segment is slow (few cuts)
            if cb - ca <= 3: x = x * x * (3 - 2 * x)
            return ca + (cb - ca) * x
    return KEYS[-1][1]
def line_at(t):
    for i in range(len(LINES)):
        if T0[i] - 0.05 <= t < T0[i] + AUD[i]['dur'] + AUD[i]['pause']: return i
    return None
# ---------------------------------------------------------------- style
BLACK = '/usr/share/fonts/opentype/inter/Inter-Black.otf'; BOLD = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
POP_B = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'; POP_M = '/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf'
_fc = {}
def F(p, s):
    k = (p, s)
    if k not in _fc: _fc[k] = ImageFont.truetype(p, s)
    return _fc[k]
WHITE = (255, 255, 255); GOLD = (255, 205, 90); CYAN = (90, 215, 255); RED = (255, 90, 80); GREY = (150, 160, 182); VIOLET = (190, 140, 255)
def ease(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)
def ramp(t, a, b): return min(max((t - a) / (b - a), 0), 1)
def text(d, xy, s, size, col=WHITE, font=BLACK, anchor='mm', alpha=1.0, stroke=None):
    if alpha <= 0.01: return
    if stroke is None: stroke = max(2, size // 14)
    d.text(xy, s, font=F(font, size), fill=tuple(col) + (int(255 * alpha),), anchor=anchor, stroke_width=stroke, stroke_fill=(4, 6, 14, int(255 * alpha)))
def pill(d, xy, s, size, bgc, fg=(10, 12, 22), alpha=1.0, anchor='m'):
    if alpha <= 0.01: return
    f = F(POP_B, size); w = f.getlength(s) + size * 1.1; h = size * 1.55; x, y = xy
    x0 = x - w / 2 if anchor == 'm' else x
    d.rounded_rectangle((x0, y - h / 2, x0 + w, y + h / 2), h / 2, fill=tuple(bgc) + (int(235 * alpha),))
    d.text((x0 + w / 2, y), s, font=f, fill=tuple(fg) + (int(255 * alpha),), anchor='mm')
# background: deep space with a soft vignette + stars (static)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); rng = np.random.default_rng(4)
bg = np.zeros((H, W, 3), np.float32); bg[:] = (0.016, 0.02, 0.045)
bg *= (1.35 - 1.1 * (((xx - W * 0.38) / W) ** 2 + ((yy - H * 0.5) / H) ** 2))[..., None]
for _ in range(1500):
    x, y = rng.integers(0, W), rng.integers(0, H); bg[y, x] += rng.uniform(0.05, 0.4)
BG = Image.fromarray((np.clip(bg, 0, 1) * 255).astype(np.uint8)).convert('RGBA')
# ---------------------------------------------------------------- the piece (slab)
P = 760; CX, CY = 690, 520; SX0, SY0 = CX - P // 2, CY - P // 2   # slab square on screen
DEP = (30, -22)   # 3D depth offset of the slab (top/right faces)
ASSET = {}
def asset(name):
    if name not in ASSET:
        p = os.path.join(A, name + '.png')
        ASSET[name] = Image.open(p).convert('RGBA') if os.path.exists(p) else None
    return ASSET[name]
FILL = 0.8  # assets: object diameter = 80% of the image width
def fmt_len(m):
    if m >= 0.02 * LY:
        ly = m / LY
        if ly >= 1e9: return f'{ly/1e9:.1f} billion light-years'.replace('.0 ', ' ')
        if ly >= 1e7: return f'{ly/1e6:,.0f} million light-years'
        if ly >= 1e6: return f'{ly/1e6:.1f} million light-years'
        if ly >= 100: return f'{ly:,.0f} light-years'
        return f'{ly:.2f} light-years'
    if m >= 1e12: return f'{m/1e12:.1f} billion km'
    if m >= 1e10: return f'{m/1e9:,.0f} million km'
    if m >= 1e9: return f'{m/1e9:.1f} million km'
    if m >= 1e4: return f'{m/1e3:,.0f} km'
    if m >= 1: return f'{m:.1f} m'
    if m >= 1e-3: return f'{m*1e3:.1f} mm'
    if m >= 1e-6: return f'{m*1e6:.1f} µm'
    if m >= 1e-9: return f'{m*1e9:.1f} nm'
    e = math.floor(math.log10(m)); mant = m / 10 ** e
    return f'{mant:.1f} × 10^{e} m'
SUP = str.maketrans('-0123456789', '⁻⁰¹²³⁴⁵⁶⁷⁸⁹')
def pretty(s):
    if '^' in s:
        a, b = s.split('^'); e, rest = b.split(' ', 1); return a + e.translate(SUP) + ' ' + rest
    return s
# milestones: (cut where piece width == size, size in m, asset, label, kind)
def cuts(size): return math.log2(U / size)
MS = [
 ('universe', U, 'universe', 'THE OBSERVABLE UNIVERSE', 'img'),
 ('laniakea', 500e6 * LY, 'laniakea', 'LANIAKEA SUPERCLUSTER', 'img'),
 ('milkyway', 100_000 * LY, 'milkyway', 'THE MILKY WAY', 'img'),
 ('proxima', 4.24 * LY, None, 'SUN TO NEAREST STAR', 'gap'),
 ('solar', 2 * 30.07 * AU, None, "THE PLANETS' ORBITS", 'orbits'),
 ('sun', 2 * 695_700e3, 'sun', 'THE SUN', 'img'),
 ('earth', 2 * 6_371e3, 'earth', 'EARTH (illustration)', 'img'),
 ('person', 1.7, None, 'YOU', 'person'),
 ('rbc', 7.8e-6, 'rbc', 'A RED BLOOD CELL', 'img'),
 ('virus', 100e-9, 'virus', 'A FLU VIRUS', 'img'),
 ('atom', 2 * 0.529177e-10, 'atom', 'A HYDROGEN ATOM', 'img'),
 ('proton', 2 * 0.8408e-15, 'proton', 'A PROTON (illustration)', 'img'),
 ('probe', 1e-20, None, 'DEEPEST WE HAVE LOOKED', 'probe'),
 ('planck', PL, 'foam', 'THE PLANCK LENGTH (illustration)', 'planck'),
]
for m in MS: m_c = cuts(m[1])
MS = [dict(key=k, size=s, asset=a, label=l, kind=kd, c=cuts(s)) for k, s, a, l, kd in MS]
def draw_object(layer, d, m, ppm, fx, fy, clip):
    """Draw milestone m at true scale (pixels per metre ppm) centred on the focus (fx, fy)."""
    px = m['size'] * ppm            # true on-screen width of the thing
    if m['kind'] == 'probe': return  # marker only (HUD)
    lo, hi = 0.12 * P, 2.4 * P
    if m['key'] == 'universe': lo = 0
    if m['key'] == 'planck': hi = 1e9
    a = ease(ramp(px, lo, lo * 2.2 if lo else 1)) * (1 - ease(ramp(px, hi * 0.6, hi)))
    if m['key'] == 'universe': a = 1 - ease(ramp(px, 1.25 * P, 2.0 * P))
    if a <= 0.01: return
    if m['kind'] == 'img':
        im = asset(m['asset'])
        if im is None: return
        size = px / FILL
        if size > 6 * P:  # crop the centre instead of resizing an enormous image
            frac = 6 * P / size; c0 = im.width * (1 - frac) / 2
            im = im.crop((c0, c0, im.width - c0, im.height - c0)); size = 6 * P
        sz = max(2, int(size))
        r = im.resize((sz, sz), Image.LANCZOS if sz < im.width else Image.BICUBIC)
        if a < 1: r.putalpha(r.getchannel('A').point(lambda v: int(v * a)))
        layer.alpha_composite(r, (int(fx - sz / 2), int(fy - sz / 2)))
    elif m['kind'] == 'gap':   # Sun (left) and Proxima Centauri (right), true separation
        gx = fx + (U / 2 ** 34) / 6 * ppm; x0, x1 = gx - px / 2, gx + px / 2; al = int(255 * a)   # centred in the cut-34 piece, so both stars are in frame
        for x in np.arange(x0, x1, 22): d.line((x, fy, min(x + 12, x1), fy), fill=(150, 180, 230, al), width=3)
        for (x, c, nm, anc, dx) in ((x0, (255, 220, 140), 'SUN', 'lm', -20), (x1, (255, 140, 110), 'PROXIMA CENTAURI', 'rm', 20)):
            for rr, aa in ((26, 40), (14, 90), (7, 255)): d.ellipse((x - rr, fy - rr, x + rr, fy + rr), fill=c + (int(aa * a),))
            text(d, (x + dx, fy - 46), nm, 22, c, BOLD, anchor=anc, alpha=a)
        text(d, (gx, fy + 40), '4.24 light-years', 26, CYAN, BOLD, alpha=a)
    elif m['kind'] == 'orbits':
        al = int(255 * a)
        for au, col in ((0.387, (200, 190, 180)), (0.723, (240, 200, 140)), (1.0, (110, 170, 255)), (1.524, (230, 120, 90)),
                        (5.203, (230, 190, 150)), (9.537, (235, 215, 160)), (19.19, (150, 220, 230)), (30.07, (110, 140, 255))):
            r = au * AU * ppm
            if r < 3: continue
            d.ellipse((fx - r, fy - r, fx + r, fy + r), outline=col + (int(al * 0.8),), width=2)
            d.ellipse((fx + r * 0.7 - 5, fy - r * 0.714 - 5, fx + r * 0.7 + 5, fy - r * 0.714 + 5), fill=col + (al,))
        d.ellipse((fx - 6, fy - 6, fx + 6, fy + 6), fill=(255, 220, 130, al))
        text(d, (fx, fy + 30 * AU * ppm + 26), 'Neptune', 20, (140, 160, 255), BOLD, alpha=a)
    elif m['kind'] == 'person':  # geometric person, true height = px
        h = px; al = int(255 * a); c = (255, 205, 90, al)
        hw = h * 0.13; top = fy - h / 2
        d.ellipse((fx - h * 0.065, top, fx + h * 0.065, top + h * 0.13), fill=c)                        # head
        d.rounded_rectangle((fx - hw, top + h * 0.15, fx + hw, top + h * 0.55), radius=max(1, h * 0.05), fill=c)   # torso
        d.rounded_rectangle((fx - hw - h * 0.07, top + h * 0.16, fx - hw - h * 0.01, top + h * 0.5), radius=max(1, h * 0.03), fill=c)  # arms
        d.rounded_rectangle((fx + hw + h * 0.01, top + h * 0.16, fx + hw + h * 0.07, top + h * 0.5), radius=max(1, h * 0.03), fill=c)
        d.rounded_rectangle((fx - hw * 0.95, top + h * 0.56, fx - h * 0.012, top + h), radius=max(1, h * 0.03), fill=c)  # legs
        d.rounded_rectangle((fx + h * 0.012, top + h * 0.56, fx + hw * 0.95, top + h), radius=max(1, h * 0.03), fill=c)
    elif m['kind'] == 'planck':
        im = asset('foam')
        if im is None: return
        sz = int(min(6 * P, max(4, px / FILL)))
        r = im.resize((sz, sz), Image.BICUBIC)
        if a < 1: r.putalpha(r.getchannel('A').point(lambda v: int(v * a)))
        layer.alpha_composite(r, (int(fx - sz / 2), int(fy - sz / 2)))
def _tile(seed, n_dots, rmax):
    r = np.random.default_rng(seed); T = Image.new('L', (512, 512), 0); dd = ImageDraw.Draw(T)
    for _ in range(n_dots):
        x, y = r.integers(0, 512, 2); rr = r.uniform(0.6, rmax); b = int(r.uniform(60, 255))
        for ox in (-512, 0, 512):
            for oy in (-512, 0, 512): dd.ellipse((x + ox - rr, y + oy - rr, x + ox + rr, y + oy + rr), fill=b)
    return T.filter(ImageFilter.GaussianBlur(0.7))
TILE = _tile(9, 700, 3.4)
REGIMES = [(0, (120, 160, 255)), (60, (120, 160, 255)), (64, (150, 200, 170)), (95, (220, 190, 140)), (100, (255, 110, 110)), (116, (255, 120, 140)),
           (120, (110, 220, 255)), (138, (255, 170, 110)), (146, (170, 120, 255)), (206, (170, 120, 255))]
def regime_col(c):
    for (a, ca), (b, cb) in zip(REGIMES, REGIMES[1:]):
        if c <= b:
            x = (c - a) / (b - a) if b > a else 0; return tuple(int(ca[i] + (cb[i] - ca[i]) * x) for i in range(3))
    return REGIMES[-1][1]
def zoom_texture(layer, cnow, rect, fx, fy, strength):
    x0, y0, x1, y1 = [int(v) for v in rect]; w, h = x1 - x0, y1 - y0
    if w < 4 or strength <= 0.01: return
    col = regime_col(cnow); fr = cnow - math.floor(cnow)
    acc = Image.new('L', (w, h), 0)
    for k, wgt in ((0, 1 - fr), (1, fr), (-1, 0.0)):
        z = 2 ** (fr + k) * 0.5            # scale of this octave
        sz = max(8, int(512 * z))
        t = TILE.resize((sz, sz), Image.BILINEAR)
        if wgt <= 0.01: continue
        t = t.point(lambda v, g=wgt: int(v * g))
        ox = int((fx - x0) % sz) - sz; oy = int((fy - y0) % sz) - sz
        for xx_ in range(ox, w, sz):
            for yy_ in range(oy, h, sz):
                acc.paste(Image.composite(t, acc.crop((xx_, yy_, xx_ + sz, yy_ + sz)), t), (xx_, yy_))
    rgba = Image.new('RGBA', (w, h), col + (0,)); rgba.putalpha(acc.point(lambda v: min(255, int(v * strength * 1.6))))
    layer.alpha_composite(rgba, (x0, y0))
def piece_content(c_int, s, keep_rect, focus_rel):
    """Return an RGBA image (W x H) with the grid + objects for piece state c_int expanding by s, clipped to keep_rect."""
    x0, y0, x1, y1 = keep_rect
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    Ln = U / 2 ** c_int; ppm = P / Ln * (1 + s)
    fx = x0 + focus_rel * (x1 - x0); fy = CY
    # scale grid that zooms with the cuts (spacing doubles with every cut)
    g = P / 8 * (1 + s)
    off = (fx - x0) % g
    for k in range(-1, int((x1 - x0) / g) + 2):
        x = x0 + off + k * g
        if x0 <= x <= x1: d.line((x, y0, x, y1), fill=(80, 120, 200, 26), width=1)
    gy = (fy - y0) % g
    for k in range(-1, int((y1 - y0) / g) + 2):
        y = y0 + gy + k * g
        if y0 <= y <= y1: d.line((x0, y, x1, y), fill=(80, 120, 200, 26), width=1)
    cnow = c_int + math.log2(1 + s)
    # decorative self-similar zoom texture (dims near each milestone so the to-scale object reads clearly)
    near = min(abs(m['c'] - cnow) for m in MS if m['kind'] != 'probe' and not (m['key'] == 'universe' and cnow > 0.6))
    zoom_texture(layer, cnow, (x0, y0, x1, y1), fx, fy, 0.55 * ease(ramp(near, 1.0, 3.0)) * (0 if cnow > 203.5 else 1))
    # unknown territory (below the proton): a purple haze and a big question mark, drawn BEHIND the objects
    if cnow > 140:
        a = ease(ramp(cnow, 140, 156))
        tint = Image.new('RGBA', (int(x1 - x0), int(y1 - y0)), (60, 20, 100, int(60 * a)))
        layer.alpha_composite(tint, (int(x0), int(y0)))
        if cnow < 203.5:
            qa = a * (1 - ease(ramp(cnow, 198, 203.5)))
            text(d, ((x0 + x1) / 2, (y0 + y1) / 2), '?', 300, (170, 120, 255), BLACK, alpha=0.35 * qa, stroke=0)
    for m in MS:
        if abs(m['c'] - cnow) < 9 or m['key'] == 'planck' and cnow > 150:
            ox = fx
            if m['key'] == 'universe': ox = (x0 + x1) / 2 if s == 0 else (x1 if focus_rel > 0.5 else x0)   # the cut-0 piece IS the observable universe
            draw_object(layer, d, m, ppm, ox, fy, keep_rect)
    mask = Image.new('L', (W, H), 0); ImageDraw.Draw(mask).rectangle((x0, y0, x1, y1), fill=255)
    out = Image.composite(layer, Image.new('RGBA', (W, H), (0, 0, 0, 0)), mask)
    return out
def slab(d, rect, alpha=1.0, glow=GOLD):
    x0, y0, x1, y1 = rect; dx, dy = DEP; a = int(255 * alpha)
    d.polygon([(x0, y0), (x1, y0), (x1 + dx, y0 + dy), (x0 + dx, y0 + dy)], fill=(34, 48, 92, int(a * 0.95)))       # top face
    d.polygon([(x1, y0), (x1 + dx, y0 + dy), (x1 + dx, y1 + dy), (x1, y1)], fill=(18, 26, 56, int(a * 0.95)))        # side face
    d.rectangle(rect, fill=(10, 15, 34, int(a * 0.93)))
def slab_edge(d, rect, alpha=1.0, col=GOLD):
    x0, y0, x1, y1 = rect; a = int(255 * alpha)
    d.rectangle(rect, outline=col + (int(a * 0.95),), width=3)
    d.line((x1, y0, x1 + DEP[0], y0 + DEP[1]), fill=col + (int(a * 0.6),), width=2); d.line((x0, y0, x0 + DEP[0], y0 + DEP[1]), fill=col + (int(a * 0.6),), width=2)
    d.line((x0 + DEP[0], y0 + DEP[1], x1 + DEP[0], y0 + DEP[1]), fill=col + (int(a * 0.6),), width=2)
    d.line((x1 + DEP[0], y0 + DEP[1], x1 + DEP[0], y1 + DEP[1]), fill=col + (int(a * 0.6),), width=2); d.line((x1, y1, x1 + DEP[0], y1 + DEP[1]), fill=col + (int(a * 0.6),), width=2)
_cache = {}
def frame(t):
    c = cut_at(t); n = int(math.floor(c + 1e-9)); f = c - n
    n_eff = min(n, 205)
    im = BG.copy(); d = ImageDraw.Draw(im)
    keep_left = (n % 2 == 0); focus_full = 1 / 3 if keep_left else 2 / 3
    blade = ease(ramp(f, 0.0, 0.28)); s = ease(ramp(f, 0.22, 1.0))
    if c >= TOTAL_CUTS - 0.08: blade = 0; s = 0  # the end: stop cutting at the Planck length
    full = (SX0, SY0, SX0 + P, SY0 + P); mid = SX0 + P / 2
    # discarded half (static content at s = 0), slides away and fades
    if s > 0:
        key = n
        if key not in _cache:
            _cache.clear(); _cache[key] = piece_content(n, 0.0, full, focus_full)
        full_img = _cache[key]
        dr = (mid, SY0, SX0 + P, SY0 + P) if keep_left else (SX0, SY0, mid, SY0 + P)
        crop = full_img.crop(tuple(int(v) for v in dr))
        dirx = 1 if keep_left else -1
        ox = dirx * 420 * s; oy = 160 * s * s; al = 1 - s
        tmp = Image.new('RGBA', (W, H)); td = ImageDraw.Draw(tmp)
        r = (dr[0] + ox, dr[1] + oy, dr[2] + ox, dr[3] + oy)
        slab(td, r, al); tmp.alpha_composite(crop, (int(r[0]), int(r[1])))
        slab_edge(td, r, al * 0.7, GREY)
        if al < 1: tmp.putalpha(tmp.getchannel('A').point(lambda v: int(v * al)))
        im.alpha_composite(tmp)
    # kept half grows from half-width to the full slab
    if keep_left: kr = (SX0, SY0, SX0 + P / 2 + P / 2 * s, SY0 + P)
    else: kr = (SX0 + P / 2 * (1 - s), SY0, SX0 + P, SY0 + P)
    if s == 0: kr = full
    # keep the kept half anchored to the slab: shift so it re-centres as it grows
    if s > 0:
        wnow = kr[2] - kr[0]
        cx_target = (SX0 + P / 4 if keep_left else SX0 + 3 * P / 4) * (1 - s) + CX * s
        kr = (cx_target - wnow / 2, SY0, cx_target + wnow / 2, SY0 + P)
    focus_in = (2 / 3 if keep_left else 1 / 3) if s > 0 else focus_full
    slab(d, tuple(int(v) for v in kr))
    im.alpha_composite(piece_content(n, s, tuple(int(v) for v in kr), focus_in))
    d = ImageDraw.Draw(im); slab_edge(d, tuple(int(v) for v in kr), 1.0, GOLD)
    # blade: a bright line drawn top to bottom through the middle, then gone
    if 0 < blade < 1 or (blade >= 1 and s < 0.25):
        yb = SY0 - 30 + (P + 60) * blade; ab = 1 - ease(ramp(s, 0.0, 0.25))
        for wdt, aa in ((14, 40), (6, 120), (2, 255)):
            d.line((mid, SY0 - 30, mid, yb), fill=(255, 255, 255, int(aa * ab)), width=wdt)
        d.ellipse((mid - 7, yb - 7, mid + 7, yb + 7), fill=(255, 250, 220, int(255 * ab)))
    hud(d, t, c)
    li = line_at(t)
    if li is not None: caption(d, LINES[li].get('cap', ''))
    return im.convert('RGB')
def hud(d, t, c):
    X = 1210; n = min(int(round(c)), 205)
    revealed = t >= REVEAL_T
    text(d, (X, 170), 'CUT', 44, GREY, BOLD, anchor='lm')
    text(d, (X, 300), f'{n}', 190, GOLD, BLACK, anchor='lm')
    fw = F(BLACK, 190).getlength(f'{n}')
    text(d, (X + fw + 24, 330), '/ 205' if revealed else '/ ?', 64, WHITE if revealed else GREY, BLACK, anchor='lm')
    text(d, (X, 440), 'WIDTH OF THE PIECE', 30, GREY, BOLD, anchor='lm')
    nn = int(math.floor(c + 1e-9)); ff = c - nn; ss = ease(ramp(ff, 0.22, 1.0))
    L = PL if c >= TOTAL_CUTS - 0.08 else U / 2 ** n
    text(d, (X, 500), pretty(fmt_len(L)), 52, WHITE, BLACK, anchor='lm')
    # nearest milestone label
    best = min(MS, key=lambda m: abs(m['c'] - c))
    dc = c - best['c']
    if -2.2 < dc < 1.3 or (best['key'] == 'planck' and c > 203):
        a = 1 - ease(ramp(abs(dc), 0.45 if dc > 0 else 1.4, 0.9 if dc > 0 else 2.2))
        col = VIOLET if best['key'] in ('probe', 'planck') else CYAN
        pill(d, (X, 590), ('≈ ' if best['key'] not in ('probe', 'planck') else '') + best['label'], 30, col, alpha=a, anchor='l')
    elif 157 < c < 203:
        pill(d, (X, 590), 'NOBODY HAS EVER LOOKED THIS SMALL', 26, VIOLET, alpha=1.0, anchor='l')
    # progress bar 0..205 with milestone ticks (scale hidden until reveal)
    bx0, bx1, by = X, 1850, 700
    d.rounded_rectangle((bx0, by - 7, bx1, by + 7), 7, fill=(40, 52, 86, 255))
    pos = bx0 + (bx1 - bx0) * min(c, TOTAL_CUTS) / TOTAL_CUTS
    d.rounded_rectangle((bx0, by - 7, max(bx0 + 14, pos), by + 7), 7, fill=GOLD + (255,))
    for m in MS:
        if m['key'] in ('universe',): continue
        x = bx0 + (bx1 - bx0) * m['c'] / TOTAL_CUTS; passed = c >= m['c'] - 0.05
        d.line((x, by - 16, x, by + 16), fill=(WHITE if passed else (90, 100, 130)) + (255,), width=2)
        if m['key'] == 'person' and passed: text(d, (x, by + 40), 'YOU', 24, GOLD, BLACK)
        if m['key'] == 'probe' and passed: text(d, (x, by + 40), '?', 24, VIOLET, BLACK)
    if c > 88: text(d, ((bx0 + bx1) / 2, by - 36), 'HALFWAY', 20, GREY, BOLD, alpha=ease(ramp(c, 88, 92)))
    if c > 88: d.line(((bx0 + bx1) / 2, by - 24, (bx0 + bx1) / 2, by - 10), fill=(200, 200, 220, int(255 * ease(ramp(c, 88, 92)))), width=2)
    text(d, (bx0, by + 40), '0', 22, GREY, BOLD)
    text(d, (bx1, by + 40), '205' if revealed else '?', 24, WHITE if revealed else GREY, BLACK)
    # hook overlay (first line): the question, big
    if t < T0[1] + 0.2 if len(T0) > 1 else 4:
        a = 1 - ease(ramp(t, (T0[1] if len(T0) > 1 else 4) - 0.3, (T0[1] if len(T0) > 1 else 4) + 0.2))
        text(d, (CX + 15, 82), 'HOW MANY CUTS TO REACH THE SMALLEST LENGTH?', 46, WHITE, BLACK, alpha=a, stroke=5)
    # chapter tag
    ci = None
    for i, l in enumerate(LINES):
        if 'chapter' in l and T0[i] <= t: ci = i
    if ci is not None and ci > 0:
        a = ease(ramp(t, T0[ci], T0[ci] + 0.4)) * (1 - ease(ramp(t, T0[ci] + 3.6, T0[ci] + 4.2)))
        pill(d, (60, 70), LINES[ci]['chapter'].upper(), 26, GOLD, alpha=a, anchor='l')
    text(d, (W - 40, 52), 'EXPLORER MAN', 24, (200, 210, 230), BOLD, anchor='rm', alpha=0.85)
def wrap(s, font, maxw):
    words = s.split(); out = []; cur = ''
    for w_ in words:
        tt = (cur + ' ' + w_).strip()
        if font.getlength(tt) > maxw and cur: out.append(cur); cur = w_
        else: cur = tt
    if cur: out.append(cur)
    return out
def caption(d, s):
    if not s: return
    f = F(POP_B, 50); lines = wrap(s, f, 1600); y0 = H - 66 - (len(lines) - 1) * 62
    for i, ln in enumerate(lines):
        bw = f.getlength(ln) + 44
        d.rounded_rectangle((W / 2 - bw / 2, y0 + i * 62 - 33, W / 2 + bw / 2, y0 + i * 62 + 33), 14, fill=(0, 0, 0, 170))
        d.text((W / 2, y0 + i * 62), ln, font=f, fill=(255, 255, 255, 255), anchor='mm', stroke_width=2, stroke_fill=(0, 0, 0, 255))
if __name__ == '__main__':
    if sys.argv[1] == 'still':
        frame(float(sys.argv[2])).save(sys.argv[3]); print('ok')
    elif sys.argv[1] == 'frames':
        a, b = int(sys.argv[2]), int(sys.argv[3]); os.makedirs(os.path.join(HERE, 'frames'), exist_ok=True)
        for k in range(a, min(b, int(TOTAL * FPS))):
            p = os.path.join(HERE, 'frames', f'{k:05d}.jpg')
            if not os.path.exists(p): frame(k / FPS).save(p, quality=90)
        print('done', a, b)
    elif sys.argv[1] == 'info':
        print('TOTAL', TOTAL, 'frames', int(TOTAL * FPS), 'reveal', REVEAL_T)
