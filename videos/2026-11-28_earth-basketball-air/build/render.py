# Explorer Man — "If Earth were a basketball, how thick would the air be?"
# Every height is drawn to scale from compute.py: 1 km on Earth = 0.01872 mm on a 23.85 cm ball.
import sys, os, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from base import *
import world as Wd

MMKM = 23.85 * 10 / 12742.0          # mm on the ball per km on Earth
EVEREST, TRENCH, OCEAN = 8.849 * MMKM, 10.935 * MMKM, 3.682 * MMKM
JET, HALF, NINETY, KARMAN, ISS = 10.668 * MMKM, 5.5 * MMKM, 16.0 * MMKM, 100 * MMKM, 400 * MMKM
PAPER, HAIR, NICKEL = 0.10, 0.07, 1.95
ORANGE = (255, 140, 40); SKYC = (120, 200, 255)

def lerp(a, b, p): return a + (b - a) * p
def grad(im, top=True, h=600, a=215):
    g = np.zeros((h, W, 4), np.uint8)
    g[..., 3] = (np.linspace(a, 0, h) if top else np.linspace(0, a, h))[:, None].astype(np.uint8)
    im.alpha_composite(Image.fromarray(g, 'RGBA'), (0, 0 if top else H - h))
def blend(im, fn):
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); fn(ImageDraw.Draw(ov)); im.alpha_composite(ov)
def pill2(im, cx, cy, s, size, bg, alpha=1.0):
    if alpha <= 0.004: return
    f = F(BLACK, size); w = f.getlength(s) + size * 1.4; h = size * 1.7
    blend(im, lambda o: o.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), h / 2, fill=tuple(bg) + (int(240 * alpha),)))
    text(ImageDraw.Draw(im, 'RGBA'), (cx, cy), s, size, WHITE, BLACK, stroke=0, alpha=alpha)

