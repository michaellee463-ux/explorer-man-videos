"""Scene drawing, part A: shared helpers, the HUD, the time-jump ladder and the 'future' scenes.
Every 3D picture is a Blender render made by assets_bpy.py; everything drawn here in 2D is a labelled illustration
except the items marked 'to scale' (GPS/ISS orbit sizes, the log ladder positions, the time-stretch curve)."""
import math, json, os
import numpy as np
from PIL import Image, ImageDraw
from base import *

SRC = (2304, 1296)


def J(name): return sp(('json', name), lambda: json.load(open(os.path.join(HERE, 'assets', name + '.json'))))
def ap(t, t0, d=0.4): return eramp(t, t0, t0 + d)
def win(t, a, b, fi=0.35, fo=0.3): return min(eramp(t, a, a + fi), 1.0 - eramp(t, b - fo, b))
def mix(a, b, u): return tuple(int(round(a[i] + (b[i] - a[i]) * u)) for i in range(3))


def dbg(name, sub=26, gain=1.2):
    """A flat backdrop, darkened (the generated ones have a grey floor)."""
    def mk():
        a = np.asarray(load(name, 'RGB')).astype(np.float32); return Image.fromarray(np.clip((a - sub) * gain, 0, 255).astype(np.uint8))
    return sp(('dbg', name, sub, gain), mk)


def kb(src, t, t0, t1, z0=1.0, z1=1.08, c0=(0.5, 0.5), c1=None, scrims=True):
    """Slow push/pan on a picture. Returns the RGBA frame, a mapper from source pixels to screen pixels, and the scale."""
    c1 = c1 or c0; u = ramp(t, t0, t1); z = lerp(z0, z1, u); cx = lerp(c0[0], c1[0], u) * src.width; cy = lerp(c0[1], c1[1], u) * src.height
    bs = max(W / src.width, H / src.height); cw = W / (bs * z); ch = H / (bs * z)
    x0 = min(max(cx - cw / 2, 0), src.width - cw); y0 = min(max(cy - ch / 2, 0), src.height - ch)
    im = src.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch)).convert('RGBA'); k = W / cw
    if scrims: im.alpha_composite(scrim(250, True, 170)); im.alpha_composite(scrim(190, False, 215), (0, H - 190))
    return im, (lambda p: ((p[0] - x0) * k, (p[1] - y0) * k)), k


def projector(loc, look, lens, res=SRC):
    """The same pinhole camera as the Blender scene: world point -> pixel in the render."""
    loc = np.array(loc, float); f = np.array(look, float) - loc; f /= np.linalg.norm(f)
    r = np.cross(f, [0, 0, 1.0]); r /= np.linalg.norm(r); u = np.cross(r, f); kk = lens / 36.0 * res[0]
    def P(p):
        d = np.array(p, float) - loc; z = d @ f
        return (res[0] / 2 + (d @ r) / z * kk, res[1] / 2 - (d @ u) / z * kk)
    return P


def dim_all(im, a, col=(2, 4, 12)):
    if a > 0.004: rect_a(im, (0, 0, W, H), col, a)


def head(im, t, t0, t1, title, kicker=None, col=WHITE, kcol=GOLD, y=150, size=80, maxw=1680, kpill=None):
    a = win(t, t0, t1)
    if a <= 0.004: return
    dy = (1 - ap(t, t0, 0.35)) * 14
    if kicker:
        if kpill: pill(im, W / 2, 60, kicker, 30, kpill, WHITE, alpha=a)
        else: text(im, (W / 2, 60), kicker, fit(kicker, 30, 980, BOLD), kcol, BOLD, alpha=a, stroke=3)
    text(im, (W / 2, y + dy), title, fit(title, size, maxw), col, alpha=a)


def sub(im, t, t0, t1, s, col=GREY):
    a = win(t, t0, t1)
    if a > 0.004: text(im, (W / 2, 1032), s, fit(s, 27, 1800, SEMI), col, SEMI, alpha=a, stroke=3)


def ptext(im, xy, s, size, col, t, t0, font=BLACK, maxw=None, anchor='mm', alpha=1.0, stroke=None):
    """Text that pops in at t0 (slight overshoot)."""
    u = ramp(t, t0, t0 + 0.42)
    if u <= 0 or alpha <= 0.004: return
    sc = 1.0 if u >= 1 else 0.72 + 0.28 * ease(u) + 0.10 * math.sin(math.pi * u)
    if maxw: size = fit(s, size, maxw, font)
    text(im, xy, s, int(size * sc), col, font, anchor, alpha=alpha * min(1.0, u * 3), stroke=stroke)


def card(im, box, alpha=1.0, outline=None, fill=0.80, col=(8, 12, 30), radius=26, ow=3):
    if alpha <= 0.004: return
    rect_a(im, box, col, fill * alpha, radius=radius)
    if outline: rect_a(im, box, None, alpha, radius=radius, outline=outline, owidth=ow)


def check(im, cx, cy, s, col=GREEN, alpha=1.0, w=None):
    w = w or max(4, int(s * 0.24)); line_a(im, [(cx - s * 0.50, cy + s * 0.02), (cx - s * 0.14, cy + s * 0.38), (cx + s * 0.52, cy - s * 0.40)], col, w, alpha)


def cross(im, cx, cy, s, col=RED, alpha=1.0, w=None):
    w = w or max(4, int(s * 0.24)); h = s * 0.42
    line_a(im, [(cx - h, cy - h), (cx + h, cy + h)], col, w, alpha); line_a(im, [(cx - h, cy + h), (cx + h, cy - h)], col, w, alpha)


