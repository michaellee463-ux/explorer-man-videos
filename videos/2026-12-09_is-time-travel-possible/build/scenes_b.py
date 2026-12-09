"""Scene drawing, part B: the black hole, the verdict on the future, and every 'past' scene."""
from scenes_a import *
from base import _comp_clip


# ------------------------------------------------------------------ 10. black hole + star S2
def _kepler(Mm, e):
    E = Mm
    for _ in range(8): E -= (E - e * math.sin(E) - Mm) / (1 - e * math.cos(E))
    return 2 * math.atan2(math.sqrt(1 + e) * math.sin(E / 2), math.sqrt(1 - e) * math.cos(E / 2))


def sc_bh(t):
    t0 = st('bh'); t1 = nx('bh') + 0.3
    im, M, k = kb(load('blackhole.jpg'), t, t0 - 0.5, t1, 1.0, 1.14, (0.5, 0.512), (0.5, 0.512))
    c = M(J('blackhole')['centre'])
    head(im, t, t0 - 0.3, t0 + 4.0, 'NEAR A BLACK HOLE, TIME ITSELF RUNS SLOW', 'GRAVITY DOES IT TOO')
    head(im, t, t0 + 4.05, t0 + 10.2, 'A STAR SWINGS PAST A GIANT BLACK HOLE', '2018 · THE CENTER OF OUR GALAXY')
    head(im, t, t0 + 10.25, t1, 'ITS LIGHT WAS STRETCHED, JUST AS EINSTEIN PREDICTED', '2018 · STAR S2', col=GOLD, size=70)
    a = ap(t, t0 + 4.0, 0.6)
    if a > 0.004:
        e = 0.55; sa = 690 * k; ph = math.radians(-8); tp = t0 + 8.3; P_ = 17.0
        def pos(th):
            r = sa * (1 - e * e) / (1 + e * math.cos(th)); return (c[0] + r * math.cos(th + ph), c[1] - r * math.sin(th + ph) * 0.42)
        line_a(im, [pos(-math.pi + i * 2 * math.pi / 120) for i in range(121)], CYAN, 2, 0.45 * a)
        th = _kepler(2 * math.pi * (t - tp) / P_, e); p = pos(th); wr = math.exp(-((t - tp) / 1.1) ** 2)
        for n in range(1, 9):
            q = pos(_kepler(2 * math.pi * (t - n * 0.05 - tp) / P_, e)); disc(im, q[0], q[1], 7 - n * 0.6, mix((190, 215, 255), (255, 96, 60), wr), a * (0.5 - n * 0.05))
        glow(im, p[0], p[1], 30, mix((170, 205, 255), (255, 80, 50), wr), a)
        text(im, (p[0], p[1] - 46), 'STAR S2', 24, WHITE, BOLD, alpha=a, stroke=3)
    sub(im, t, t0 + 4.1, t1, "ESO / GRAVITY Collaboration, 2018: gravitational redshift of star S2 near the Milky Way's central black hole · illustration: not to scale, colour change exaggerated")
    return im


# ------------------------------------------------------------------ 11. verdict on the future
def sc_fverdict(t):
    t0 = st('fverdict'); t1 = nx('fverdict') + 0.3
    im, M, k = kb(dbg('bg_blue.jpg'), t, t0 - 0.5, t1, 1.06, 1.10)
    ladder(im, t, 1.0); head(im, t, t0 - 0.3, t1, 'SO THE FUTURE IS SETTLED', 'VERDICT, PART 1')
    text(im, (540, 400), 'THE FUTURE', 120, WHITE, alpha=ap(t, t0 - 0.1))
    a = ap(t, t0 + 1.45, 0.2)
    if a > 0.004: check(im, 250, 590, 120, GREEN, a, 28); ptext(im, (640, 590), 'PROVEN', 170, GREEN, t, t0 + 1.45, maxw=600)
    b = ap(t, t0 + 2.15, 0.3)
    if b > 0.004:
        card(im, (150, 740, 930, 880), b, outline=GOLD, fill=0.86); text(im, (480, 810), 'BUT IT’S A ONE-WAY TRIP', 46, GOLD, stroke=0, alpha=b); arrow(im, (800, 810), (890, 810), GOLD, 8, b, hd=26)
    return im


# ------------------------------------------------------------------ 12. going back + Gödel
def _godel_comp():
    bg = dbg('bg_violet.jpg').convert('RGBA'); bg.alpha_composite(load('cones.png', 'RGBA')); return bg.convert('RGB')


PC = projector((0.0, -11.5, 5.6), (0, 0, -0.25), 46)


def sc_godel(t):
    tb = st('back'); t0 = st('godel'); t1 = nx('godel') + 0.3
    im, M, k = kb(sp('godel_comp', _godel_comp), t, tb - 0.5, t1, 1.0, 1.08, (0.5, 0.5), (0.5, 0.53))
    ab = 1 - ap(t, t0 - 0.4, 0.4)
    if t >= t0 - 0.4:
        phi = 0.85 * (t - t0)
        for n in range(10, -1, -1):
            p = M(PC((3.4 * math.cos(phi - n * 0.07), 3.4 * math.sin(phi - n * 0.07), 0.0)))
            if n: disc(im, p[0], p[1], 9 - n * 0.7, GOLD, (1 - ab) * (0.55 - n * 0.05))
            else: glow(im, p[0], p[1], 34, GOLD, 1 - ab)
        head(im, t, t0 - 0.1, t1, 'EINSTEIN’S EQUATIONS ALLOW LOOPS INTO THE PAST', '1949 · MATHEMATICIAN KURT GÖDEL', size=74)
        p = M(PC((0, 0, 0.85))); text(im, (p[0], p[1] - 30), 'ORDINARY LIGHT CONE', 22, GREY, BOLD, alpha=(1 - ab) * ap(t, t0 + 1.5), stroke=3)
        p = M(PC((3.4, 0, 0.6))); text(im, (p[0] - 40, p[1] - 80), 'TILTED LIGHT CONES', 24, CYAN, BOLD, alpha=(1 - ab) * ap(t, t0 + 2.5), stroke=3)
        text(im, (W / 2, 950), 'A PATH THAT RETURNS TO ITS OWN PAST', 40, GOLD, alpha=ap(t, t0 + 6.3))
        sub(im, t, t0 + 0.6, t1, "'closed timelike curves' · Gödel's solution describes a rotating universe, which ours is not · illustration")
    if ab > 0.004:
        dim_all(im, 0.74 * ab); text(im, (W / 2, 390), 'THE HARD PART', 60, CYAN, alpha=ab * ap(t, tb + 0.5))
        ptext(im, (W / 2, 560), 'GOING BACK', 210, WHITE, t, tb + 1.55, alpha=ab, maxw=1500)
        text(im, (W / 2, 730), 'PART 2 · THE PAST', 44, GOLD, BOLD, alpha=ab * ap(t, tb + 1.9), stroke=3)
    return im