# ------------------------------------------------------------------ fast spheres (Earth / basketball)
TH, TW = Wd.TH, Wd.TW
def tex_ball():
    LAT, LON = Wd.LAT, Wd.LON
    X = np.cos(LAT) * np.cos(LON); Y = np.cos(LAT) * np.sin(LON); Z = np.sin(LAT) * np.ones_like(LON)
    n = Wd.fbm(TH, TW, 5, ((40, .5), (120, .3), (300, .2)))
    t = np.ones((TH, TW, 3), np.float32) * np.array([0.86, 0.40, 0.12]) * (0.82 + 0.3 * n)[..., None]
    w = 0.018
    seam = (np.abs(Z) < w) | (np.abs(Y) < w) | (np.abs(np.abs(X) - 0.72 - 0.25 * Y ** 2) < w * 1.2)
    seam = np.array(Image.fromarray((seam * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255
    return np.clip(t * (1 - 0.92 * seam[..., None]), 0, 1)
Wd.TEX['Ball'] = tex_ball
GEO = {}
def sphere_fast(name, px, lon0, atmo=None, seams=0.0):
    if px not in GEO:
        n = px + 4; y, x = np.mgrid[0:n, 0:n].astype(np.float32); c = n / 2; r = px / 2
        u = (x - c) / r; v = (y - c) / r; rr = u * u + v * v
        z = np.sqrt(np.clip(1 - rr, 0, 1)); tilt = 0.3
        yy_ = -v * math.cos(tilt) + z * math.sin(tilt); zz = z * math.cos(tilt) + v * math.sin(tilt)
        lat = np.arcsin(np.clip(yy_, -1, 1)); lon = np.arctan2(u, zz)
        L = np.array([-0.6, -0.45, 0.66]); L /= np.linalg.norm(L)
        lam = np.clip(u * L[0] + v * L[1] + z * L[2], 0, 1)
        shade = (0.06 + 0.94 * lam ** 0.9) * (0.75 + 0.25 * z)
        edge = np.clip((1 - np.sqrt(rr)) * r, 0, 1)
        yi = np.clip(((0.5 - lat / np.pi) * TH).astype(int), 0, TH - 1)
        GEO[px] = (yi, lon, shade, edge, rr, z, lam)
    yi, lon, shade, edge, rr, z, lam = GEO[px]
    xi = (((lon + lon0) / (2 * np.pi) + 0.5) % 1.0 * TW).astype(int) % TW
    col = Wd.texture(name)[yi, xi]
    if seams > 0:
        sb = Wd.texture('Ball')[yi, xi]; dark = (sb.sum(-1) < 0.5)[..., None]
        col = np.where(dark, col * (1 - 0.85 * seams), col)
    rgb = col * shade[..., None]
    a = edge
    if atmo is not None:
        R = np.sqrt(rr); at = np.array(atmo)
        rim = np.clip(1 - np.abs(R - 1) / 0.03, 0, 1)
        rgb = rgb + at * ((1 - z) ** 3 * 0.45 * (0.2 + lam))[..., None] * (rr <= 1)[..., None]
        a = np.maximum(a, rim * 0.55 * (R > 1))
        rgb = np.where((rr <= 1)[..., None], rgb, at)
    arr = np.concatenate([np.clip(rgb, 0, 1), a[..., None]], -1)
    return Image.fromarray((arr * 255).astype(np.uint8), 'RGBA')

def earth_ball(px, t, seams=0.0, atmo=True):
    return sphere_fast('Earth', px, -1.4 + t * 0.12, Wd.ATMO['Earth'] if atmo else None, seams)
def basketball(px, t): return sphere_fast('Ball', px, 0.6 + t * 0.12)

# ------------------------------------------------------------------ magnified edge profile (all in mm on the ball)
def terrain(x):
    """height in mm above sea level along the profile; land x<1.0, sea x>1.4"""
    x = np.asarray(x, np.float64)
    land = EVEREST * np.exp(-(x / 0.2) ** 2) + 0.004 * np.sin(x * 37) * np.exp(-(x / 0.6) ** 2)
    sea = -OCEAN - (TRENCH - OCEAN) * np.exp(-((x - 2.5) / 0.22) ** 2)
    k = np.clip((x - 0.9) / 0.5, 0, 1); k = k * k * (3 - 2 * k)
    return land * (1 - k) + sea * k

KF = {  # camera: (centre x mm, z mm at screen row 1000, px per mm)
    'everest': (0.0, 0.07, 2600), 'trench': (2.5, -0.07, 2600), 'ocean': (3.15, -0.01, 2600),
    'jet': (3.3, 0.08, 2600), 'space': (-0.9, 0.95, 420), 'iss': (-0.9, 4.0, 118),
    'ninety': (-1.0, 0.16, 2300), 'half': (-1.0, 0.07, 3300)}
YC = 1000
def cam_at(t):
    seq = ['everest', 'trench', 'ocean', 'jet', 'space', 'iss', 'ninety', 'half']
    starts = {'everest': st('everest'), 'trench': st('trench'), 'ocean': st('ocean'), 'jet': st('jet'),
              'space': st('tease') + 0.5, 'iss': st('iss'), 'ninety': st('ninety'), 'half': st('half')}
    cur = KF['everest']
    for i, k in enumerate(seq):
        if t >= starts[k] - 0.0:
            prev = KF[seq[i - 1]] if i else KF[k]
            dur = 1.6 if k == 'space' else 0.9
            p = ease(ramp(t, starts[k], starts[k] + dur))
            # zoom in log-space so big zooms feel smooth
            cur = (lerp(prev[0], KF[k][0], p), lerp(prev[1], KF[k][1], p), math.exp(lerp(math.log(prev[2]), math.log(KF[k][2]), p)))
    return cur

def to_scr(x, z, cam):
    cx, cz, M = cam
    return W / 2 + (x - cx) * M, YC - (z - cz) * M

def profile(t):
    cam = cam_at(t); cx, cz, M = cam
    ys = np.arange(H)
    zrow = cz + (YC - ys) / M                      # height (mm) of each row
    km = np.maximum(zrow, 0) / MMKM
    dens = np.exp(-km / 8.5)                       # air density falls by e every ~8.5 km
    sky = np.array([0.01, 0.015, 0.05])[None] * np.ones((H, 1)) + np.array([0.22, 0.45, 0.80])[None] * (0.85 * dens)[:, None]
    img = np.repeat((np.clip(sky, 0, 1) * 255).astype(np.uint8)[:, None, :], W, 1)
    im = Image.fromarray(img).convert('RGBA')
    # stars in the black part
    d = ImageDraw.Draw(im, 'RGBA')
    xs = cx + (np.arange(0, W + 8, 4) - W / 2) / M
    zt = terrain(xs)
    sea_y = YC - (0 - cz) * M
    pts = [(i * 4, YC - (z - cz) * M) for i, z in enumerate(zt)]
    # ocean water where terrain below sea level
    wpoly = [(0, H)] + [(px, max(py, sea_y)) for px, py in pts] + [(W, H)]
    d.polygon([(0, sea_y)] + [(W, sea_y), (W, H), (0, H)], fill=(20, 90, 190, 255))
    # rock / land
    d.polygon(pts + [(W, H + 10), (0, H + 10)], fill=(70, 62, 52, 255))
    d.line(pts, fill=(150, 140, 120, 255), width=3)
    # land surface tint (green-brown top skin) on land part only
    for i in range(len(pts) - 1):
        if zt[i] >= 0: d.line([pts[i], pts[i + 1]], fill=(90, 160, 90, 255), width=6)
    if sea_y < H: d.line([(0, sea_y), (W, sea_y)], fill=(140, 200, 255, 160), width=2)
    return im, cam

def hline(im, z, cam, col, label, sub=None, alpha=1.0, dash=True, side='right', size=52):
    if alpha <= 0.01: return
    _, y = to_scr(0, z, cam)
    if y < -50 or y > H + 50: return
    def f(o):
        c = tuple(col) + (int(255 * alpha),)
        if dash:
            for x0 in range(0, W, 46): o.line([(x0, y), (x0 + 28, y)], fill=c, width=6)
        else: o.line([(0, y), (W, y)], fill=c, width=6)
    blend(im, f)
    d = ImageDraw.Draw(im, 'RGBA')
    xx = W - 40 if side == 'right' else 40
    an = 'rb' if side == 'right' else 'lb'
    text(d, (xx, y - 14), label, size, col, BLACK, anchor=an, alpha=alpha)
    if sub: text(d, (xx, y + 16), sub, int(size * 0.62), WHITE, BLACK, anchor=an.replace('b', 't'), alpha=alpha)

def bracket(im, x_mm, z0, z1, cam, col, label, alpha=1.0, size=56, left=True):
    if alpha <= 0.01: return
    x, y0 = to_scr(x_mm, z0, cam); _, y1 = to_scr(x_mm, z1, cam)
    d = ImageDraw.Draw(im, 'RGBA'); c = tuple(col) + (int(255 * alpha),)
    d.line([(x, y0), (x, y1)], fill=(0, 0, 0, int(200 * alpha)), width=14); d.line([(x, y0), (x, y1)], fill=c, width=7)
    for y in (y0, y1): d.line([(x - 22, y), (x + 22, y)], fill=c, width=7)
    text(d, (x + (-34 if left else 34), (y0 + y1) / 2), label, size, col, BLACK, anchor='rm' if left else 'lm', alpha=alpha)

def slab(im, x0, x1, z0, thick, cam, fill, edge, alpha=1.0):
    if alpha <= 0.01: return
    a, b = to_scr(x0, z0 + thick, cam); c, e = to_scr(x1, z0, cam)
    blend(im, lambda o: (o.rectangle((a, b, c, e), fill=tuple(fill) + (int(255 * alpha),)),
                         o.rectangle((a, b, c, e), outline=tuple(edge) + (int(255 * alpha),), width=3)))

def ruler(im, cam, step, label_every, unit_fmt, alpha=1.0):
    """vertical mm ruler on the left, ticks every `step` mm above sea level"""
    if alpha <= 0.01: return
    cx, cz, M = cam; d = ImageDraw.Draw(im, 'RGBA')
    blend(im, lambda o: o.rectangle((0, 0, 118, H), fill=(5, 8, 20, int(150 * alpha))))
    k0 = math.floor((cz - (H - YC) / M) / step); k1 = math.ceil((cz + YC / M) / step)
    for k in range(k0, k1 + 1):
        z = k * step; _, y = to_scr(0, z, cam)
        major = (k % label_every == 0)
        d.line([(0, y), (40 if major else 22, y)], fill=(255, 255, 255, int((230 if major else 120) * alpha)), width=4 if major else 2)
        if major and k >= 0: text(d, (48, y), unit_fmt(z), 30, WHITE, BLACK, anchor='lm', stroke=4, alpha=alpha)

def jet_icon(im, x, y, s, alpha=1.0):
    def f(o):
        c = (240, 240, 245, int(255 * alpha))
        o.polygon([(x - 60 * s, y), (x + 60 * s, y - 6 * s), (x + 66 * s, y), (x + 60 * s, y + 6 * s)], fill=c)
        o.polygon([(x - 5 * s, y), (x + 22 * s, y), (x - 18 * s, y + 36 * s), (x - 30 * s, y + 36 * s)], fill=c)
        o.polygon([(x - 5 * s, y), (x + 22 * s, y), (x - 18 * s, y - 36 * s), (x - 30 * s, y - 36 * s)], fill=c)
        o.polygon([(x - 52 * s, y), (x - 40 * s, y), (x - 56 * s, y - 20 * s), (x - 62 * s, y - 20 * s)], fill=c)
    blend(im, f)
def iss_icon(im, x, y, s, alpha=1.0):
    def f(o):
        c = (230, 220, 170, int(255 * alpha)); g = (80, 110, 190, int(255 * alpha))
        o.rectangle((x - 70 * s, y - 4 * s, x + 70 * s, y + 4 * s), fill=c)
        for dx in (-64, -40, 40, 64): o.rectangle((x + (dx - 9) * s, y - 34 * s, x + (dx + 9) * s, y + 34 * s), fill=g)
        o.rectangle((x - 14 * s, y - 10 * s, x + 14 * s, y + 10 * s), fill=c)
    blend(im, f)

def top_text(im, lines, t, a, b, ys=(170, 330), h=560):
    al = xf(t, a, b, 0.18, 0.2)
    if al <= 0: return
    grad(im, True, h, int(230 * al)); d = ImageDraw.Draw(im, 'RGBA')
    for (s, size, col), y in zip(lines, ys):
        ptext(d, (W / 2, y), s, size, col, t, a, b)

def bottom_text(im, lines, t, a, b, ys=(1640, 1790), h=560):
    al = xf(t, a, b, 0.18, 0.2)
    if al <= 0: return
    grad(im, False, h, int(230 * al)); d = ImageDraw.Draw(im, 'RGBA')
    for (s, size, col), y in zip(lines, ys):
        ptext(d, (W / 2, y), s, size, col, t, a, b)

def fit(s, size, maxw=1000):
    while F(BLACK, size).getlength(s) + size // 5 > maxw and size > 30: size -= 4
    return size

# ------------------------------------------------------------------ frame
def frame(t):
    if t < st('everest') - 0.35:
        return ball_scene(t)
    if t < st('breath') - 0.3:
        im = profile_scene(t)
        if t > st('everest') - 0.35 and t < st('everest') + 0.1:   # flash-cut from the ball into the magnifier
            a = 1 - ramp(t, st('everest') - 0.35, st('everest') + 0.1)
            im.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(160 * a))))
        return im
    return ball_scene(t)