def arrow(im, p0, p1, col, width=6, alpha=1.0, hd=22):
    if alpha <= 0.004: return
    line_a(im, [p0, p1], col, width, alpha); a = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    for s in (-1, 1):
        line_a(im, [p1, (p1[0] - hd * math.cos(a + s * 0.5), p1[1] - hd * math.sin(a + s * 0.5))], col, width, alpha)


def dashed(im, p0, p1, col, width=3, alpha=1.0, dash=18, gap=14):
    if alpha <= 0.004: return
    L_ = math.hypot(p1[0] - p0[0], p1[1] - p0[1]); n = max(1, int(L_ / (dash + gap)))
    for i in range(n + 1):
        a0 = i * (dash + gap) / L_; a1 = min(1.0, a0 + dash / L_)
        if a0 >= 1: break
        line_a(im, [(lerp(p0[0], p1[0], a0), lerp(p0[1], p1[1], a0)), (lerp(p0[0], p1[0], a1), lerp(p0[1], p1[1], a1))], col, width, alpha)


def glow(im, cx, cy, r, col=WHITE, alpha=1.0, core=0.30):
    r = int(r)
    def mk():
        s = (2 * r) | 1; yy, xx = np.mgrid[0:s, 0:s]; d = np.hypot(xx - s // 2, yy - s // 2) / (s / 2)
        a = np.clip(np.exp(-(d / 0.40) ** 2) - math.exp(-(1 / 0.40) ** 2), 0, 1); wgt = np.clip(1 - d / core, 0, 1)[..., None]
        arr = np.zeros((s, s, 4), np.uint8); c = np.array(col, np.float32)[None, None, :]
        arr[..., :3] = np.clip(c + (255 - c) * wgt, 0, 255); arr[..., 3] = (np.maximum(a, wgt[..., 0] ** 0.5) * 255).astype(np.uint8)
        return Image.fromarray(arr, 'RGBA')
    paste_c(im, sp(('glow', r, tuple(col), core), mk), cx, cy, alpha)


def _clock_face(r, col):
    s = 2 * r + 12; q = 3; lay = Image.new('RGBA', (s * q, s * q), tuple(col) + (0,)); d = ImageDraw.Draw(lay); c = s * q / 2; R = r * q
    d.ellipse((c - R, c - R, c + R, c + R), fill=(8, 12, 30, 238), outline=tuple(col) + (255,), width=max(6, int(R * 0.085)))
    for k_ in range(12):
        a = k_ * math.pi / 6; r0 = R * (0.70 if k_ % 3 == 0 else 0.80)
        d.line((c + r0 * math.sin(a), c - r0 * math.cos(a), c + R * 0.88 * math.sin(a), c - R * 0.88 * math.cos(a)), fill=tuple(col) + (255,), width=max(3, int(R * 0.04)))
    return lay.resize((s, s), Image.LANCZOS)


def clock(im, cx, cy, r, turns, col=WHITE, alpha=1.0):
    if alpha <= 0.004: return
    r = int(r); paste_c(im, sp(('clk', r, tuple(col)), lambda: _clock_face(r, col)), cx, cy, alpha)
    ang = 2 * math.pi * turns; line_a(im, [(cx, cy), (cx + r * 0.70 * math.sin(ang), cy - r * 0.70 * math.cos(ang))], col, max(3, int(r * 0.11)), alpha)
    disc(im, cx, cy, max(3, r * 0.10), col, alpha)


def earth(rad): return scaled('earth.png', 2 * rad / 0.8)        # the sprite's solid body spans 0.8 of its width


# ------------------------------------------------------------------ HUD: verdict pills + progress bar
T_FUT = st('fverdict') + 1.45; T_PAST = st('v2') + 6.3


def hud(im, t):
    a = ap(t, st('intro') + 0.3, 0.6)
    if a > 0.004:
        fut = ap(t, T_FUT, 0.3); past = ap(t, T_PAST, 0.3)
        w1 = 222 + 150 * fut
        card(im, (36, 28, 36 + w1, 92), a, outline=mix((120, 135, 170), GREEN, fut), fill=0.86, radius=32)
        text(im, (62, 60), 'FUTURE', 30, WHITE, BLACK, 'lm', stroke=0, alpha=a)
        if fut < 1: text(im, (228, 60), '?', 34, GOLD, BLACK, 'mm', stroke=0, alpha=a * (1 - fut))
        if fut > 0: check(im, 222, 60, 24, GREEN, a * fut); text(im, (250, 60), 'PROVEN', 30, GREEN, BLACK, 'lm', stroke=0, alpha=a * fut)
        w2 = 178 + 256 * past; x0 = 1884 - w2
        card(im, (x0, 28, 1884, 92), a, outline=mix((120, 135, 170), GOLD, past), fill=0.86, radius=32)
        text(im, (x0 + 26, 60), 'PAST', 30, WHITE, BLACK, 'lm', stroke=0, alpha=a)
        if past < 1: text(im, (x0 + 146, 60), '?', 34, GOLD, BLACK, 'mm', stroke=0, alpha=a * (1 - past))
        if past > 0: text(im, (x0 + 128, 60), 'NOBODY KNOWS', 30, GOLD, BLACK, 'lm', stroke=0, alpha=a * past)
    rect_a(im, (0, 1070, W, 1080), (255, 255, 255), 0.10)
    rect_a(im, (0, 1070, max(2, int(W * t / TOTAL)), 1080), GOLD, 0.92)
    for _, ct in CHAPTERS[1:]:
        x = int(W * ct / TOTAL); rect_a(im, (x - 2, 1070, x + 2, 1080), INK, 0.9)


# ------------------------------------------------------------------ the time-jump ladder (log scale, positions to scale)
RUNG_T = dict(jet=st('howfar') + 1.0, iss=st('iss') + 6.6, rec=st('record') + 8.9, lhc=st('lhc') + 8.7, ship=st('reveal') + 0.72)
LAD = [('jet', 5.9e-8, 'PASSENGER JET, 1971', '59 billionths of a second', 910), ('iss', 4.5e-3, '6 MONTHS ON THE SPACE STATION', '≈ 0.005 seconds', 802),
       ('rec', 2.74e-2, 'RECORD: 1,111 DAYS IN ORBIT', '≈ 0.03 seconds', 706), ('lhc', 7247.0, 'LHC PROTON, EACH SECOND OF ITS TIME', '≈ 2 hours', 565),
       ('ship', 7.89e13, '1 g SHIP TO ANDROMEDA', '2.5 million years', 262)]
LTICKS = [(1e-6, '1 millionth of a second'), (1e-3, '1 thousandth of a second'), (1.0, '1 second'), (3600.0, '1 hour'), (3.156e7, '1 year'), (3.156e10, '1,000 years'), (3.156e13, '1 million years')]
def ly(sec): return 950 - (math.log10(sec) + 8.5) / 22.8 * 710


def ladder(im, t, alpha=1.0, ax=1342):
    if alpha <= 0.004: return
    card(im, (1040, 212, 1892, 992), alpha, fill=0.78, outline=(70, 90, 140))
    arrow(im, (ax, 954), (ax, 232), GREY, 4, alpha, hd=16)
    for sec, lab in LTICKS:
        y = ly(sec); line_a(im, [(ax - 10, y), (ax + 10, y)], GREY, 3, alpha); text(im, (ax - 22, y), lab, 21, GREY, SEMI, 'rm', stroke=0, alpha=alpha * 0.92)
    text(im, (1466, 972), 'HOW FAR INTO THE FUTURE · logarithmic scale, rungs placed to scale', 20, DIM, SEMI, stroke=0, alpha=alpha)
    for key, sec, title, val, yl in LAD:
        y = ly(sec); on = ap(t, RUNG_T[key], 0.4)
        if key == 'ship' and on < 1:
            q = alpha * (1 - on); pulse = 0.5 + 0.5 * math.sin(t * 5.0); tz = ap(t, st('tease2') + 4.3, 0.4)
            ring(im, ax, y, 13 + 3 * pulse, GOLD, 4, q)
            text(im, (ax + 52, yl - 20), 'TOP OF THE LADDER', 22, GREY, BOLD, 'lm', stroke=0, alpha=q)
            text(im, (ax + 52, yl + 16), '?', 38, GOLD, BLACK, 'lm', stroke=0, alpha=q * (1 - tz)); text(im, (ax + 52, yl + 16), 'MILLIONS OF YEARS', 36, GOLD, BLACK, 'lm', stroke=0, alpha=q * tz)
        if on > 0:
            a = alpha * on; fresh = 1 - ramp(t, RUNG_T[key] + 0.5, RUNG_T[key] + 2.6)
            if fresh > 0: glow(im, ax, y, 36, GOLD, a * fresh)
            disc(im, ax, y, 10, GOLD, a); line_a(im, [(ax + 12, y), (ax + 44, yl)], GOLD, 2, a * 0.8)
            text(im, (ax + 52, yl - 20), title, fit(title, 22, 480, BOLD), CYAN, BOLD, 'lm', stroke=0, alpha=a)
            text(im, (ax + 52, yl + 16), val, 36, mix(WHITE, GOLD, max(fresh, 1.0 if key == 'ship' else 0.0)), BLACK, 'lm', stroke=0, alpha=a)


# ------------------------------------------------------------------ 1. hook / tease / intro (wormhole hero)
def _rscrim():
    a = np.clip((np.arange(W) - 640) / 420.0, 0, 1) ** 1.3 * 150; arr = np.zeros((H, W, 4), np.uint8); arr[..., 2] = 8; arr[..., 3] = a.astype(np.uint8)[None, :]
    return Image.fromarray(arr, 'RGBA')


def _bar():
    w, h = 1440, 30; x = np.linspace(0, 1, w)[None, :, None]; g = np.array(GREEN, np.float32); o = np.array(GOLD, np.float32); r = np.array(RED, np.float32)
    c = np.where(x < 0.5, g + (o - g) * (x * 2), o + (r - o) * (x * 2 - 1)); arr = np.zeros((h, w, 4), np.uint8); arr[..., :3] = c.astype(np.uint8); arr[..., 3] = 255
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), h // 2, fill=255); im = Image.fromarray(arr, 'RGBA'); im.putalpha(m); return im