# ------------------------------------------------------------------ 13. the wormhole
DYW = 190; B0, Z0 = 0.95, 2.35
PW = projector((0.0, -19.0, 5.2), (0, 0, -0.35), 44)
def zprof(r): return Z0 * (1 - math.exp(-(max(r, B0) - B0) / 1.05)) ** 0.5


def _worm_comp(dy=DYW):
    bg = dbg('bg_violet.jpg').convert('RGBA'); _comp_clip(bg, load('embed.png', 'RGBA'), 0, dy); return bg.convert('RGB')


def _wpt(M, p, dy=DYW): x, y = PW(p); return M((x, y + dy))


def sc_worm(t):
    t0 = st('worm'); t1 = nx('worm') + 0.3
    im, M, k = kb(sp('worm_comp', _worm_comp), t, t0 - 0.5, t1, 1.0, 1.04, (0.5, 0.52), (0.5, 0.56))
    A = _wpt(M, (0, 0, Z0 * 0.92)); B = _wpt(M, (0, 0, -Z0 * 0.92)); T = _wpt(M, (B0, 0, 0)); a = ap(t, t0 + 0.2, 0.5)
    s = ((t - t0) / 5.2) % 1.0; fa = min(1.0, s * 8, (1 - s) * 8) * a      # a traveller crossing through the throat
    if s < 0.5: r = lerp(7.6, B0, ease(s / 0.5)); th = math.radians(-112); p3 = (r * math.cos(th), r * math.sin(th), zprof(r))
    else: r = lerp(B0, 7.6, ease((s - 0.5) / 0.5)); th = math.radians(-66); p3 = (r * math.cos(th), r * math.sin(th), -zprof(r))
    p = _wpt(M, p3); glow(im, p[0], p[1], 30, GOLD, fa)
    pill(im, A[0] + 300, A[1] - 6, 'MOUTH A', 30, (20, 90, 130), WHITE, alpha=ap(t, t0 + 1.6)); line_a(im, [(A[0] + 215, A[1] - 6), (A[0] + 60, A[1] - 2)], CYAN, 3, ap(t, t0 + 1.6))
    pill(im, B[0] + 300, B[1] + 20, 'MOUTH B', 30, (110, 50, 150), WHITE, alpha=ap(t, t0 + 2.0)); line_a(im, [(B[0] + 215, B[1] + 20), (B[0] + 60, B[1] + 6)], PURPLE, 3, ap(t, t0 + 2.0))
    text(im, (T[0] + 190, T[1]), 'THE TUNNEL', 28, WHITE, BOLD, 'lm', alpha=ap(t, t0 + 2.6), stroke=3); line_a(im, [(T[0] + 180, T[1]), (T[0] + 16, T[1])], WHITE, 3, ap(t, t0 + 2.6))
    head(im, t, t0 - 0.3, t0 + 5.5, 'A WORMHOLE: A TUNNEL THROUGH SPACE AND TIME', 'THE MOST FAMOUS DESIGN', size=74)
    head(im, t, t0 + 5.6, t1, 'HOW A WORMHOLE COULD BECOME A TIME MACHINE', '1988 · KIP THORNE & COLLEAGUES', col=GOLD, size=74)
    sub(im, t, t0 + 0.6, t1, 'Morris, Thorne & Yurtsever, Physical Review Letters, 1988 · illustration: space drawn as a 2D sheet · wormholes are hypothetical')
    return im


