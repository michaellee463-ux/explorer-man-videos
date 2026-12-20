"""Explorer Man Short: How long would it take to walk around every world... and the Sun?
python3 render.py frame T out.jpg | python3 render.py video A B out.mp4"""
import json, math, sys, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
START, END = 0.05, 0.45
BLACK = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
POP_B = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
_fc = {}
def F(p, s):
    if (p, s) not in _fc: _fc[(p, s)] = ImageFont.truetype(p, s)
    return _fc[(p, s)]
WHITE = (255, 255, 255); GOLD = (255, 205, 90); CYAN = (90, 215, 255); GREY = (185, 195, 215); ORANGE = (255, 150, 60)

def ease(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)
def ramp(t, a, b): return min(max((t - a) / (b - a), 0), 1)
def xf(t, a, b, fi=0.15, fo=0.15):
    if t < a or t > b: return 0.0
    return min(ramp(t, a, a + fi) if fi else 1, 1 - ramp(t, b - fo, b) if fo else 1)

AUD = json.load(open('aud.json')); LINES = json.load(open('lines.json'))
T0 = []; _t = START
for a in AUD: T0.append(_t); _t += a['dur'] + a['pause']
TOTAL = _t + END
KEYS = [l['key'] for l in LINES]
def st(k): return T0[KEYS.index(k)]
def en(k): i = KEYS.index(k); return T0[i] + AUD[i]['dur']
def nx(k):
    i = KEYS.index(k); return T0[i + 1] if i + 1 < len(T0) else TOTAL

# ---------------------------------------------------------------- background
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
rng = np.random.default_rng(7); k = (yy / H)[..., None]
sky = np.array([0.01, 0.015, 0.05]) * (1 - k) + np.array([0.03, 0.03, 0.09]) * k
neb = np.exp(-(((xx - 300) / 500) ** 2 + ((yy - 700) / 380) ** 2))[..., None] * np.array([0.10, 0.04, 0.14])
neb += np.exp(-(((xx - 850) / 420) ** 2 + ((yy - 1300) / 300) ** 2))[..., None] * np.array([0.02, 0.07, 0.12])
BGA = np.clip(sky + neb, 0, 1)
for _ in range(1100):
    x, y = rng.integers(0, W), rng.integers(0, H); BGA[y, x] += rng.uniform(0.15, 0.8)
BG = Image.fromarray((np.clip(BGA, 0, 1) * 255).astype(np.uint8)).convert('RGBA')
SUNLIMB = Image.open('assets/sun_limb.png').convert('RGBA')   # limb top at y=1280, centre (540, 2880), r=1600
SUN_C, SUN_R = (540, 2880), 1600

# ---------------------------------------------------------------- data (facts.md / compute_output.txt)
WORLDS = {  # name: (diameter km, label, lap text, sub)
    'pluto': (2376, 'PLUTO', '62 DAYS', '7,466 km around · dwarf planet'),
    'moon': (3475, 'THE MOON', '91 DAYS', '10,921 km around · ~3 months'),
    'mercury': (4879, 'MERCURY', '128 DAYS', '15,334 km around · ~4 months'),
    'mars': (6792, 'MARS', '178 DAYS', '21,339 km around · almost 6 months'),
    'venus': (12104, 'VENUS', '317 DAYS', '38,025 km around'),
    'earth': (12756, 'EARTH', '334 DAYS', '40,075 km (24,900 mi) · if a road went around'),
    'neptune': (49528, 'NEPTUNE', '3.6 YEARS', '155,597 km · distance only'),
    'uranus': (51118, 'URANUS', '3.7 YEARS', '160,592 km · distance only'),
    'saturn': (120536, 'SATURN', '8.6 YEARS', '378,675 km · distance only'),
    'jupiter': (142984, 'JUPITER', '10.2 YEARS', '449,197 km · 11 laps of Earth'),
}
DAYS = {'pluto': 62.2, 'moon': 91.0, 'mercury': 127.7, 'mars': 177.8, 'venus': 316.9, 'earth': 334.0,
        'neptune': 1296.6, 'uranus': 1338.3, 'saturn': 3155.6, 'jupiter': 3743.3}
SUN_DAYS = 36442.5