def sc_open(t):
    im, M, k = kb(load('wormhole.jpg'), t, 0.0, st('rule'), 1.0, 1.10, (0.5, 0.5), (0.46, 0.5), scrims=False)
    im.alpha_composite(sp('rscrim', _rscrim)); im.alpha_composite(scrim(190, False, 215), (0, H - 190))
    x = 1335; h0 = st('hook'); s0 = st('tease'); i0 = st('intro')
    a1 = 1 - ap(t, s0 - 0.3, 0.3)
    if a1 > 0.004:
        text(im, (x, 290), 'IS TIME TRAVEL', fit('IS TIME TRAVEL', 116, 980), WHITE, alpha=a1); text(im, (x, 432), 'POSSIBLE?', fit('POSSIBLE?', 172, 980), GOLD, alpha=a1)
        f = ap(t, h0 + 1.30, 0.25) * a1; y_ = ap(t, h0 + 2.02, 0.2) * a1
        text(im, (x - 120, 610), 'INTO THE FUTURE:', 58, CYAN, alpha=f)
        if y_ > 0: ptext(im, (x + 300, 610), 'YES', 84, GREEN, t, h0 + 2.02, alpha=a1); check(im, x + 430, 606, 54, GREEN, y_)
        pill(im, x, 740, "IT'S ALREADY BEEN DONE", 44, (22, 120, 62), WHITE, alpha=ap(t, h0 + 2.55, 0.25) * a1)
    a2 = win(t, s0 - 0.05, i0 - 0.1)
    if a2 > 0.004:
        text(im, (x, 290), 'INTO THE PAST?', fit('INTO THE PAST?', 116, 980), WHITE, alpha=a2)
        b = ap(t, s0 + 1.25, 0.3) * a2; text(im, (x, 440), "EINSTEIN'S EQUATIONS", 66, CYAN, alpha=b); text(im, (x, 522), "DON'T FORBID IT", 66, CYAN, alpha=b)
        pill(im, x, 690, "BUT THERE'S A CATCH…", 52, (196, 44, 44), WHITE, alpha=ap(t, s0 + 3.1, 0.3) * a2)
    a3 = ap(t, i0 - 0.1, 0.4)
    if a3 > 0.004:
        dim_all(im, 0.60 * a3); text(im, (W / 2, 250), 'EVERY WAY TO TRAVEL THROUGH TIME', fit('EVERY WAY TO TRAVEL THROUGH TIME', 84, 1640), WHITE, alpha=a3)
        paste_c(im, sp('bar', _bar), W / 2, 560, a3)
        text(im, (240, 480), 'PROVEN', 58, GREEN, anchor='lm', alpha=ap(t, i0 + 2.0, 0.3)); text(im, (1680, 480), 'MAYBE IMPOSSIBLE', 58, RED, anchor='rm', alpha=ap(t, i0 + 2.95, 0.3))
        for n, (fx, lab) in enumerate([(0.06, 'SPEED'), (0.21, 'GRAVITY'), (0.37, 'BLACK HOLES'), (0.63, 'WORMHOLES'), (0.79, 'COSMIC STRINGS'), (0.94, 'WARP DRIVES')]):
            q = ap(t, i0 + 0.5 + 0.28 * n, 0.3) * a3; px = 240 + 1440 * fx
            disc(im, px, 560, 19, INK, q); disc(im, px, 560, 13, WHITE, q); line_a(im, [(px, 582), (px, 640 + 44 * (n % 2))], WHITE, 3, q * 0.7)
            text(im, (px, 668 + 44 * (n % 2)), lab, 30, WHITE, BOLD, alpha=q, stroke=3)
        text(im, (W / 2, 820), 'WHAT PHYSICS SAYS IN 2026', 34, GREY, BOLD, alpha=ap(t, i0 + 1.2, 0.4) * a3, stroke=3)
    return im