def ball_scene(t):
    im = BG.copy()
    d = ImageDraw.Draw(im, 'RGBA')
    if t < st('shrink'):          # HOOK: Earth already painted as a basketball, mid-spin, question on screen
        z = 1.0 + 0.05 * (1 - ease(ramp(t, 0, 0.6)))
        px = int(820 * z) // 2 * 2
        spr = earth_ball(px, t, seams=0.85)
        paste_c(im, glow(int(px * 0.62), (90, 170, 255), 2.2), W / 2, 1010, 0.45)
        paste_c(im, spr, W / 2, 1010)
        top_text(im, [('IF EARTH WERE A', 92, WHITE), ('BASKETBALL…', 128, ORANGE)], t, -1, st('shrink') + 0.05, ys=(200, 340))
        bottom_text(im, [('HOW THICK IS', 104, WHITE), ('THE AIR?', 150, CYAN)], t, -1, st('shrink') + 0.05, ys=(1600, 1760))
        return im
    if t < st('everest'):         # SHRINK: Earth (12,742 km) -> basketball (24 cm)
        a = st('shrink'); p = ease(ramp(t, a + 1.0, a + 3.2))
        epx = int(lerp(860, 420, p)) // 2 * 2
        ex = lerp(W / 2, W / 2 - 250, p)
        paste_c(im, earth_ball(epx, t), ex, 1000)
        d = ImageDraw.Draw(im, 'RGBA')
        al = xf(t, a + 0.1, a + 2.4, 0.3, 0.4)
        if al > 0:
            y = 1000 + epx / 2 + 60
            d.line([(ex - epx / 2, y), (ex + epx / 2, y)], fill=(255, 205, 90, int(255 * al)), width=8)
            text(d, (ex, y + 70), '12,742 KM WIDE', 72, GOLD, BLACK, alpha=al)
        bp = ease(ramp(t, a + 2.6, a + 3.4))
        if bp > 0:
            bx = W / 2 + 250
            paste_c(im, basketball(420, t), bx, 1000, bp)
            text(d, (W / 2, 1300), '=', 140, WHITE, BLACK, alpha=bp)
            text(d, (bx, 1290), '24 CM', 76, ORANGE, BLACK, alpha=bp)
            text(d, (ex, 1290), 'EARTH', 76, CYAN, BLACK, alpha=bp)
        top_text(im, [('SHRINK EARTH TO', 88, WHITE), ('ONE BASKETBALL', 104, ORANGE)], t, a, st('everest') + 0.2, ys=(200, 330))
        al2 = ease(ramp(t, a + 3.6, a + 4.0))
        if al2 > 0: pill2(im, W / 2, 1560, 'SCALE  1 : 53 MILLION', 58, (30, 110, 170), al2)
        return im
    # BREATH / SHARE / COMMENT / LOOP: the whole ball again, air layer flagged
    a = st('breath') - 0.3
    lp = ease(ramp(t, st('loop') - 0.2, st('loop') + 0.6))
    px = int(lerp(780, 820, lp)) // 2 * 2
    seams = 0.85 * lp
    paste_c(im, glow(int(px * 0.62), (90, 170, 255), 2.2), W / 2, 1010, 0.45)
    paste_c(im, earth_ball(px, t, seams=seams), W / 2, 1010)
    d = ImageDraw.Draw(im, 'RGBA')
    if t < st('share') + 0.2:
        # true thickness of half the air at this size: HALF mm on a 238.5 mm ball -> px fraction
        true_px = HALF / 238.5 * px
        al = xf(t, a + 0.2, st('share') + 0.2, 0.3, 0.3)
        r = px / 2 + 2
        blend(im, lambda o: o.arc((W / 2 - r, 1010 - r, W / 2 + r, 1010 + r), 200, 340, fill=(140, 230, 255, int(255 * al)), width=3))
        text(d, (W / 2, 1010 - r - 70), 'TO SCALE, THE AIR IS THINNER THAN THIS LINE', 40, CYAN, BLACK, alpha=al)
        top_text(im, [('EVERY BREATH', 124, WHITE), ('YOU EVER TOOK', 104, CYAN)], t, a, st('share') + 0.1, ys=(190, 330))
        bottom_text(im, [('CAME FROM A', 88, WHITE), ('PAPER-THIN LAYER', 96, GOLD)], t, a + 0.6, st('share') + 0.1, ys=(1640, 1780))
    if st('share') - 0.1 < t < st('comment'):
        top_text(im, [('SEND THIS TO SOMEONE', 76, WHITE), ('WHO THINKS THE SKY', 76, WHITE), ('GOES ON FOREVER', 92, CYAN)], t, st('share') - 0.05, st('comment') + 0.05, ys=(170, 280, 400), h=640)
    if st('comment') - 0.1 < t < st('loop'):
        top_text(im, [('DID YOU GUESS', 100, WHITE), ('IT WAS THAT THIN?', 96, GOLD)], t, st('comment') - 0.05, st('loop') + 0.05, ys=(200, 330))
        al = ease(ramp(t, st('comment') + 1.0, st('comment') + 1.3))
        pill2(im, W / 2 - 200, 1680, 'YES', 90, (40, 150, 80), al); pill2(im, W / 2 + 200, 1680, 'NO', 90, (190, 50, 50), al)
    if t >= st('loop') - 0.1:
        top_text(im, [('IF EARTH WERE A', 92, WHITE), ('BASKETBALL…', 128, ORANGE)], t, st('loop') - 0.05, TOTAL + 1, ys=(200, 340))
        bottom_text(im, [('HOW THICK IS', 104, WHITE), ('THE AIR?', 150, CYAN)], t, st('loop') + 1.0, TOTAL + 1, ys=(1600, 1760))
    return im