# ------------------------------------------------------------------ 14. the recipe
def sc_recipe(t):
    t0 = st('recipe'); t1 = nx('recipe') + 0.3
    im, M, k = kb(dbg('bg_violet.jpg'), t, t0 - 0.5, t1, 1.08, 1.02, (0.5, 0.5), (0.48, 0.5))
    head(im, t, t0 - 0.3, t0 + 3.35, '1. SEND ONE MOUTH ON A FAST ROUND TRIP', 'THE RECIPE · THORNE & COLLEAGUES, 1988')
    head(im, t, t0 + 3.4, t0 + 5.55, '2. IT COMES HOME YOUNGER', 'THE RECIPE · THORNE & COLLEAGUES, 1988')
    head(im, t, t0 + 5.6, t1, '3. STEP INTO ONE, WALK OUT IN THE PAST', 'THE RECIPE · THORNE & COLLEAGUES, 1988', col=GOLD)
    m = scaled('mouth.png', 300); ax, ay = 460, 540; u = ramp(t, t0 + 0.6, t0 + 4.9); ue = ease(u)
    bx = 980 + 350 * ue + 480 * math.sin(math.pi * ue); by = 540; moving = 0 < u < 1; a = ap(t, t0 - 0.2, 0.5)
    if moving:
        v = 350 + 480 * math.pi * math.cos(math.pi * ue); sg = 1 if v >= 0 else -1; sp_ = min(1.0, abs(v) / 900) * math.sin(math.pi * u) ** 0.5
        for n in range(5): yy = by - 80 + n * 40; line_a(im, [(bx - sg * 150, yy), (bx - sg * (190 + 150 * sp_ + 30 * (n % 2)), yy)], WHITE, 4, 0.5 * sp_)
    paste_c(im, m, ax, ay, a); paste_c(im, m, bx, by, a)
    pill(im, ax, ay - 172, 'MOUTH A · STAYS HOME', 28, (20, 90, 130), WHITE, alpha=a); pill(im, bx, by - 172, 'MOUTH B · TRAVELS', 28, (110, 50, 150), WHITE, alpha=a)
    ya = 10 * ue; yb = 1 * ue
    card(im, (ax - 170, ay + 150, ax + 170, ay + 262), a, outline=CYAN, fill=0.86); text(im, (ax, ay + 180), "A's CLOCK", 22, CYAN, BOLD, stroke=0, alpha=a); text(im, (ax, ay + 224), f'{ya:.0f} YEARS', 44, WHITE, stroke=0, alpha=a)
    card(im, (bx - 170, by + 150, bx + 170, by + 262), a, outline=PURPLE, fill=0.86); text(im, (bx, by + 180), "B's CLOCK", 22, PURPLE, BOLD, stroke=0, alpha=a)
    text(im, (bx, by + 224), '1 YEAR' if u >= 1 else f'{yb:.1f} YEARS', 44, WHITE, stroke=0, alpha=a)
    pill(im, (ax + 1330) / 2, 400, 'NOW OUT OF SYNC', 36, (150, 110, 20), WHITE, alpha=ap(t, t0 + 5.7))
    s = ramp(t, t0 + 7.9, t0 + 9.0); s2 = ramp(t, t0 + 9.0, t0 + 10.0)
    if 0 < s < 1: x = lerp(bx + 380, bx, ease(s)); glow(im, x, by, 32, GOLD, min(1.0, s * 6, (1 - s) * 6)); text(im, (bx + 330, by - 60), 'STEP IN', 30, WHITE, BOLD, alpha=min(1.0, s * 6, (1 - s) * 4), stroke=3)
    if s >= 1 or s2 > 0:
        x = lerp(ax, ax - 300, ease(s2)); glow(im, x, ay, 32, GOLD, min(1.0, s2 * 6 + 0.01)); text(im, (ax - 250, ay - 60), 'WALK OUT', 30, WHITE, BOLD, alpha=min(1.0, s2 * 6), stroke=3)
    ptext(im, (W / 2, 912), 'YOU WALK OUT 9 YEARS IN THE PAST', 66, GOLD, t, t0 + 9.3, maxw=1500)
    sub(im, t, t0 + 0.6, t1, 'thought experiment · the clock readings are example numbers (10 − 1 = 9) · illustration')
    return im


# ------------------------------------------------------------------ 15. catch 1: negative energy
def sc_catch1(t):
    t0 = st('catch1'); t1 = nx('catch1') + 0.3
    im, M, k = kb(sp('worm_comp2', lambda: _worm_comp(200)), t, t0 - 0.5, t1, 1.0, 1.05, (0.5, 0.5), (0.5, 0.52)); dim_all(im, 0.22)
    c = _wpt(M, (0, 0, 0), 200); R_ = _wpt(M, (B0, 0, 0), 200); hw = R_[0] - c[0]; w = 8 * math.sin((t - t0) * 4)
    head(im, t, t0 - 0.3, t1, 'YOU NEED NEGATIVE ENERGY', 'CATCH 1', kpill=(196, 44, 44))
    a = ap(t, t0 + 0.8)
    for sg in (-1, 1): arrow(im, (c[0] + sg * (hw + 230 + w), c[1]), (c[0] + sg * (hw + 40 + w), c[1]), RED, 10, a, hd=30)
    card(im, (c[0] - hw - 700, c[1] - 36, c[0] - hw - 250, c[1] + 36), a, outline=RED, fill=0.88, radius=18); text(im, (c[0] - hw - 475, c[1]), 'GRAVITY PINCHES IT SHUT', 30, RED, BOLD, alpha=a, stroke=0)
    b = ap(t, t0 + 2.9)
    for sg in (-1, 1): arrow(im, (c[0] + sg * 14, c[1]), (c[0] + sg * (hw - 12 - w * 0.5), c[1]), PURPLE, 8, b, hd=20)
    card(im, (c[0] + hw + 250, c[1] - 36, c[0] + hw + 790, c[1] + 36), b, outline=PURPLE, fill=0.88, radius=18); text(im, (c[0] + hw + 520, c[1]), 'NEGATIVE ENERGY HOLDS IT OPEN', 30, PURPLE, BOLD, alpha=b, stroke=0)
    d = ap(t, t0 + 4.1); e = ap(t, t0 + 6.1)
    if d > 0.004:
        card(im, (70, 800, 900, 940), d, outline=GREEN, fill=0.88); check(im, 140, 870, 50, GREEN, d); text(im, (200, 870), 'QUANTUM PHYSICS ALLOWS IT', fit('QUANTUM PHYSICS ALLOWS IT', 40, 670), WHITE, anchor='lm', stroke=0, alpha=d)
    if e > 0.004:
        card(im, (1020, 800, 1850, 940), e, outline=RED, fill=0.88); cross(im, 1090, 870, 50, RED, e); text(im, (1150, 870), '…BUT SEEMS TO STRICTLY LIMIT IT', fit('…BUT SEEMS TO STRICTLY LIMIT IT', 40, 670), WHITE, anchor='lm', stroke=0, alpha=e)
    sub(im, t, t0 + 4.1, t1, "Ford & Roman: 'the same laws of physics that allow the existence of this negative energy also appear to limit its behavior' · illustration")
    return im


# ------------------------------------------------------------------ 16. catch 2: not before the machine was built
def _hatch():
    w, h = 760, 70; im = Image.new('RGBA', (w, h), (200, 50, 50, 70)); d = ImageDraw.Draw(im)
    for x in range(-h, w, 26): d.line((x, h, x + h, 0), fill=(255, 96, 96, 150), width=4)
    return im