# ------------------------------------------------------------------ 2. Einstein's rule: head vs feet
def _rule_comp():
    bg = dbg('bg_blue.jpg').convert('RGBA'); j = J('gridwell'); rad = j['planet_edge'][0] - j['planet'][0]
    paste_c(bg, earth(rad), j['planet'][0], j['planet'][1]); bg.alpha_composite(fade(load('gridwell.png', 'RGBA'), 0.60)); return bg.convert('RGB')


def sc_rule(t):
    t0 = st('rule'); t1 = nx('rule') + 0.3
    im, M, k = kb(sp('rule_comp', _rule_comp), t, t0 - 0.5, t1, 1.0, 1.07, (0.5, 0.57), (0.5, 0.59))
    j = J('gridwell'); px, py = M(j['planet']); rad = (j['planet_edge'][0] - j['planet'][0]) * k
    head(im, t, t0 - 0.3, t0 + 2.25, 'WHAT EINSTEIN DISCOVERED', 'START HERE')
    head(im, t, t0 + 2.3, t0 + 4.8, "TIME DOESN'T TICK THE SAME FOR EVERYONE", 'SPECIAL + GENERAL RELATIVITY')
    head(im, t, t0 + 4.85, t1, 'YOUR HEAD IS AGING FASTER THAN YOUR FEET', 'RIGHT NOW', col=GOLD)
    a = ap(t, t0 + 2.3); tt = max(0.0, t - t0 - 2.3)
    if a > 0.004:
        cx1, cy1 = px + rad + 170, py - 70; card(im, (cx1 - 150, cy1 + 76, cx1 + 150, cy1 + 162), a, fill=0.80, radius=16); clock(im, cx1, cy1, 66, tt * 0.09, ORANGE, a)
        text(im, (cx1, cy1 + 100), 'CLOSE TO EARTH', 26, ORANGE, BOLD, alpha=a, stroke=0); text(im, (cx1, cy1 + 136), 'TICKS SLOWER', 30, WHITE, alpha=a, stroke=0)
        cx2, cy2 = 270, 430; card(im, (cx2 - 150, cy2 + 76, cx2 + 150, cy2 + 162), a, fill=0.80, radius=16); clock(im, cx2, cy2, 66, tt * 0.27, CYAN, a)
        text(im, (cx2, cy2 + 100), 'FAR FROM EARTH', 26, CYAN, BOLD, alpha=a, stroke=0); text(im, (cx2, cy2 + 136), 'TICKS FASTER', 30, WHITE, alpha=a, stroke=0)
    b = ap(t, t0 + 4.9, 0.45)
    if b > 0.004:
        p = scaled('person.png', 500); X = 1640; Y = 600; paste_c(im, p, X, Y + (1 - b) * 20, b)
        card(im, (X + 40, Y - 144, X + 260, Y - 104), b, fill=0.82, radius=14); card(im, (X + 40, Y + 236, X + 260, Y + 276), b, fill=0.82, radius=14)
        clock(im, X + 150, Y - 196, 44, tt * 0.33, CYAN, b); text(im, (X + 150, Y - 124), 'HEAD: FASTER', 26, CYAN, BOLD, alpha=b, stroke=0)
        clock(im, X + 150, Y + 184, 44, tt * 0.12, ORANGE, b); text(im, (X + 150, Y + 256), 'FEET: SLOWER', 26, ORANGE, BOLD, alpha=b, stroke=0)
    sub(im, t, t0 + 2.3, t0 + 4.8, 'illustration: gravity drawn as a dent in a grid · tick rates hugely exaggerated')
    sub(im, t, t0 + 4.9, t1, 'NIST, 2010: a clock raised 33 cm ticked measurably faster · about 90 billionths of a second per 79 years for each foot of height · rates exaggerated')
    return im