# ---------------------------------------------------------------- assets
_ac = {}
RAD = {'saturn': 192.12, 'earth': 307.84, 'mars': 310.89, 'sun': 256.0}
def planet(name, frame, diam):
    """RGBA image where the body's diameter = diam px (Saturn: globe diameter)."""
    diam = max(2, int(round(diam)))
    key = (name, frame % 48, diam)
    if key in _ac: return _ac[key]
    im = Image.open(f'assets/{name}/{frame % 48:04d}.png').convert('RGBA')
    r = RAD.get(name, 314.0); sc = diam / (2 * r)
    im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.LANCZOS)
    if len(_ac) > 600: _ac.clear()
    _ac[key] = im; return im
def paste_c(base, im, cx, cy, alpha=1.0):
    if alpha <= 0.004: return
    if alpha < 0.999:
        im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * alpha)))
    base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2))) if (0 <= int(cx - im.width / 2) and 0 <= int(cy - im.height / 2) and int(cx + im.width / 2) <= W and int(cy + im.height / 2) <= H) else base.paste(im, (int(cx - im.width / 2), int(cy - im.height / 2)), im)

# ---------------------------------------------------------------- drawing helpers
def text(d, xy, s, size, col=WHITE, font=BLACK, anchor='mm', stroke=None, alpha=1.0):
    if alpha <= 0.004: return
    if stroke is None: stroke = max(4, size // 11)
    f = F(font, size)
    x0, y0, x1, y1 = d.textbbox(xy, s, font=f, anchor=anchor, stroke_width=stroke)
    x0, y0 = int(x0) - 2, int(y0) - 2
    lay = Image.new('RGBA', (int(x1) - x0 + 4, int(y1) - y0 + 4), (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((xy[0] - x0, xy[1] - y0), s, font=f, fill=tuple(col) + (255,), anchor=anchor, stroke_width=stroke, stroke_fill=(4, 6, 16, 255))
    if alpha < 0.999: lay.putalpha(lay.getchannel('A').point(lambda v: int(v * alpha)))
    d._image.paste(lay, (x0, y0), lay) if True else None
def ptext(d, xy, s, size, col, t, a, b, font=BLACK, stroke=None, fi=0.15, fo=0.15):
    al = xf(t, a, b, fi, fo)
    if al <= 0: return
    sc = 0.75 + 0.25 * ease(ramp(t, a, a + 0.2))
    text(d, xy, s, max(8, int(size * sc)), col, font, stroke=stroke, alpha=al)
def pill(d, cx, cy, s, size, bg, fg=WHITE, alpha=1.0):
    if alpha <= 0.004: return
    f = F(BLACK, size); w = f.getlength(s) + size * 1.4; h = size * 1.7
    lay = Image.new('RGBA', (int(w) + 4, int(h) + 4), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.rounded_rectangle((2, 2, w + 2, h + 2), h / 2, fill=tuple(bg) + (230,))
    dl.text((w / 2 + 2, h / 2 + 2), s, font=f, fill=tuple(fg) + (255,), anchor='mm')
    if alpha < 0.999: lay.putalpha(lay.getchannel('A').point(lambda v: int(v * alpha)))
    d._image.paste(lay, (int(cx - w / 2), int(cy - h / 2)), lay)

def walker(d, x, y, h, t, col=(255, 255, 255), angle=0.0):
    """tiny walking figure standing at (x,y) (feet), height h, leaning by angle (rad, tangent)."""
    ph = math.sin(t * 2 * math.pi * 1.8)
    ca, sa = math.cos(angle), math.sin(angle)
    def P(px, py): return (x + px * ca - py * sa, y + px * sa + py * ca)
    lw = max(2, int(h / 9))
    hip = (0, -h * 0.48); neck = (0, -h * 0.80)
    for s in (1, -1):
        d.line([P(*hip), P(s * ph * h * 0.16, -h * 0.24), P(s * ph * h * 0.22, 0)], fill=col, width=lw, joint='curve')
        d.line([P(0, -h * 0.74), P(-s * ph * h * 0.18, -h * 0.52)], fill=col, width=lw)
    d.line([P(*hip), P(*neck)], fill=col, width=lw + 1)
    hx, hy = P(0, -h * 0.90); r = h * 0.10
    d.ellipse((hx - r, hy - r, hx + r, hy + r), fill=col)

def ring(d, cx, cy, r, frac, col=GOLD, w=8):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(255, 255, 255, 50), width=3)
    if frac > 0.002:
        d.arc((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * frac, fill=col, width=w)
        a = math.radians(-90 + 360 * frac); px, py = cx + r * math.cos(a), cy + r * math.sin(a)
        d.ellipse((px - 11, py - 11, px + 11, py + 11), fill=WHITE)

def hud(d, t, label, value, bar, show_bar=True, alpha=1.0):
    """top HUD: lap-time counter + 'SUN LAP' progress bar (fraction of the Sun's lap)."""
    if alpha <= 0.01: return
    d.rounded_rectangle((60, 150, 820, 330), 26, fill=(8, 12, 30, int(190 * alpha)))
    text(d, (100, 196), label, 34, GREY, POP_B, anchor='lm', stroke=0, alpha=alpha)
    text(d, (100, 250), value, 54 if len(value) > 9 else 62, GOLD, BLACK, anchor='lm', stroke=0, alpha=alpha)
    if show_bar:
        text(d, (520, 196), 'SUN LAP', 30, ORANGE, POP_B, anchor='lm', stroke=0, alpha=alpha)
        x0, x1, y0 = 520, 790, 236
        d.rounded_rectangle((x0, y0, x1, y0 + 28), 14, fill=(60, 70, 100, 255))
        bw = max(0.0, min(1.0, bar)) * (x1 - x0)
        if bw > 1: d.rounded_rectangle((x0, y0, x0 + max(bw, 6), y0 + 28), 14, fill=ORANGE + (int(255 * alpha),))
        pct = bar * 100
        s = f'{pct:.1f}%' if pct < 10 else f'{pct:.0f}%'
        text(d, (x1, 296), s, 30, WHITE, POP_B, anchor='rm', stroke=0, alpha=alpha)

def p_t(t): return ease(ramp(t, st('tease'), st('tease') + 0.8))
def fmt_days(dd):
    return f'{dd:,.0f} DAYS' if dd < 365.25 else f'{dd / 365.25:.1f} YEARS'

# ---------------------------------------------------------------- timeline of worlds (when each lap is being walked)
def world_windows():
    w = [('pluto', st('pluto'), st('moon')), ('moon', st('moon'), st('mercmars')),
         ('mercury', st('mercmars'), st('mercmars') + 1.25), ('mars', st('mercmars') + 1.25, st('venus')),
         ('venus', st('venus'), st('earth')), ('earth', st('earth'), st('tease')),
         ('neptune', st('ice'), st('ice') + 1.15), ('uranus', st('ice') + 1.15, st('saturn')),
         ('saturn', st('saturn'), st('jupiter')), ('jupiter', st('jupiter'), st('sun'))]
    return w
WIN = world_windows()
def current(t):
    for n, a, b in WIN:
        if a <= t < b: return n, a, b
    return None
# the moment each lap "closes": when the number is spoken, approximately
CLOSE = {'pluto': st('pluto') + 1.9, 'moon': st('moon') + 2.0, 'mercury': st('mercmars') + 1.0, 'mars': en('mercmars') - 0.1,
         'venus': en('venus') - 0.2, 'earth': en('earth') - 0.2, 'neptune': st('ice') + 0.9, 'uranus': st('ice') + 2.2,
         'saturn': en('saturn') - 0.3, 'jupiter': en('jupiter') - 0.3}

SMALL = ['pluto', 'moon', 'mercury', 'mars', 'venus', 'earth']
GIANT = ['earth', 'neptune', 'uranus', 'saturn', 'jupiter']
def strip_layout(names, total_w, gap):
    ds = [WORLDS[n][0] for n in names]; sp = [dk * (2.35 if n == 'saturn' else 1) for n, dk in zip(names, ds)]
    s = (total_w - gap * (len(names) - 1)) / sum(sp)
    x = (W - total_w) / 2; out = []
    for n, dkm, w_ in zip(names, ds, sp):
        out.append((n, x + w_ * s / 2, dkm * s)); x += w_ * s + gap
    return out
SMALL_L = strip_layout(SMALL, 980, 26)
GIANT_L = strip_layout(GIANT, 900, 30)

# ---------------------------------------------------------------- scenes
def hook_frame(t, base_alpha=1.0, tt=0.0):
    im = BG.copy()
    z = 1.0 + 0.04 * ease(ramp(tt, 0, 3.5))
    sl = SUNLIMB if z == 1.0 else SUNLIMB.resize((int(W * z), int(H * z)), Image.BILINEAR).crop((int(W * (z - 1) / 2), int(H * (z - 1)), int(W * (z - 1) / 2) + W, int(H * (z - 1)) + H))
    im.alpha_composite(sl)
    d = ImageDraw.Draw(im, 'RGBA')
    # dotted path along limb
    ang0 = math.radians(-90)
    for i in range(1, 16):
        a = ang0 + i * 0.022
        px, py = SUN_C[0] + SUN_R * z * math.cos(a), SUN_C[1] - (SUN_C[1] - 1280) * 0 + SUN_R * z * math.sin(a) + (H * (1 - z))
        d.ellipse((px - 5, py - 14, px + 5, py - 4), fill=(255, 255, 255, 170))
    walker(d, 540, 1280 - (z - 1) * 1000 * 0 - 2, 74, tt, (20, 10, 5))
    text(d, (540, 600), 'HOW LONG TO', 104, WHITE)
    text(d, (540, 730), 'WALK AROUND', 118, WHITE)
    text(d, (540, 870), 'THE SUN?', 150, GOLD)
    text(d, (540, 990), 'nonstop · if you could stand on it', 40, GREY, POP_B, stroke=4)
    hud(d, tt, 'LAP TIME', '? ? ?', 0.0, show_bar=False)
    text(d, (880, 1210), 'walker not to scale', 26, GREY, POP_B, stroke=3)
    return im

def ladder_frame(t, names, layout, lbl_scale):
    im = BG.copy(); d = ImageDraw.Draw(im, 'RGBA')
    cur = current(t)
    fr = int(t * 30 / 2.5)  # slow spin: 48 frames per 4 s
    # strip (to scale)
    sy = 1370 if names[0] == 'pluto' else 1440
    for n, cx, dm in layout:
        done = n in CLOSE and t >= CLOSE[n]
        is_cur = cur and cur[0] == n
        if dm >= 3:
            p = planet(n, fr, dm); paste_c(im, p, cx, sy, 1.0 if (done or is_cur or n == 'earth') else 0.55)
        else:
            d.ellipse((cx - 2, sy - 2, cx + 2, sy + 2), fill=(120, 170, 255))
        if is_cur: d.ellipse((cx - dm / 2 - 10, sy - dm / 2 - 10, cx + dm / 2 + 10, sy + dm / 2 + 10), outline=GOLD + (255,), width=4)
        if done:
            yy_ = sy + max(dm, 20) / 2 + 26
            d.line([(cx - 12, yy_), (cx - 3, yy_ + 10), (cx + 14, yy_ - 10)], fill=(120, 255, 150), width=6, joint='curve')
    text(d, (540, sy - (max(x[2] for x in layout) / 2) - 40), 'SIZES TO SCALE', 30, GREY, POP_B, stroke=3)
    return im, d, cur, fr

def hero(im, d, n, a, b, t, fr, cy=700, diam=500):
    al = xf(t, a, b + 0.12, 0.18, 0.12)
    sc = 0.85 + 0.15 * ease(ramp(t, a, a + 0.3))
    dm = diam * sc
    if n == 'saturn': dm *= 0.62
    paste_c(im, planet(n, fr, dm), 540, cy, al)
    R = diam / 2 + 34
    frac = ease(ramp(t, a + 0.1, CLOSE[n]))
    if al > 0.5:
        ring(d, 540, cy, R, frac)
        aa = math.radians(-90 + 360 * frac)
        wx, wy = 540 + (R + 6) * math.cos(aa), cy + (R + 6) * math.sin(aa)
        walker(d, wx, wy, 46, t, WHITE, aa + math.pi / 2)
    return frac

def card(d, n, t, a, b, y=1060):
    nm, lap, sub = WORLDS[n][1], WORLDS[n][2], WORLDS[n][3]
    ptext(d, (540, y), f'{nm}: {lap}', 92, GOLD, t, a + 0.05, b, fo=0.1)
    ptext(d, (540, y + 72), sub, 36, WHITE, t, a + 0.15, b, font=POP_B, stroke=4, fo=0.1)

def frame(t):
    # ---- hook (+ final loop back)
    if t < st('pluto'):
        return hook_frame(t, tt=t)
    tl = TOTAL - 0.55
    if t >= tl:
        im = hook_frame(t, tt=0.0)
        return im
    # ---- small worlds
    if t < st('giants'):
        im, d, cur, fr = ladder_frame(t, SMALL, SMALL_L, 1)
        days, bar = 0.0, 0.0; hud_snap = [None]
        if cur:
            n, a, b = cur
            if t < st('tease'):
                frac = hero(im, d, n, a, b, t, fr)
                days = DAYS[n] * frac; bar = days / SUN_DAYS
                card(d, n, t, CLOSE[n] - 0.35, b)
                if frac >= 0.999: hud_snap[0] = WORLDS[n][2]
        if (t >= st('tease') and p_t(t) < 0.999) or not cur:
            n = 'earth'; days, bar = DAYS['earth'], DAYS['earth'] / SUN_DAYS
            hero(im, d, 'earth', st('earth'), nx('tease'), t, fr)
        # rules chips
        a = st('pluto') + 2.2
        pill(d, 540, 1600, '5 KM/H  ≈ 3 MPH', 46, (30, 110, 220), alpha=xf(t, a, st('moon') + 0.5, 0.15, 0.2))
        pill(d, 540, 1600, 'NO SLEEP · NO BREAKS', 46, (200, 50, 70), alpha=xf(t, st('nosleep'), st('moon') + 0.3, 0.1, 0.2) * 0 + (xf(t, st('nosleep'), nx('nosleep') + 0.3, 0.1, 0.2)))
        # 'just under a year' stamp
        if st('year') <= t < st('tease'):
            s = 1.25 - 0.25 * ease(ramp(t, st('year'), st('year') + 0.18))
            text(d, (540, 560), 'ABOUT', int(70 * s), WHITE, alpha=xf(t, st('year'), st('tease'), 0.05, 0.1))
            text(d, (540, 650), '11 MONTHS', int(110 * s), GOLD, alpha=xf(t, st('year'), st('tease'), 0.05, 0.1))
        # tease: Sun limb rising behind
        if t >= st('tease'):
            p = ease(ramp(t, st('tease'), st('tease') + 0.8))
            off = int((1 - p) * 700)
            lay = SUNLIMB.crop((0, 0, W, H)); im2 = BG.copy(); im2.alpha_composite(lay, (0, 0)) if off == 0 else im2.paste(lay, (0, off), lay)
            im2.putalpha(int(255 * p)); im.alpha_composite(im2)
            d = ImageDraw.Draw(im, 'RGBA')
            ptext(d, (540, 520), "EARTH'S WALK", 80, WHITE, t, st('tease') + 0.2, nx('tease'))
            ptext(d, (540, 630), '< 1% OF THE', 96, GOLD, t, st('tease') + 0.5, nx('tease'))
            ptext(d, (540, 740), 'SUN LAP', 110, ORANGE, t, st('tease') + 0.5, nx('tease'))
            ea = xf(t, st('tease') + 0.6, nx('tease'), 0.2, 0.1)
            paste_c(im, planet('earth', fr, 2 * SUN_R * 12756 / 1392000), 540, 1180, ea)
            text(d, (540, 1135), 'EARTH', 34, WHITE, POP_B, stroke=4, alpha=ea)
            text(d, (540, 1560), 'EARTH & SUN TO SCALE', 30, (40, 15, 0), POP_B, stroke=0, alpha=ea)
        hud(d, t, 'LAP TIME (NONSTOP)', hud_snap[0] or fmt_days(days), bar)
        return im
    # ---- giants
    if t < st('sun'):
        im, d, cur, fr = ladder_frame(t, GIANT, GIANT_L, 1)
        if t < st('ice'):
            ptext(d, (540, 600), 'NO SOLID', 120, WHITE, t, st('giants') + 1.0, st('ice'))
            ptext(d, (540, 730), 'GROUND', 120, WHITE, t, st('giants') + 1.2, st('ice'))
            ptext(d, (540, 850), 'distance only', 52, CYAN, t, st('giants') + 1.9, st('ice'), font=POP_B, stroke=5)
            ptext(d, (540, 500), 'THE GIANTS', 70, GOLD, t, st('giants'), st('ice'))
            hud(d, t, 'LAP TIME (NONSTOP)', '334 DAYS', DAYS['earth'] / SUN_DAYS)
            return im
        days, bar = 0, 0; snap = None
        if cur:
            n, a, b = cur
            frac = hero(im, d, n, a, b, t, fr)
            days = DAYS[n] * frac; bar = days / SUN_DAYS
            if frac >= 0.999: snap = WORLDS[n][2]
            card(d, n, t, CLOSE[n] - 0.35, b)
            if n == 'jupiter':
                # 11 Earth laps: a row of 11 small Earth-lap rings under the card (illustrative tally)
                k_ = int(11 * ease(ramp(t, a + 0.2, CLOSE[n])))
                for i in range(11):
                    x = 540 + (i - 5) * 62
                    col = (90, 160, 255) if i < k_ else (90, 100, 130)
                    d.ellipse((x - 18, 1200 - 18, x + 18, 1200 + 18), outline=col, width=5)
        hud(d, t, 'LAP TIME (NONSTOP)', snap or fmt_days(days), bar)
        return im
    # ---- the Sun
    im = BG.copy(); im.alpha_composite(SUNLIMB); d = ImageDraw.Draw(im, 'RGBA')
    fr = int(t * 30 / 2.5)
    jd = 2 * SUN_R * 142984 / 1392000; ed = 2 * SUN_R * 12756 / 1392000
    if t < st('ask'):
        al = 1 - ramp(t, st('ask') - 0.3, st('ask'))
        paste_c(im, planet('jupiter', fr, jd), 400, 1095, al)
        paste_c(im, planet('earth', fr, ed), 720, 1180, al)
        la = al * (1 - ramp(t, st('laps') - 0.2, st('laps')))
        text(d, (400, 1095 - jd / 2 - 30), 'JUPITER', 36, WHITE, POP_B, stroke=4, alpha=la)
        text(d, (720, 1180 - ed / 2 - 30), 'EARTH', 30, WHITE, POP_B, stroke=4, alpha=la)
        text(d, (540, 1520), 'SUN, JUPITER & EARTH TO SCALE', 30, (40, 15, 0), POP_B, stroke=0, alpha=al)
    ptext(d, (540, 560), 'NOW…', 90, WHITE, t, st('sun'), st('lap') + 0.3)
    ptext(d, (540, 680), 'THE SUN', 150, GOLD, t, st('sun') + 0.1, st('lap') + 0.3)
    if st('lap') <= t < st('ask'):
        p = ease(ramp(t, st('lap') + 0.4, en('lap') - 0.2))
        km = int(round(4370000 * p, -3))
        text(d, (540, 520), f'{km:,} KM', 108, GOLD, alpha=xf(t, st('lap') + 0.3, st('ask'), 0.1, 0.15))
        text(d, (540, 612), 'ONE LAP · 2.7 MILLION MILES', 42, WHITE, POP_B, stroke=5, alpha=xf(t, st('lap') + 0.3, st('ask'), 0.1, 0.15))
        text(d, (540, 664), 'if you could stand on it', 36, GREY, POP_B, stroke=4, alpha=xf(t, st('lap') + 0.6, st('ask'), 0.1, 0.15))
        if t >= st('laps'):
            s = 1.2 - 0.2 * ease(ramp(t, st('laps'), st('laps') + 0.2))
            text(d, (540, 790), '= 109 LAPS', int(110 * s), WHITE, alpha=xf(t, st('laps'), st('ask'), 0.05, 0.15))
            text(d, (540, 880), 'OF EARTH', int(80 * s), CYAN, alpha=xf(t, st('laps'), st('ask'), 0.05, 0.15))
    # walker on the limb
    walker(d, 540, 1278, 56, t, (20, 10, 5))
    text(d, (880, 1262), 'walker not to scale', 26, GREY, POP_B, stroke=3)
    if st('ask') <= t < st('reveal'):
        text(d, (540, 700), 'HOW LONG?', 150, WHITE, alpha=xf(t, st('ask'), st('reveal'), 0.1, 0.05))
    days = 0.0
    if st('lap') <= t < st('reveal'):
        hud(d, t, 'LAP TIME (NONSTOP)', '? ? ?', DAYS['jupiter'] / SUN_DAYS)
    elif t < st('lap'):
        hud(d, t, 'LAP TIME (NONSTOP)', '10.2 YEARS', DAYS['jupiter'] / SUN_DAYS)
    if st('reveal') <= t < st('comment'):
        hud(d, t, 'LAP TIME (NONSTOP)', '≈ 100 YEARS', 1.0)
        s = 1.35 - 0.35 * ease(ramp(t, st('reveal'), st('reveal') + 0.18))
        if t < st('light'):
            text(d, (540, 600), 'ABOUT', int(80 * s), WHITE)
            text(d, (540, 760), '100 YEARS', int(170 * s), GOLD)
            if t >= st('life'):
                ptext(d, (540, 920), 'LONGER THAN', 80, WHITE, t, st('life') + 0.1, st('light'))
                ptext(d, (540, 1010), 'MOST LIFETIMES', 80, ORANGE, t, st('life') + 0.2, st('light'))
                ptext(d, (540, 1100), 'start at birth · most would never finish', 36, WHITE, t, st('life') + 1.0, st('light'), font=POP_B, stroke=4)
        else:
            a = st('light')
            p = ramp(t, a + 0.3, a + 2.6)
            ang = math.radians(-112 + 44 * ((p * 3) % 1))
            for j in range(10):
                aj = ang - j * 0.012
                px, py = SUN_C[0] + (SUN_R + 40) * math.cos(aj), SUN_C[1] + (SUN_R + 40) * math.sin(aj)
                r = 16 - j * 1.3
                d.ellipse((px - r, py - r, px + r, py + r), fill=(255, 255, 230, int(255 * (1 - j / 10))))
            ptext(d, (540, 560), 'LIGHT', 120, (255, 255, 220), t, a, st('comment'))
            text(d, (540, 700), f'{14.6 * ease(ramp(t, a + 0.3, a + 2.4)):.1f} SECONDS', 110, CYAN, alpha=xf(t, a + 0.2, st('comment'), 0.15, 0.1))
            ptext(d, (540, 810), 'same 4.37 million km · you: ~100 years', 36, WHITE, t, a + 0.6, st('comment'), font=POP_B, stroke=4)
        return im
    if t >= st('comment'):
        # recap / CTA
        im = BG.copy(); d = ImageDraw.Draw(im, 'RGBA')
        rows = [('PLUTO', '62 days'), ('MOON', '91 days'), ('MERCURY', '128 days'), ('MARS', '178 days'), ('VENUS', '317 days'),
                ('EARTH', '334 days'), ('NEPTUNE', '3.6 years'), ('URANUS', '3.7 years'), ('SATURN', '8.6 years'), ('JUPITER', '10.2 years'), ('SUN', '≈100 years')]
        names = ['pluto', 'moon', 'mercury', 'mars', 'venus', 'earth', 'neptune', 'uranus', 'saturn', 'jupiter', 'sun']
        for i, ((a_, b_), n) in enumerate(zip(rows, names)):
            y = 470 + i * 84; al = xf(t, st('comment') + i * 0.05, TOTAL, 0.12, 0.2)
            paste_c(im, planet(n, int(t * 12), 60 if n != 'saturn' else 60), 230, y, al)
            text(d, (300, y), a_, 46, WHITE if n != 'sun' else ORANGE, anchor='lm', stroke=4, alpha=al)
            text(d, (880, y), b_, 46, GOLD, anchor='rm', stroke=4, alpha=al)
        text(d, (540, 330), 'WHICH WORLD?', 100, WHITE, alpha=xf(t, st('comment'), TOTAL, 0.1, 0.2))
        text(d, (540, 1430), 'COMMENT ONE WORD 👇'.replace(' 👇', ''), 70, CYAN, alpha=xf(t, st('comment') + 0.4, TOTAL, 0.1, 0.2))
        if t >= st('loop'):
            pill(d, 540, 1560, 'SEND THIS TO A FRIEND WHO LOVES LONG WALKS', 34, (200, 60, 90), alpha=xf(t, st('loop'), TOTAL, 0.15, 0.1))
        text(d, (540, 1650), 'walk times: nonstop at 5 km/h around the equator', 30, GREY, POP_B, stroke=3, alpha=xf(t, st('comment'), TOTAL, 0.1, 0.2))
        return im
    return im

def render(a, b, out):
    n0, n1 = int(round(a * FPS)), int(round(b * FPS))
    tmp = out[:-4] + '.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for i in range(n0, n1):
        p.stdin.write(frame(i / FPS).convert('RGB').tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, out)

if __name__ == '__main__':
    if sys.argv[1] == 'frame': frame(float(sys.argv[2])).convert('RGB').save(sys.argv[3], quality=90)
    elif sys.argv[1] == 'video': render(float(sys.argv[2]), float(sys.argv[3]), sys.argv[4])
    elif sys.argv[1] == 'total': print(TOTAL, json.dumps({k: round(st(k), 2) for k in KEYS}))