def sc_catch2(t):
    t0 = st('catch2'); t1 = nx('catch2') + 0.3
    im, M, k = kb(dbg('bg_blue.jpg'), t, t0 - 0.5, t1, 1.10, 1.03, (0.45, 0.5), (0.5, 0.5))
    head(im, t, t0 - 0.3, t0 + 2.2, 'THE CATCH THAT CHANGES EVERYTHING', 'CATCH 2', kpill=(196, 44, 44))
    head(im, t, t0 + 2.25, t1, 'NO GOING BACK TO BEFORE THE MACHINE WAS BUILT', 'CATCH 2', kpill=(196, 44, 44), size=72)
    a = ap(t, t0 + 0.25, 0.5); y = 560; x0, x1, xm = 150, 1770, 910; a2 = ap(t, t0 + 2.3, 0.5)
    if a > 0.004:
        _comp_clip(im, fade(sp('hatch', _hatch), a2), x0, y - 35); rect_a(im, (xm, y - 35, x1, y + 35), (60, 200, 110), 0.30 * a2)
        arrow(im, (x0, y), (x1 + 24, y), WHITE, 5, a, hd=24); text(im, (x0, y + 80), 'PAST', 30, GREY, BOLD, 'lm', alpha=a, stroke=3); text(im, (x1, y + 80), 'FUTURE', 30, GREY, BOLD, 'rm', alpha=a, stroke=3)
        line_a(im, [(xm, y - 90), (xm, y + 70)], GOLD, 6, a); paste_c(im, scaled('mouth.png', 190), xm, y - 190, a)
        text(im, (xm, y - 318), 'THE FIRST TIME MACHINE IS SWITCHED ON', 30, GOLD, BOLD, alpha=a, stroke=3)
        text(im, ((x0 + xm) / 2, y - 70), 'OUT OF REACH', 38, RED, alpha=ap(t, t0 + 3.6)); text(im, ((xm + x1) / 2, y - 70), 'REACHABLE', 38, GREEN, alpha=ap(t, t0 + 3.0))
        s = ((t - t0 - 2.6) / 3.0) % 1.0
        if t > t0 + 2.6:
            if s < 0.75: q = ease(s / 0.75); px = lerp(1640, xm + 16, q); py = y - 150 * math.sin(math.pi * q) - 6; glow(im, px, py, 28, GOLD, a * min(1.0, s * 10))
            else: q = (s - 0.75) / 0.25; ring(im, xm, y, 14 + 60 * q, GOLD, 5, a * (1 - q)); glow(im, xm + 16 + 50 * q, y - 6, 28, GOLD, a * (1 - q))
    b = ap(t, t0 + 6.7)
    if b > 0.004: cross(im, 250, 700, 44, RED, b); text(im, (300, 700), 'SO, NO DINOSAURS', 44, WHITE, anchor='lm', alpha=b)
    text(im, (W / 2, 830), 'NEVER MET A TOURIST FROM THE FUTURE?', fit('NEVER MET A TOURIST FROM THE FUTURE?', 56, 1500), WHITE, alpha=ap(t, t0 + 8.3))
    ptext(im, (W / 2, 920), 'MAYBE NOBODY HAS BUILT THE FIRST MACHINE', 56, GOLD, t, t0 + 10.8, maxw=1500)
    sub(im, t, t0 + 2.4, t1, 'true for wormhole time machines (Morris, Thorne & Yurtsever; Davies; Sagan) · timeline: illustration')
    return im


# ------------------------------------------------------------------ 17. other designs
def _crop(name, w, h):
    src = load(name, 'RGB'); r = w / h; sw, sh = src.size; ch = int(sw / r); y0 = (sh - ch) // 2
    return src.crop((0, y0, sw, y0 + ch)).resize((w, h), Image.LANCZOS).convert('RGBA')