# ------------------------------------------------------------------ 3. speed + gravity, the millimetre
def sc_two(t):
    t0 = st('two'); t1 = nx('two') + 0.3
    im, M, k = kb(dbg('bg_blue.jpg'), t, t0 - 1, t1, 1.10, 1.04, (0.55, 0.5), (0.5, 0.5))
    head(im, t, t0 - 0.3, t1, 'TWO THINGS SLOW A CLOCK')
    a1 = ap(t, t0 + 1.35); a2 = ap(t, t0 + 2.05); tt = t - t0
    if a1 > 0.004:
        card(im, (150, 232, 930, 650), a1, outline=CYAN); disc(im, 212, 292, 34, CYAN, a1); text(im, (212, 292), '1', 44, INK, stroke=0, alpha=a1)
        text(im, (270, 292), 'SPEED', 70, CYAN, anchor='lm', alpha=a1)
        sx = 470 + 26 * math.sin(tt * 1.3); paste_c(im, scaled('ship.png', 560), sx, 440, a1)
        for n in range(4):
            yy = 392 + n * 32; ln = 60 + 30 * ((n * 7) % 3); xx = 200 + ((tt * 520 + n * 97) % 240); line_a(im, [(xx + ln, yy), (xx, yy)], WHITE, 3, a1 * 0.35)
        clock(im, 820, 440, 58, tt * 0.07, CYAN, a1)
        text(im, (540, 600), 'THE FASTER YOU MOVE, THE SLOWER YOUR CLOCK', fit('THE FASTER YOU MOVE, THE SLOWER YOUR CLOCK', 30, 730, BOLD), WHITE, BOLD, alpha=a1, stroke=3)
    if a2 > 0.004:
        card(im, (990, 232, 1770, 650), a2, outline=ORANGE); disc(im, 1052, 292, 34, ORANGE, a2); text(im, (1052, 292), '2', 44, INK, stroke=0, alpha=a2)
        text(im, (1110, 292), 'GRAVITY', 70, ORANGE, anchor='lm', alpha=a2)
        paste_c(im, earth(92), 1150, 448, a2); clock(im, 1330, 448, 52, tt * 0.07, ORANGE, a2); clock(im, 1650, 448, 52, tt * 0.24, CYAN, a2)
        text(im, (1330, 528), 'NEAR', 24, ORANGE, BOLD, alpha=a2, stroke=3); text(im, (1650, 528), 'FAR', 24, CYAN, BOLD, alpha=a2, stroke=3)
        text(im, (1380, 600), 'THE STRONGER THE GRAVITY, THE SLOWER YOUR CLOCK', fit('THE STRONGER THE GRAVITY, THE SLOWER YOUR CLOCK', 30, 730, BOLD), WHITE, BOLD, alpha=a2, stroke=3)
    b = ap(t, t0 + 3.2)
    text(im, (W / 2, 730), "TODAY'S BEST ATOMIC CLOCKS CAN MEASURE THE DIFFERENCE ACROSS", 36, GREY, BOLD, alpha=b, stroke=3)
    ptext(im, (W / 2, 850), '1 MILLIMETER OF HEIGHT', 132, GOLD, t, t0 + 6.1, maxw=1600)
    sub(im, t, t0 + 3.2, t1, "JILA / NIST, 2022 (Nature): gravity's time shift measured across a millimeter-tall cloud of strontium atoms · clock rates exaggerated")
    return im


# ------------------------------------------------------------------ 4. Hafele & Keating
def sc_jets(t):
    t0 = st('jets'); t1 = nx('jets') + 0.3
    im, M, k = kb(dbg('bg_deep.jpg'), t, t0 - 1, t1, 1.02, 1.09, (0.45, 0.5), (0.5, 0.52))
    head(im, t, t0 - 0.3, t1, 'ATOMIC CLOCKS FLY AROUND THE WORLD', '1971 · HAFELE & KEATING')
    cx, cy, R = 500, 612, 236; rx, ry = 345, 86; tl = math.radians(-11); a = ap(t, t0 - 0.2, 0.5)
    def P(th): return (cx + rx * math.cos(th) * math.cos(tl) - ry * math.sin(th) * math.sin(tl), cy + rx * math.cos(th) * math.sin(tl) + ry * math.sin(th) * math.cos(tl))
    th = -(t - t0) * 0.85 + 2.6; front = math.sin(th) > 0
    line_a(im, [P(math.pi + i * math.pi / 40) for i in range(41)], GREY, 3, 0.45 * a)
    if not front: glow(im, *P(th), 26, GOLD, a)
    paste_c(im, earth(R), cx, cy, a)
    line_a(im, [P(i * math.pi / 40) for i in range(41)], WHITE, 4, 0.9 * a)
    if front:
        for n in range(1, 7): q = P(th + n * 0.06); disc(im, q[0], q[1], 7 - n, GOLD, a * (0.6 - n * 0.08))
        p = P(th); glow(im, p[0], p[1], 30, GOLD, a); text(im, (p[0], p[1] - 40), 'EAST →', 24, GOLD, BOLD, alpha=a, stroke=3)
    text(im, (cx, 930), 'flight path: illustration, not to scale', 22, GREY, SEMI, alpha=a, stroke=3)
    X = 1345
    text(im, (X, 300), 'THE CLOCKS THAT FLEW EAST', 44, CYAN, alpha=ap(t, t0 + 5.8)); text(im, (X, 360), 'CAME HOME', 44, CYAN, alpha=ap(t, t0 + 6.9))
    ptext(im, (X, 520), '59', 250, GOLD, t, t0 + 7.7); text(im, (X, 690), 'BILLIONTHS OF A SECOND', fit('BILLIONTHS OF A SECOND', 60, 900), WHITE, alpha=ap(t, t0 + 8.2))
    text(im, (X, 770), 'BEHIND', 60, WHITE, alpha=ap(t, t0 + 9.4))
    text(im, (X, 870), 'measured: −59 ± 10 flying east · +273 ± 7 flying west', 28, GREY, SEMI, alpha=ap(t, t0 + 8.6), stroke=3)
    sub(im, t, t0 + 0.6, t1, 'Hafele & Keating, Science, 1972: four cesium clocks on scheduled passenger flights, compared with U.S. Naval Observatory clocks')
    return im