def mmfmt(z):
    return f'{z:.1f} mm' if z < 0.95 else f'{z:.0f} mm'

def profile_scene(t):
    im, cam = profile(t)
    cx, cz, M = cam
    d = ImageDraw.Draw(im, 'RGBA')
    # ruler: fine ticks when zoomed in, coarse when out
    if M > 1500: ruler(im, cam, 0.02, 5, lambda z: f'{z:.1f} mm')
    elif M > 300: ruler(im, cam, 0.1, 5, lambda z: f'{z:.1f}'.rstrip('0').rstrip('.') + ' mm')
    else: ruler(im, cam, 0.5, 2, lambda z: f'{z:.0f} mm')
    pill2(im, W / 2 + 40, 1860, 'EDGE OF THE BALL · ZOOMED IN · TO SCALE', 34, (20, 40, 80))
    # EVEREST
    a, b = st('everest'), st('trench') + 0.3
    al = xf(t, a + 0.6, b, 0.3, 0.3)
    if al > 0:
        bracket(im, 0.12, 0, EVEREST, cam, GOLD, '', al)
        slab(im, -0.16, -0.03, 0, PAPER, cam, (245, 245, 238), (120, 120, 120), al)
        slab(im, -0.16, -0.03, PAPER, PAPER, cam, (235, 235, 228), (120, 120, 120), al)
        x, y = to_scr(-0.095, 2 * PAPER, cam); text(d, (x, y - 40), '2 SHEETS OF PAPER', 40, WHITE, BLACK, alpha=al)
        text(d, (x, y + 5 - 0), 'OF PAPER', 40, WHITE, BLACK, alpha=al * 0)
        x, y = to_scr(0.0, EVEREST, cam); text(d, (x + 60, y - 60), '0.17 MM', 70, GOLD, BLACK, alpha=al)
    top_text(im, [('MOUNT EVEREST', 100, WHITE), ('= 0.17 MM BUMP', 96, GOLD)], t, a, b - 0.3, ys=(180, 310))
    # TRENCH
    a, b = st('trench'), st('ocean') + 0.2
    al = xf(t, a + 0.7, b, 0.3, 0.3)
    if al > 0:
        bracket(im, 2.5 + 0.05, 0, -TRENCH, cam, RED, '0.2 MM', al, size=66, left=False)
    top_text(im, [('DEEPEST OCEAN', 100, WHITE), ('= 0.2 MM SCRATCH', 92, RED)], t, a, b - 0.2, ys=(180, 310))
    # OCEAN + HAIR
    a, b = st('ocean'), st('jet') + 0.2
    al = xf(t, a + 0.7, b, 0.3, 0.3)
    if al > 0:
        bracket(im, 3.32, 0, -OCEAN, cam, CYAN, 'AVG OCEAN', al, size=50)
        hx, hz = 3.06, -OCEAN / 2
        x, y = to_scr(hx, hz, cam); r = HAIR / 2 * M
        blend(im, lambda o: o.ellipse((x - r, y - r, x + r, y + r), fill=(60, 40, 25, int(255 * al)), outline=(230, 200, 150, int(255 * al)), width=3))
        text(d, (x, y + r + 50), 'HUMAN HAIR', 44, WHITE, BLACK, alpha=al)
        text(d, (x, y + r + 95), '(~0.07 mm)', 34, GREY, BLACK, alpha=al)
    top_text(im, [('ALL THE OCEANS', 100, WHITE), ('≈ HAIR-THIN FILM', 92, CYAN)], t, a, b - 0.2, ys=(180, 310))
    # JET
    a, b = st('jet'), st('tease') + 0.3
    al = xf(t, a + 0.6, b, 0.3, 0.3)
    if al > 0:
        hline(im, JET, cam, WHITE, 'JETS · 11 KM', '= 0.2 mm up', al, side='right', size=48)
        x, y = to_scr(3.13 + 0.02 * (t - a), JET, cam); jet_icon(im, x, y, 1.1, al)
        text(d, (x, y + 70), 'plane not to scale', 28, GREY, BLACK, alpha=al)
    top_text(im, [('PASSENGER JETS', 96, WHITE), ('FLY 0.2 MM UP', 104, WHITE)], t, a, b - 0.3, ys=(180, 310))
    # TEASE
    a, b = st('tease'), st('space') + 0.1
    top_text(im, [('BUT THE AIR…', 120, CYAN)], t, a, b, ys=(260,))
    # SPACE + NICKEL
    a, b = st('space'), st('iss') + 0.6
    al = xf(t, a, b, 0.3, 0.3)
    if al > 0:
        hline(im, KARMAN, cam, (255, 120, 220), 'SPACE · 100 KM', '= 1.87 mm', al, side='right', size=54)
        nal = al * ease(ramp(t, a + 3.2, a + 3.6))
        slab(im, cx - 3.0, cx - 0.2, 0, NICKEL, cam, (170, 175, 185), (230, 235, 245), nal)
        x, y = to_scr(cx - 0.68, NICKEL / 2, cam); text(d, (x, y - 30), 'A NICKEL', 48, WHITE, BLACK, alpha=nal)
        text(d, (x, y + 30), '1.95 mm thick', 34, WHITE, BLACK, alpha=nal)
    top_text(im, [('SPACE BEGINS', 104, WHITE), ('UNDER 2 MM UP', 104, (255, 120, 220))], t, a, st('iss') + 0.1, ys=(180, 310))
    # ISS
    a, b = st('iss'), st('ninety') + 0.3
    al = xf(t, a + 0.6, b, 0.3, 0.3)
    if al > 0:
        x, y = to_scr(cx - 0.9, ISS, cam); iss_icon(im, x, y, 1.3, al)
        text(d, (x, y + 70), 'not to scale', 28, GREY, BLACK, alpha=al)
        hline(im, ISS, cam, (230, 220, 170), 'SPACE STATION', '≈ 7.5 mm up', al, side='right', size=50)
    top_text(im, [('SPACE STATION', 100, WHITE), ('< 1 CM ABOVE', 104, (230, 220, 170))], t, a, b - 0.3, ys=(180, 310))
    # NINETY
    a, b = st('ninety'), st('half') + 0.2
    al = xf(t, a + 0.6, b, 0.3, 0.3)
    if al > 0:
        hline(im, NINETY, cam, CYAN, '90% OF ALL AIR', 'below 0.3 mm', al, side='right', size=56)
        _, y0 = to_scr(0, 0, cam); _, y1 = to_scr(0, NINETY, cam)
        blend(im, lambda o: o.rectangle((118, y1, W, y0), fill=(90, 200, 255, int(45 * al))))
    top_text(im, [('90% OF THE AIR', 104, WHITE), ('UNDER 0.3 MM', 110, CYAN)], t, a, b - 0.2, ys=(180, 310))
    # HALF + PAPER (the reveal)
    a, b = st('half'), TOTAL
    al = xf(t, a + 0.4, b, 0.3, 0.3)
    if al > 0:
        hline(im, HALF, cam, GOLD, 'HALF OF ALL AIR', 'below 0.1 mm', al, side='right', size=60)
        pal = al * ease(ramp(t, a + 2.6, a + 3.0))
        slab(im, cx - 0.135, cx + 0.015, 0, PAPER, cam, (248, 248, 240), (110, 110, 110), pal)
        x, y = to_scr(cx - 0.06, PAPER / 2, cam); text(d, (x, y), '1 SHEET OF PAPER', 38, (40, 40, 50), BLACK, stroke=0, alpha=pal)
        if t > a + 2.6 and t < a + 3.0:
            im.alpha_composite(Image.new('RGBA', (W, H), (255, 240, 200, int(120 * (1 - ramp(t, a + 2.6, a + 3.0))))))
    top_text(im, [('HALF OF ALL AIR', 104, WHITE), ('= ONE SHEET', 120, GOLD), ('OF PAPER', 120, GOLD)], t, a + 2.6, b, ys=(170, 300, 430), h=620)
    top_text(im, [('HALF OF', 110, WHITE), ('ALL THE AIR…', 110, GOLD)], t, a, a + 2.65, ys=(190, 320))
    return im

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'still':
        for tt in map(float, sys.argv[2:]):
            frame(tt).convert('RGB').save(f'f_{tt:05.2f}.jpg', quality=90)
    else:
        i0, i1, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', out + '.tmp.mp4'], stdin=subprocess.PIPE)
        for i in range(i0, i1):
            p.stdin.write(frame(i / FPS).convert('RGB').tobytes())
        p.stdin.close(); p.wait()
        if p.returncode == 0: os.rename(out + '.tmp.mp4', out)