def sc_others(t):
    t0 = st('others'); t1 = nx('others') + 0.3
    im, M, k = kb(dbg('bg_deep.jpg'), t, t0 - 0.5, t1, 1.04, 1.10, (0.5, 0.45), (0.5, 0.5))
    head(im, t, t0 - 0.3, t1, 'OTHER DESIGNS ARE EVEN HARDER')
    T = [t0 + 1.95, t0 + 4.87, t0 + 8.2]; ends = [t0 + 4.87, t0 + 8.2, t1 + 9]; xs = [345, 960, 1575]; pw, ph = 548, 440; ytop = 232
    info = [('SPINNING CYLINDER', 'must be infinitely long', 'Tipler, 1974'), ('COSMIC STRINGS', 'never detected', 'Gott, 1991'), ('WARP DRIVE', 'faster than light: needs negative energy', 'Alcubierre, 1994')]
    for n in range(3):
        a = ap(t, T[n], 0.45)
        if a <= 0.004: continue
        x = xs[n]; act = T[n] <= t < ends[n]; box = (x - pw // 2, ytop, x + pw // 2, ytop + ph)
        if n == 0: paste_c(im, sp('p_cyl', lambda: _crop('cylinder.jpg', pw, ph)), x, ytop + ph / 2, a)
        elif n == 2: paste_c(im, sp('p_warp', lambda: _crop('warp.jpg', pw, ph)), x, ytop + ph / 2, a)
        else:
            paste_c(im, sp('p_str', lambda: load('wormhole.jpg', 'RGB').crop((1330, 250, 1330 + 872, 250 + 700)).resize((pw, ph), Image.LANCZOS).point(lambda v: int(v * 0.6)).convert('RGBA')), x, ytop + ph / 2, a); off = 70 * math.sin((t - t0) * 0.7)
            for sg in (-1, 1):
                p0 = (x + sg * (60 + off) - 70, ytop + 14); p1 = (x + sg * (60 + off) + 70, ytop + ph - 14)
                line_a(im, [p0, p1], GOLD, 26, 0.16 * a); line_a(im, [p0, p1], GOLD, 14, 0.30 * a); line_a(im, [p0, p1], (255, 244, 210), 5, a)
            card(im, (x - 190, ytop + 12, x + 190, ytop + 50), a, fill=0.80, radius=12); text(im, (x, ytop + 31), 'two strings passing each other', 22, GREY, SEMI, alpha=a, stroke=0)
        rect_a(im, box, None, a, radius=4, outline=GOLD if act else (80, 98, 150), owidth=5 if act else 3)
        text(im, (x, 716), info[n][0], 42, WHITE, alpha=a); text(im, (x, 772), info[n][1], fit(info[n][1], 32, pw, BOLD), ORANGE, BOLD, alpha=a, stroke=3); text(im, (x, 816), info[n][2], 24, GREY, SEMI, alpha=a, stroke=3)
    d = ap(t, t0 + 11.98); e = ap(t, t0 + 14.11)
    if d > 0.004:
        card(im, (1575 - 290, 848, 1575 + 290, 980), d, outline=GREEN, fill=0.9)
        text(im, (1575, 884), '2024 DESIGN: NO NEGATIVE ENERGY', fit('2024 DESIGN: NO NEGATIVE ENERGY', 30, 540), GREEN, stroke=0, alpha=d)
        text(im, (1575, 940), '…BUT SLOWER THAN LIGHT', fit('…BUT SLOWER THAN LIGHT', 34, 540), ORANGE, stroke=0, alpha=e)
    sub(im, t, t0 + 2.0, t1, 'illustrations · sources: Tipler 1974 · Gott 1991 · Alcubierre 1994 · Fuchs et al. 2024')
    return im


# ------------------------------------------------------------------ 18. chronology protection
def sc_hawking(t):
    t0 = st('hawking'); t1 = nx('hawking') + 0.3; ts = t0 + 7.13
    im, M, k = kb(load('wormhole.jpg'), t, t0 - 0.5, t1, 1.22, 1.34, (0.40, 0.53), (0.38, 0.53))
    j = J('wormhole'); c = M(j['centre']); rr = (j['rim'][0] - j['centre'][0]) * k; u = ramp(t, ts, ts + 1.5)
    if u > 0:
        v = eramp(t, ts + 0.55, ts + 1.15)
        if v > 0:
            im2, _, _ = kb(dbg('bg_violet.jpg'), t, t0 - 0.5, t1, 1.22, 1.34, (0.40, 0.53), (0.38, 0.53)); im = Image.blend(im, im2, v)
        g = min(1.0, u * 2.2) * (1 - eramp(t, ts + 0.9, ts + 1.5))
        if g > 0.004: glow(im, c[0], c[1], int(rr * (1.0 + 1.6 * u) / 8) * 8, (255, 226, 150), g, core=0.55)
        ring(im, c[0], c[1], rr * (1 + 3.4 * u * u), GOLD, 8, 1 - u)
        fl = math.exp(-((t - ts - 0.62) / 0.16) ** 2) * 0.6
        if fl > 0.01: rect_a(im, (0, 0, W, H), (255, 244, 214), fl)
    head(im, t, t0 - 0.3, t0 + 3.5, 'MAYBE THE UNIVERSE FORBIDS ALL OF THIS', 'STEPHEN HAWKING, 1992')
    head(im, t, t0 + 3.55, t1, 'CHRONOLOGY PROTECTION', 'STEPHEN HAWKING, 1992', col=GOLD, size=96)
    X = 1400
    pill(im, X, 270, 'A CONJECTURE · NOT PROVEN', 32, (30, 40, 80), WHITE, alpha=ap(t, t0 + 4.2))
    text(im, (X, 430), 'JUST AS A TIME MACHINE FORMS…', fit('JUST AS A TIME MACHINE FORMS…', 46, 900), WHITE, alpha=ap(t, t0 + 5.4))
    ptext(im, (X, 530), 'A SURGE OF ENERGY', 70, ORANGE, t, ts, maxw=900); ptext(im, (X, 620), 'DESTROYS IT', 70, ORANGE, t, ts + 0.9, maxw=900)
    sub(im, t, t0 + 0.6, t1, "Hawking, Physical Review D, 1992: 'It seems the back reaction would prevent closed timelike curves from appearing' · illustration")
    return im


# ------------------------------------------------------------------ 19. the party
def _invite():
    w, h = 840, 500; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); ink = (44, 34, 24)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 16, fill=(246, 238, 216, 255), outline=(150, 118, 56, 255), width=6); d.rounded_rectangle((18, 18, w - 19, h - 19), 8, outline=(150, 118, 56, 255), width=2)
    text(im, (w / 2, 78), 'YOU ARE INVITED TO', 30, ink, SEMI, stroke=0); text(im, (w / 2, 146), 'A RECEPTION FOR', 46, ink, BOLD, stroke=0)
    text(im, (w / 2, 236), 'TIME TRAVELERS', 92, (130, 30, 30), stroke=0); text(im, (w / 2, 336), 'Host: Professor Stephen Hawking', 34, ink, SEMI, stroke=0)
    text(im, (w / 2, 400), '28 June 2009 · University of Cambridge', 34, ink, BOLD, stroke=0)
    return im.rotate(4, resample=Image.BICUBIC, expand=True)


def _stamp():
    w, h = 640, 210; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((4, 4, w - 5, h - 5), 22, fill=(60, 8, 8, 150), outline=RED + (255,), width=8)
    text(im, (w / 2, 70), 'INVITATIONS SENT', 54, RED, stroke=0); text(im, (w / 2, 140), 'AFTER THE PARTY', 54, RED, stroke=0)
    return im.rotate(-6, resample=Image.BICUBIC, expand=True)


def sc_party(t):
    t0 = st('party'); t1 = nx('party') + 0.3
    im, M, k = kb(dbg('bg_warm.jpg'), t, t0 - 0.5, t1, 1.10, 1.04, (0.5, 0.5), (0.46, 0.5))
    head(im, t, t0 - 0.3, t1, 'HAWKING’S PARTY FOR TIME TRAVELERS', '28 JUNE 2009 · CAMBRIDGE')
    a = ap(t, t0 + 0.3, 0.5); paste_c(im, sp('invite', _invite), 540, 570 + (1 - a) * 30, a)
    text(im, (540, 880), 'illustration of the invitation (wording paraphrased)', 22, GREY, SEMI, alpha=a, stroke=3)
    b = ramp(t, t0 + 3.97, t0 + 4.3)
    if b > 0: s_ = sp('stamp', _stamp); z = 1 + 0.5 * (1 - ease(b)); paste_c(im, s_ if b >= 1 else s_.resize((int(s_.width * z), int(s_.height * z)), Image.BILINEAR), 1420, 400, min(1.0, b * 2))
    ptext(im, (1420, 660), 'GUESTS: 0', 160, GOLD, t, t0 + 6.4, maxw=760); text(im, (1420, 790), 'NOBODY CAME', 54, WHITE, alpha=ap(t, t0 + 6.7))
    sub(im, t, t0 + 0.6, t1, 'Hawking held the reception in 2009 and only publicised it afterward · sources: Atlas Obscura · Discover Magazine')
    return im