# ------------------------------------------------------------------ 5. GPS (orbit sizes to scale)
def sc_gps(t):
    t0 = st('gps'); t1 = nx('gps') + 0.3
    im, M, k = kb(dbg('bg_deep.jpg'), t, t0 - 1, t1, 1.12, 1.05, (0.6, 0.45), (0.56, 0.48))
    head(im, t, t0 - 0.3, t1, 'GPS SATELLITE CLOCKS RUN FAST', 'YOUR PHONE DEPENDS ON THIS')
    cx, cy, R = 505, 612, 85; a = ap(t, t0 - 0.2, 0.5); rg = 4.17 * R; ri = 1.064 * R
    ring(im, cx, cy, rg, GOLD, 3, 0.85 * a, dash=16); paste_c(im, earth(R), cx, cy, a); ring(im, cx, cy, ri, CYAN, 2, a)
    for n in range(6):
        th = n * math.pi / 3 + (t - t0) * 0.16; glow(im, cx + rg * math.cos(th), cy - rg * math.sin(th), 16, GOLD, a)
    line_a(im, [(cx + ri * 0.72, cy - ri * 0.72), (cx + 150, cy - 150)], CYAN, 2, a); text(im, (cx + 156, cy - 164), 'ISS ORBIT', 22, CYAN, BOLD, anchor='lm', alpha=a, stroke=3)
    text(im, (cx + rg * 0.74 + 14, cy + rg * 0.74 + 4), 'GPS ORBIT', 24, GOLD, BOLD, anchor='lm', alpha=a, stroke=3)
    text(im, (cx, 992), 'Earth and orbit sizes to scale', 22, GREY, SEMI, alpha=a, stroke=3)
    X = 1410
    ptext(im, (X, 370), '+38', 230, GOLD, t, t0 + 3.0); text(im, (X, 520), 'MILLIONTHS OF A SECOND', fit('MILLIONTHS OF A SECOND', 58, 860), WHITE, alpha=ap(t, t0 + 3.8))
    text(im, (X, 590), 'EVERY DAY', 58, WHITE, alpha=ap(t, t0 + 5.3))
    text(im, (X, 664), 'speed: −7   ·   weaker gravity: +45', 32, GREY, SEMI, alpha=ap(t, t0 + 5.7), stroke=3)
    b = ap(t, t0 + 6.9)
    if b > 0.004:
        card(im, (1010, 730, 1810, 968), b, outline=RED); text(im, (X, 772), 'UNCORRECTED, ITS DISTANCE MEASUREMENTS DRIFT', fit('UNCORRECTED, ITS DISTANCE MEASUREMENTS DRIFT', 30, 740, BOLD), RED, BOLD, alpha=b, stroke=0)
        ptext(im, (X, 852), '≈ 11 KM A DAY', 92, GOLD, t, t0 + 9.7, maxw=740); text(im, (X, 932), '38 millionths of a second × the speed of light', 26, GREY, SEMI, alpha=ap(t, t0 + 10.2), stroke=0)
    sub(im, t, t0 + 1.2, t1, 'sources: R. Pogge (Ohio State University) · GPS World · the satellites are built to cancel this offset')
    return im


# ------------------------------------------------------------------ 6. the space station and the record (ladder starts)
def _iss_bg():
    bg = dbg('bg_deep.jpg').convert('RGBA'); paste_c(bg, earth(1050), 520, 1296 + 640); return bg.convert('RGB')