# ------------------------------------------------------------------ 20. paradoxes + the billiard ball
def _ball(im, x, y, r, col, a=1.0):
    disc(im, x, y, r, col, a); disc(im, x - r * 0.3, y - r * 0.3, r * 0.32, (255, 255, 255), a * 0.75)


def sc_paradox(t):
    t0 = st('paradox'); t1 = nx('paradox') + 0.3; tB = t0 + 6.04
    im, M, k = kb(dbg('bg_violet.jpg'), t, t0 - 0.5, t1, 1.02, 1.10, (0.52, 0.5), (0.5, 0.5))
    aA = 1 - ap(t, tB - 0.4, 0.35)
    if aA > 0.004:
        head(im, t, t0 - 0.3, tB - 0.1, 'THE GRANDFATHER PARADOX', 'AND PARADOXES?')
        cx, cy = 960, 560; nodes = [(cx, cy - 230, 'YOU TRAVEL BACK'), (cx + 520, cy, 'YOUR GRANDPARENTS NEVER MEET'), (cx, cy + 230, 'YOU ARE NEVER BORN'), (cx - 520, cy, 'SO NOBODY TRAVELS BACK')]
        for n, (x, y, s) in enumerate(nodes):
            q = ap(t, t0 + 0.7 + 0.65 * n, 0.35) * aA
            if q <= 0.004: continue
            card(im, (x - 250, y - 52, x + 250, y + 52), q, outline=CYAN if n != 3 else RED, fill=0.88); text(im, (x, y), s, fit(s, 32, 460), WHITE, stroke=0, alpha=q)
            x2, y2, _ = nodes[(n + 1) % 4]; mx, my = (x + x2) / 2, (y + y2) / 2
            arrow(im, (lerp(x, mx, 0.55), lerp(y, my, 0.55) + (30 if n in (0, 2) else 0) * 0), (lerp(mx, x2, 0.45), lerp(my, y2, 0.45)), GREY, 5, q, hd=20)
        text(im, (cx, cy), '?', 170, RED, alpha=ap(t, t0 + 3.0) * aA * (0.75 + 0.25 * math.sin(t * 5)))
        pill(im, W / 2, 925, 'THE MATH SUGGESTS THE UNIVERSE WOULDN’T LET YOU', 38, (24, 110, 64), WHITE, alpha=ap(t, t0 + 3.7) * aA)
    aB = ap(t, tB - 0.05, 0.4)
    if aB > 0.004:
        tG = t0 + 12.75
        head(im, t, tB - 0.1, tG - 0.05, 'A BILLIARD BALL SENT BACK TO HIT ITSELF', '1991 · ECHEVERRIA, KLINKHAMMER & THORNE', size=74)
        head(im, t, tG, t1, 'THE STORY STAYS CONSISTENT: NO PARADOX', '1991 · ECHEVERRIA, KLINKHAMMER & THORNE', col=GOLD, size=74)
        m1 = (1520, 650); m2 = (1080, 370); C = (780, 720); P0 = (150, 790); E = (1520, 618); C2 = (C[0] + 30, C[1] - 36); OUT = (520, 1010)
        paste_c(im, scaled('mouth.png', 270), m1[0], m1[1], aB); paste_c(im, scaled('mouth.png', 220), m2[0], m2[1], aB)
        text(im, (m1[0], m1[1] + 150), 'WORMHOLE: IN', 24, WHITE, BOLD, alpha=aB, stroke=3); text(im, (m2[0] + 190, m2[1] - 40), 'OUT, EARLIER IN TIME', 24, WHITE, BOLD, anchor='lm', alpha=aB, stroke=3)
        dashed(im, P0, C, GREY, 3, 0.55 * aB); dashed(im, C, (m1[0], 656), (110, 120, 150), 3, 0.45 * aB); dashed(im, m2, C2, GOLD, 3, 0.5 * aB)
        tau = (t - tB - 0.3) if t < tB + 6.5 else ((t - tB - 6.6) * 1.7) % 7.2; Tc = 3.2
        if tau < Tc:
            q = max(0.0, tau / Tc); _ball(im, lerp(P0[0], C[0], q), lerp(P0[1], C[1], q), 22, (235, 240, 255), aB)
            if tau > Tc - 1.3: q2 = (tau - (Tc - 1.3)) / 1.3; _ball(im, lerp(m2[0], C2[0], q2), lerp(m2[1], C2[1], q2), 22 * min(1.0, 0.3 + q2 * 3), GOLD, aB)
        else:
            q = min(1.0, (tau - Tc) / 2.3); line_a(im, [C, (lerp(C[0], E[0], q), lerp(C[1], E[1], q))], WHITE, 4, aB)
            if q < 1: _ball(im, lerp(C[0], E[0], q), lerp(C[1], E[1], q), 22 * (1.0 if q < 0.85 else max(0.2, (1 - q) / 0.15)), (235, 240, 255), aB)
            q3 = min(1.0, (tau - Tc) / 1.8)
            if q3 < 1: _ball(im, lerp(C2[0], OUT[0], q3), lerp(C2[1], OUT[1], q3), 22, GOLD, aB * (1 - q3))
            if tau - Tc < 0.4: ring(im, C[0] + 14, C[1] - 16, 20 + 80 * (tau - Tc) / 0.4, WHITE, 4, aB * (1 - (tau - Tc) / 0.4))
        text(im, (P0[0] + 40, P0[1] + 56), 'THE BALL', 26, WHITE, BOLD, anchor='lm', alpha=aB, stroke=3)
        text(im, ((m2[0] + C2[0]) / 2 - 30, (m2[1] + C2[1]) / 2 - 10), 'ITS OLDER SELF', 26, GOLD, BOLD, anchor='rm', alpha=aB * ap(t, tB + 2.3), stroke=3)
        g = ap(t, tG)
        if g > 0.004:
            text(im, (C[0] - 10, C[1] + 70), 'A GLANCING BLOW…', 34, GOLD, alpha=g); check(im, m1[0] + 190, m1[1] - 4, 44, GREEN, ap(t, tG + 1.5))
            text(im, (m1[0], m1[1] - 180), '…AND IT STILL GOES IN', 34, GREEN, alpha=ap(t, tG + 1.5))
        sub(im, t, tB + 0.5, t1, "consistent 'glancing blow' outcomes were found for a large class of shots: not a proof for every case · illustration")
    return im