def sc_iss(t):
    th = st('howfar'); ti = st('iss'); tr = st('record'); t1 = nx('record') + 0.3
    im, M, k = kb(sp('iss_bg', _iss_bg), t, th - 0.5, t1, 1.0, 1.05, (0.5, 0.5), (0.5, 0.5))
    a = ap(t, th + 0.3, 0.6); tt = t - th
    paste_c(im, scaled('iss.png', 660), 530 + 46 * math.sin(tt * 0.22), 500 + 12 * math.sin(tt * 0.4), a)
    ladder(im, t, ap(t, th + 0.5, 0.6))
    head(im, t, th - 0.3, ti - 0.15, 'HOW FAR INTO THE FUTURE CAN YOU GO?', 'THE TIME-JUMP LADDER', size=76)
    head(im, t, ti - 0.1, ti + 4.6, '≈ 5 MILES EVERY SECOND', 'ASTRONAUTS ON THE SPACE STATION')
    head(im, t, ti + 4.7, tr - 0.15, '6 MONTHS UP THERE…', 'ASTRONAUTS ON THE SPACE STATION')
    q = win(t, ti + 6.5, tr - 0.2)
    if q > 0.004: ptext(im, (540, 836), '≈ 0.005 SECONDS', 100, GOLD, t, ti + 6.6, alpha=q, maxw=940); text(im, (540, 930), 'INTO THE FUTURE', 52, WHITE, alpha=q * ap(t, ti + 7.6))
    head(im, t, tr - 0.1, tr + 2.5, 'THE RECORD HOLDER', 'COSMONAUT OLEG KONONENKO')
    head(im, t, tr + 2.55, t1, '1,111 DAYS IN ORBIT', 'RECORD HOLDER: COSMONAUT OLEG KONONENKO')
    text(im, (540, 818), "HISTORY'S GREATEST TIME TRAVELER", fit("HISTORY'S GREATEST TIME TRAVELER", 54, 960), WHITE, alpha=ap(t, tr + 6.1))
    ptext(im, (540, 912), '≈ 0.03 SECONDS', 104, GOLD, t, tr + 8.9, maxw=940)
    sub(im, t, ti + 0.5, tr - 0.2, 'NASA: about 5 miles per second · our estimate: clocks on board fall ≈ 0.0045 s behind in six months (speed effect minus the weaker-gravity effect)')
    sub(im, t, tr + 0.5, t1, 'NASA: 1,111 days, an all-time record · our estimate from ISS speed and altitude: ≈ 0.027 s · station model: illustration')
    return im


# ------------------------------------------------------------------ 7. the faster you go (exact curve)
def sc_tease2(t):
    t0 = st('tease2'); t1 = nx('tease2') + 0.3
    im, M, k = kb(dbg('bg_deep.jpg'), t, t0 - 1, t1, 1.06, 1.10, (0.4, 0.55), (0.42, 0.55))
    head(im, t, t0 - 0.3, t0 + 1.0, "THAT'S TINY", 'SO FAR'); head(im, t, t0 + 1.05, t1, 'THE FASTER YOU GO, THE BIGGER THE JUMP', 'BUT…')
    ladder(im, t, 1.0)
    card(im, (60, 232, 1000, 992), 1.0, outline=(70, 90, 140), fill=0.78)
    ox, oy, wx, hy = 200, 890, 740, 560
    def gp(v): g = 1 / math.sqrt(1 - v * v); return (ox + wx * v, oy - (g - 1) / 9.0 * hy)
    for g in (1, 2, 4, 6, 8, 10):
        y = oy - (g - 1) / 9.0 * hy; line_a(im, [(ox, y), (ox + wx, y)], (70, 86, 124), 2, 0.8); text(im, (ox - 14, y), f'{g}×', 24, GREY, BOLD, 'rm', stroke=0)
    for v, lab in ((0, '0'), (0.5, '50%'), (0.9, '90%'), (1.0, '100%')):
        x = ox + wx * v; line_a(im, [(x, oy), (x, oy + 12)], GREY, 3); text(im, (x, oy + 34), lab, 24, GREY, BOLD, stroke=0)
    line_a(im, [(ox, oy), (ox + wx + 10, oy)], GREY, 3); line_a(im, [(ox, oy), (ox, oy - hy - 16)], GREY, 3)
    text(im, (ox + wx / 2, oy + 72), 'SPEED, AS A SHARE OF LIGHT SPEED', 24, GREY, BOLD, stroke=0); text(im, (ox + 10, 268), 'HOW MUCH TIME STRETCHES', 28, CYAN, BOLD, 'lm', stroke=0)
    text(im, (ox + 10, 300), 'exact curve from special relativity (to scale)', 20, DIM, SEMI, 'lm', stroke=0)        # subtitle under the chart title (it used to sit on top of the x-axis label)
    u = eramp(t, t0 + 1.1, t0 + 3.9); vmax = 0.995 * (1 - (1 - u) ** 2.2)
    if vmax > 0.002:
        n = max(2, int(220 * vmax)); line_a(im, [gp(vmax * i / n) for i in range(n + 1)], GOLD, 6); p = gp(vmax); glow(im, p[0], p[1], 24, GOLD)
    for v, lab, dx, dy in ((0.5, '50%: 1.15×', 0, -34), (0.9, '90%: 2.3×', -96, -24), (0.99, '99%: 7.1×', -112, -8)):
        if vmax >= v: p = gp(v); disc(im, p[0], p[1], 9, WHITE); text(im, (p[0] + dx, p[1] + dy), lab, 26, WHITE, BOLD, stroke=3)
    return im