# ------------------------------------------------------------------ 21. memories reset
def sc_memory(t):
    t0 = st('memory'); t1 = nx('memory') + 0.3
    im, M, k = kb(dbg('bg_violet.jpg'), t, t0 - 0.5, t1, 1.10, 1.03, (0.45, 0.5), (0.5, 0.5))
    head(im, t, t0 - 0.3, t1, 'ON A TRUE TIME LOOP, EVERYTHING RESETS', 'A RECENT STUDY GOES FURTHER')
    cx, cy, R = 560, 600, 240; a = ap(t, t0 - 0.1, 0.5); u = ramp(t, t0 + 0.5, t1 - 1.2)
    ring(im, cx, cy, R, GOLD, 9, a); text(im, (cx, cy - 20), 'TIME', 50, WHITE, alpha=a); text(im, (cx, cy + 40), 'LOOP', 50, WHITE, alpha=a)
    line_a(im, [(cx, cy - R - 22), (cx, cy - R + 22)], WHITE, 6, a); text(im, (cx, cy - R - 48), 'START = END', 28, GOLD, BOLD, alpha=a, stroke=3)
    ph = -math.pi / 2 + 2 * math.pi * u
    for n in range(8, -1, -1):
        p = (cx + R * math.cos(ph - n * 0.05), cy + R * math.sin(ph - n * 0.05))
        if n: disc(im, p[0], p[1], 9 - n * 0.8, WHITE, a * (0.5 - n * 0.05))
        else: glow(im, p[0], p[1], 34, WHITE, a)
    X = 1380; mfrac = math.sin(math.pi * u); card(im, (1000, 300, 1760, 560), a, outline=(80, 98, 150), fill=0.84)
    text(im, (X, 350), 'MEMORIES OF THE TRIP', 34, WHITE, BOLD, stroke=0, alpha=a)
    rect_a(im, (1050, 400, 1710, 460), (40, 50, 80), a, radius=14); rect_a(im, (1050, 400, 1050 + max(1, int(660 * mfrac)), 460), mix(CYAN, RED, u ** 3), a, radius=14)
    text(im, (X, 512), 'entropy has to return to where it started', 26, GREY, SEMI, stroke=0, alpha=a)
    ptext(im, (X, 690), 'INCLUDING YOUR MEMORIES', 64, GOLD, t, t0 + 5.1, maxw=780); ptext(im, (X, 800), 'ERASED', 110, RED, t, t0 + 5.9)
    sub(im, t, t0 + 0.6, t1, "L. Gavassino, 'Life on a closed timelike curve', Classical and Quantum Gravity · theory, for a ship on a closed loop · illustration")
    return im


# ------------------------------------------------------------------ 22. still open
def _open_bg():
    a = np.asarray(sp('godel_comp', _godel_comp)).astype(np.float32) * 0.42; return Image.fromarray(a.astype(np.uint8))


def sc_open2(t):
    t0 = st('open'); t1 = nx('open') + 0.3
    im, M, k = kb(sp('open_bg', _open_bg), t, t0 - 0.5, t1, 1.14, 1.04, (0.5, 0.5), (0.5, 0.5))
    head(im, t, t0 - 0.3, t1, 'PHYSICISTS ARE STILL ARGUING', '2026 · STILL AN OPEN QUESTION')
    a = ap(t, t0 + 2.1)
    if a > 0.004:
        card(im, (90, 240, 930, 700), a, outline=CYAN, fill=0.86); pill(im, 510, 296, 'OCTOBER 2026 · A NEW PAPER', 30, (20, 90, 130), WHITE, alpha=a)
        pill(im, 510, 366, 'PREPRINT · NOT YET PEER REVIEWED', 28, (170, 90, 20), WHITE, alpha=ap(t, t0 + 3.3))
        for n, s in enumerate(['CLAIMS TO PROVE: WHOLE FAMILIES', 'OF SOLUTIONS TO EINSTEIN’S', 'EQUATIONS CAN NEVER', 'CONTAIN A TIME LOOP']):
            text(im, (510, 450 + n * 58), s, fit(s, 42, 780), WHITE if n < 3 else GOLD, stroke=0, alpha=ap(t, t0 + 4.6 + n * 1.2))
    b = ap(t, t0 + 10.55)
    if b > 0.004:
        card(im, (990, 240, 1830, 700), b, outline=GOLD, fill=0.86); text(im, (1410, 330), 'BUT FOR OUR UNIVERSE?', 50, WHITE, stroke=0, alpha=b)
        ptext(im, (1410, 470), 'NOBODY HAS', 84, GOLD, t, t0 + 11.0, stroke=0); ptext(im, (1410, 570), 'PROVEN IT', 84, GOLD, t, t0 + 11.3, stroke=0)
    c = ap(t, t0 + 12.4)
    if c > 0.004:
        card(im, (90, 740, 1830, 980), c, outline=PURPLE, fill=0.88); text(im, (W / 2, 790), 'THAT WILL TAKE', 30, GREY, BOLD, stroke=0, alpha=c)
        text(im, (W / 2, 862), 'A THEORY OF QUANTUM GRAVITY', fit('A THEORY OF QUANTUM GRAVITY', 80, 1600), WHITE, stroke=0, alpha=c)
        text(im, (W / 2, 940), '…AND WE DON’T HAVE ONE YET', 44, ORANGE, stroke=0, alpha=ap(t, t0 + 14.97))
    sub(im, t, t0 + 2.2, t1, 'H. Zhang, arXiv preprint, October 2026: a no-go theorem for time loops in Kundt and Robinson–Trautman spacetimes (under stated conditions)')
    return im


# ------------------------------------------------------------------ 23. the verdict
def sc_verdict(t):
    v1 = st('v1'); v2 = st('v2'); t1 = nx('v2') + 0.3
    im, M, k = kb(load('wormhole.jpg'), t, v1 - 0.5, t1, 1.10, 1.22, (0.42, 0.52), (0.36, 0.52))
    dim_all(im, 0.56); text(im, (W / 2, 172), 'SO, IS TIME TRAVEL POSSIBLE?', fit('SO, IS TIME TRAVEL POSSIBLE?', 84, 1500), WHITE, alpha=ap(t, v1 - 0.2))
    a = ap(t, v1 + 1.75)
    if a > 0.004:
        card(im, (120, 260, 1800, 560), a, outline=GREEN, fill=0.86, ow=4); text(im, (190, 350), 'INTO THE FUTURE', 76, WHITE, anchor='lm', stroke=0, alpha=a)
        y_ = ap(t, v1 + 2.7, 0.2)
        if y_ > 0: check(im, 1100, 348, 76, GREEN, y_, 18); ptext(im, (1180, 350), 'YES', 110, GREEN, t, v1 + 2.7, anchor='lm', stroke=0)
        xx = 190
        for n, (s, tt) in enumerate([('PROVEN', v1 + 3.5), ('MEASURED', v1 + 4.4), ('RUNNING IN YOUR POCKET (GPS)', v1 + 5.2)]):
            q = ap(t, tt, 0.3); w_ = tw(s, 38) + 38 * 1.2; pill(im, xx, 478, s, 38, (22, 120, 62), WHITE, alpha=q, anchor='l'); xx += w_ + 26
    b = ap(t, v2 - 0.15)
    if b > 0.004:
        pk = ap(t, T_PAST, 0.3); card(im, (120, 600, 1800, 960), b, outline=GOLD, fill=0.86, ow=4); text(im, (190, 690), 'INTO THE PAST', 76, WHITE, anchor='lm', stroke=0, alpha=b)
        text(im, (1100, 690), '?', 120, GOLD, stroke=0, alpha=b * (1 - pk) * (0.75 + 0.25 * math.sin(t * 5))); ptext(im, (1010, 690), 'NOBODY KNOWS', 96, GOLD, t, T_PAST, anchor='lm', stroke=0, maxw=760)
        pill(im, 190, 800, 'NO KNOWN LAW FORBIDS IT', 36, (20, 90, 130), WHITE, alpha=ap(t, v2 + 1.0), anchor='l')
        pill(im, 190, 886, 'EVERY DESIGN NEEDS SOMETHING NO ONE HAS EVER FOUND', 36, (150, 80, 20), WHITE, alpha=ap(t, v2 + 2.9), anchor='l')
    return im


# ------------------------------------------------------------------ 24-26. share, comment, outro
def sc_share(t):
    t0 = st('share'); t1 = nx('share') + 0.3
    im, M, k = kb(dbg('bg_blue.jpg'), t, t0 - 0.5, t1, 1.04, 1.10, (0.5, 0.5), (0.5, 0.5))
    paste_c(im, earth(150), 960, 800, ap(t, t0 - 0.1)); clock(im, 1210, 800, 70, (t - t0) / 6.0, GOLD, ap(t, t0 + 3.2)); clock(im, 710, 800, 70, (t - t0) / 6.0, GOLD, ap(t, t0 + 3.2))
    text(im, (W / 2, 250), 'SEND THIS TO SOMEONE WHO SAYS', 58, WHITE, alpha=ap(t, t0 - 0.1)); ptext(im, (W / 2, 370), 'TIME TRAVEL IS IMPOSSIBLE', 110, GOLD, t, t0 + 1.2, maxw=1700)
    ptext(im, (W / 2, 540), 'THEY’RE DOING IT RIGHT NOW', 84, CYAN, t, t0 + 3.35, maxw=1700)
    text(im, (W / 2, 990), 'one second per second, into the future', 30, GREY, SEMI, alpha=ap(t, t0 + 3.8), stroke=3)
    return im


def sc_comment(t):
    t0 = st('comment'); t1 = nx('comment') + 0.3
    im, M, k = kb(dbg('bg_blue.jpg'), t, t0 - 0.5, t1, 1.10, 1.16, (0.5, 0.5), (0.5, 0.5))
    text(im, (W / 2, 250), 'IF YOU COULD ONLY GO ONE WAY…', fit('IF YOU COULD ONLY GO ONE WAY…', 84, 1700), WHITE, alpha=ap(t, t0 - 0.1))
    a = ap(t, t0 + 1.6, 0.3); b = ap(t, t0 + 2.15, 0.3)
    card(im, (200, 400, 900, 700), a, outline=GREEN, fill=0.86, ow=6); text(im, (550, 550), 'FUTURE', 130, GREEN, stroke=0, alpha=a)
    card(im, (1020, 400, 1720, 700), b, outline=PURPLE, fill=0.86, ow=6); text(im, (1370, 550), 'PAST', 130, PURPLE, stroke=0, alpha=b)
    text(im, (960, 550), 'OR', 54, WHITE, alpha=b); ptext(im, (W / 2, 850), 'COMMENT ONE WORD', 96, GOLD, t, t0 + 2.6, maxw=1500)
    return im


def sc_outro(t):
    t0 = st('outro'); im, M, k = kb(load('wormhole.jpg'), t, t0 - 0.5, TOTAL, 1.06, 1.14, (0.5, 0.5), (0.48, 0.5))
    dim_all(im, 0.50); text(im, (W / 2, 260), 'OH, AND YOU JUST TRAVELED', 62, WHITE, alpha=ap(t, t0 - 0.1))
    sec = int(min(t, TOTAL)); card(im, (560, 360, 1360, 640), ap(t, t0 + 0.2), outline=GOLD, fill=0.88, ow=5)
    text(im, (W / 2, 500), f'{sec // 60}:{sec % 60:02d}', 210, GOLD, stroke=0, alpha=ap(t, t0 + 0.2)); text(im, (W / 2, 720), 'INTO THE FUTURE', 84, WHITE, alpha=ap(t, t0 + 2.0))
    ptext(im, (W / 2, 850), 'THE SLOW WAY', 96, CYAN, t, t0 + 3.4, maxw=1500); text(im, (W / 2, 970), 'EXPLORER MAN', 34, GREY, BOLD, alpha=ap(t, t0 + 3.9), stroke=3)
    return im