# ------------------------------------------------------------------ 8. LHC protons
def sc_lhc(t):
    t0 = st('lhc'); t1 = nx('lhc') + 0.3
    im, M, k = kb(load('lhc.jpg'), t, t0 - 0.5, t1, 1.0, 1.10, (0.5, 0.5), (0.513, 0.49))
    j = J('lhc'); a_ = M(j['b1']); b_ = M(j['b0'])
    for n in range(4):
        s = ((t - t0) * 0.55 + n / 4) % 1.0; u0 = s ** 3.0; u1 = min(1.0, (s + 0.10) ** 3.0 + 0.004)
        p0 = (lerp(a_[0], b_[0], u0), lerp(a_[1], b_[1], u0)); p1 = (lerp(a_[0], b_[0], u1), lerp(a_[1], b_[1], u1)); wd = 3 + 40 * u1
        line_a(im, [p0, p1], CYAN, int(wd * 2.2), 0.30); line_a(im, [p0, p1], WHITE, max(2, int(wd * 0.7)), 0.92)
    head(im, t, t0 - 0.3, t0 + 2.2, 'THE LARGE HADRON COLLIDER', 'CERN'); head(im, t, t0 + 2.25, t1, '99.999999% OF LIGHT SPEED', 'LARGE HADRON COLLIDER · PROTONS', col=GOLD)
    a = ap(t, t0 + 7.4); b = ap(t, t0 + 8.66); tt = max(0.0, t - t0 - 7.4)
    if a > 0.004:
        card(im, (1080, 300, 1850, 540), a, outline=CYAN, fill=0.86); clock(im, 1190, 420, 74, tt * 0.02, CYAN, a)
        text(im, (1300, 372), "THE PROTON'S CLOCK", 32, CYAN, BOLD, 'lm', stroke=0, alpha=a); text(im, (1300, 452), '1 SECOND', 88, WHITE, anchor='lm', stroke=0, alpha=a)
    if b > 0.004:
        card(im, (1080, 580, 1850, 820), b, outline=GOLD, fill=0.86); clock(im, 1190, 700, 74, tt * 1.6, GOLD, b)
        text(im, (1300, 652), 'OUR CLOCK', 32, GOLD, BOLD, 'lm', stroke=0, alpha=b); ptext(im, (1300, 732), '≈ 2 HOURS', 88, GOLD, t, t0 + 8.7, anchor='lm', stroke=0)
    sub(im, t, t0 + 2.3, t1, 'at 6.8 TeV a proton’s time is stretched about 7,250 times: 1 second → 2 hours · tunnel and beam: illustration')
    return im


# ------------------------------------------------------------------ 9. the 1 g ship and the reveal
def _andromeda():
    g = load('milkyway.png', 'RGBA').rotate(28, resample=Image.BICUBIC); g = g.resize((340, 150), Image.LANCZOS).rotate(24, resample=Image.BICUBIC, expand=True)
    r, gg, b, al = g.split(); return Image.merge('RGBA', (r, gg.point(lambda v: int(v * 0.94)), b.point(lambda v: int(v * 0.82)), al))


def _ship_rot(): return scaled('ship.png', 620).rotate(15.7, resample=Image.BICUBIC, expand=True)


def sc_ship(t):
    t0 = st('ship'); tr = st('reveal'); ti = tr + 0.72; t1 = nx('reveal') + 0.3
    im, M, k = kb(dbg('bg_warm.jpg'), t, t0 - 0.5, t1, 1.02, 1.12, (0.45, 0.5), (0.55, 0.5))
    a = ap(t, t0 - 0.2, 0.5); A = (300, 770); B = (1640, 392)
    dashed(im, A, B, GREY, 3, 0.55 * a); paste_c(im, scaled('milkyway.png', 300), 190, 800, a); paste_c(im, sp('andromeda', _andromeda), 1745, 350, a)
    text(im, (190, 960), 'MILKY WAY', 26, WHITE, BOLD, alpha=a, stroke=3); text(im, (1745, 470), 'ANDROMEDA', 26, WHITE, BOLD, alpha=a, stroke=3)
    text(im, (1130, 660), '2.5 MILLION LIGHT-YEARS · not to scale', 24, GREY, SEMI, alpha=a * (1 - ap(t, tr - 0.3, 0.25)), stroke=3)
    u = eramp(t, t0 + 0.4, tr + 0.6); f = 0.16 + 0.66 * u
    paste_c(im, sp('ship_rot', _ship_rot), lerp(A[0], B[0], f), lerp(A[1], B[1], f), a)
    head(im, t, t0 - 0.3, t1, 'A SHIP THAT KEEPS ACCELERATING AT 1 g', 'NOW IMAGINE · A THOUGHT EXPERIMENT')
    pill(im, W / 2, 250, '1 g = THE PUSH YOU FEEL STANDING ON EARTH', 32, (20, 70, 110), WHITE, alpha=win(t, t0 + 3.3, t0 + 6.1))
    c = ap(t, t0 + 6.2)
    if c > 0.004:
        yrs = 28.6 * eramp(t, t0 + 6.3, t0 + 9.3); card(im, (90, 300, 690, 520), c, outline=CYAN, fill=0.86)
        text(im, (390, 352), 'SHIP CLOCK · YOUR OWN LIFE', 30, CYAN, BOLD, stroke=0, alpha=c)
        text(im, (390, 440), '≈ 29 YEARS' if yrs >= 28.55 else f'{yrs:.0f} YEARS', 92, WHITE, stroke=0, alpha=c)
    d = win(t, tr - 0.05, ti + 0.05, 0.25, 0.15)
    text(im, (W / 2, 600), 'BUT ON EARTH…', 84, WHITE, alpha=d)
    e = ap(t, ti, 0.2)
    if e > 0.004:
        dim_all(im, 0.66 * e); card(im, (90, 300, 690, 520), e, outline=CYAN, fill=0.86)
        text(im, (390, 352), 'SHIP CLOCK · YOUR OWN LIFE', 30, CYAN, BOLD, stroke=0, alpha=e); text(im, (390, 440), '≈ 29 YEARS', 92, WHITE, stroke=0, alpha=e)
        text(im, (W / 2, 590), 'ON EARTH', 70, WHITE, alpha=e); ptext(im, (W / 2, 740), '2.5 MILLION YEARS', 190, GOLD, t, ti, maxw=1700)
        text(im, (W / 2, 890), 'WOULD HAVE PASSED', 64, WHITE, alpha=ap(t, ti + 0.9))
        fl = math.exp(-max(0.0, t - ti) * 7.0) * 0.55
        if fl > 0.01: rect_a(im, (0, 0, W, H), (255, 240, 200), fl)
    sub(im, t, t0 + 6.3, t1, 'accelerating for the first half, braking for the second · distance: 2.5 million light-years (NASA) · no known engine could do this')
    return im
