"""Scenes, part A (hook -> stakes) and shared helpers. Every number drawn here comes from ../facts.md / ../compute_output.txt;
the curves are computed data (zeta_data.py: zeros, Riemann's formula; a prime sieve below)."""
from base import *
import json as _json
DATA = '/tmp/em_work/data'
FLYJ = '/tmp/em_work/flyjpg'
NOTE_Y = 972                      # small source / "what is this" notes sit here; the status strip (HUD) lives below y = 1000

# ------------------------------------------------------------------ timing inside a line (align.py: silent gaps matched to punctuation)
_AL = _json.load(open(os.path.join(HERE, 'align.json'))); _atc = {}
def at(key, phrase, lead=0.0):
    """Time at which `phrase` starts in line `key`."""
    if (key, phrase) not in _atc:
        s = L(key)['say']; i = s.index(phrase); an = _AL[key]
        _atc[(key, phrase)] = st(key) + float(np.interp(i, [c for c, _ in an], [x for _, x in an]))
    return _atc[(key, phrase)] - lead

def pop(t, t0, d=0.28): return ease(ramp(t, t0, t0 + d))
def bump(t, t0, d=0.5): return math.sin(math.pi * ramp(t, t0, t0 + d))
def hold(t, t0, t1, fi=0.25, fo=0.25): return min(ease(ramp(t, t0, t0 + fi)), 1 - ease(ramp(t, t1 - fo, t1)))

# ------------------------------------------------------------------ drawing helpers
def bg(name, t, t0=0.0, dark=0.0):
    im = kenburns(name + '.jpg', t, t0, t0 + 30, 1.04, 1.16, 0.48, 0.5, 0.53, 0.52)
    if dark > 0: im = Image.blend(im, Image.new('RGBA', (W, H), (2, 3, 10, 255)), dark)
    return im

def panel(im, box, alpha=1.0, fill=(8, 12, 30), fa=0.82, outline=(90, 120, 190), radius=26, ow=2):
    if alpha <= 0.004: return
    rect_a(im, box, fill, fa * alpha, radius=radius); rect_a(im, box, None, 0.7 * alpha, radius=radius, outline=outline, owidth=ow)

def check(im, cx, cy, s, col=GREEN, alpha=1.0, width=None, prog=1.0):
    if alpha <= 0.004 or prog <= 0.01: return
    width = width or max(4, int(s * 0.2)); pts = [(cx - s * 0.5, cy + s * 0.02), (cx - s * 0.15, cy + s * 0.38), (cx + s * 0.55, cy - s * 0.42)]
    if prog < 0.999:
        a, b, c = pts
        if prog <= 0.4: u = prog / 0.4; pts = [a, (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)]
        else: u = (prog - 0.4) / 0.6; pts = [a, b, (b[0] + (c[0] - b[0]) * u, b[1] + (c[1] - b[1]) * u)]
    line_a(im, pts, INK, width + 8, alpha); line_a(im, pts, col, width, alpha)

def cross(im, cx, cy, s, col=RED, alpha=1.0, width=None):
    if alpha <= 0.004: return
    width = width or max(4, int(s * 0.2))
    for p in ([(cx - s * .45, cy - s * .45), (cx + s * .45, cy + s * .45)], [(cx - s * .45, cy + s * .45), (cx + s * .45, cy - s * .45)]):
        line_a(im, p, INK, width + 8, alpha); line_a(im, p, col, width, alpha)

def small(im, cx, y, s, size=30, col=GREY, alpha=1.0, anchor='mm', font=SEMI):
    text(im, (cx, y), s, size, col, font, anchor, stroke=max(3, size // 9), alpha=alpha)

def quote_card(im, t, t0, t1, lines, who, y=470, size=64, col=WHITE, w=1500, hl=None, step=0.22):
    a = hold(t, t0, t1, 0.3, 0.3)
    if a <= 0.004: return
    lh = size * 1.24; h = int(len(lines) * lh + 170); box = (W / 2 - w / 2, y - h / 2, W / 2 + w / 2, y + h / 2)
    panel(im, box, a, fill=(10, 14, 34), fa=0.93, outline=GOLD, ow=3)
    text(im, (box[0] + 64, box[1] + 72), '\u201c', 170, GOLD, BLACK, 'mm', stroke=0, alpha=a * 0.9)
    y0 = y - (len(lines) - 1) * lh / 2 - 26
    for i, s in enumerate(lines):
        c = (hl[i] if hl and hl[i] else col)
        text(im, (W / 2, y0 + i * lh), s, size, c, BLACK, 'mm', stroke=0, alpha=a * pop(t, t0 + 0.12 + step * i, 0.3))
    text(im, (W / 2, box[3] - 46), who, 30, GOLD, BOLD, 'mm', stroke=0, alpha=a)

def polyline(im, xs, ys, col, width=4, alpha=1.0):
    pts = list(zip([float(v) for v in xs], [float(v) for v in ys]))
    if len(pts) >= 2: line_a(im, pts, col, width, alpha)

def stairs(edges, vals):
    """Step-function vertices: vals[i] holds from edges[i] to edges[i + 1] (len(edges) = len(vals) + 1)."""
    return np.repeat(edges, 2)[1:-1], np.repeat(vals, 2)

# ------------------------------------------------------------------ data (all computed here or in zeta_data.py)
def _primes_upto(n):
    s = np.ones(n + 1, bool); s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]: s[i * i::i] = False
    return np.nonzero(s)[0]
PR = _primes_upto(1_000_000); PISET = set(PR[:200].tolist())
def pi_of(x): return int(np.searchsorted(PR, x, side='right'))
_g = np.exp(np.linspace(math.log(2.0), math.log(1e6), 6000)); _g[0] = 2.0; _g[-1] = 1e6
_li = 1.04516378 + np.concatenate([[0], np.cumsum((1 / np.log(_g[1:]) + 1 / np.log(_g[:-1])) / 2 * np.diff(_g))])      # li(x) = li(2) + integral_2^x dt / ln t
def li(x): return np.interp(x, _g, _li)
assert pi_of(1e6) == 78498 and abs(li(1e6) - 78627.5) < 0.6 and pi_of(100) == 25 and pi_of(1000) == 168
assert 1013 in PISET and 2 * 1013 == 2026 and 2 * 2 * 3 == 12 and 5 * 7 == 35
assert [p for p in range(96, 131) if p in PISET] == [97, 101, 103, 107, 109, 113, 127]
with np.load(f'{DATA}/explicit.npz') as _z: EX = {k: np.array(_z[k]) for k in _z.files}      # read fully into memory (safe with forked workers)
ZEROS = np.load(f'{DATA}/zeros.npy')
EXC = np.cumsum(EX['rows'].astype(np.float64), axis=0)                       # running sum of the zero terms
def explicit(k): return EX['base'] + EX['corr'] + (EXC[k - 1] if k > 0 else 0.0)

# ================================================================== scenes
def hero_frame(t, t0, t1, z0=1.0, z1=1.1, cx0=0.5, cy0=0.5, cx1=0.52, cy1=0.48):
    return kenburns('hero.jpg', t, t0, t1, z0, z1, cx0, cy0, cx1, cy1)

def sc_hook(t):
    im = hero_frame(t, 0, 28, 1.0, 1.14, 0.5, 0.5, 0.55, 0.47)
    im.alpha_composite(scrim(600, True, 225)); im.alpha_composite(scrim(260, False, 170), (0, H - 260))
    pill(im, 70, 78, 'THE RIEMANN HYPOTHESIS', 40, (200, 40, 40), WHITE, anchor='l')
    text(im, (70, 196), 'A PROOF', 132, WHITE, BLACK, 'lm', stroke=14)
    b17 = bump(t, at('hook', 'seventeen million') + 0.05, 0.6); bnh = bump(t, at('hook2', 'No human') + 0.05, 0.6)      # each headline line pulses once as it is spoken
    text(im, (70, 340), '17,374,215 LINES LONG', 112 * (1 + 0.05 * b17), tuple(int(lerp(c, 255, 0.6 * b17)) for c in GOLD), BLACK, 'lm', stroke=12)
    text(im, (70, 468), 'NO HUMAN HAS READ IT ALL', 80 * (1 + 0.05 * bnh), WHITE, BLACK, 'lm', stroke=10)
    tn = at('hook', 'Then, in November') - 0.1
    a = hold(t, at('hook', 'For one hundred') + 0.2, tn + 0.3, 0.3, 0.3)                  # 167 years
    if a > 0:
        panel(im, (1210, 610, 1850, 810), a)
        text(im, (1530, 672), '1859 \u2192 2026', 62, WHITE, BLACK, alpha=a, stroke=0)
        text(im, (1530, 752), '167 YEARS, NO PROOF', 40, GOLD, BLACK, alpha=a, stroke=0)
    a = hold(t, tn + 0.1, st('hook2') - 0.25, 0.3, 0.35)                                   # the announcement
    if a > 0:
        panel(im, (1170, 610, 1850, 810), a)
        text(im, (1510, 672), 'NOVEMBER 20, 2026', 60, WHITE, BLACK, alpha=a, stroke=0)
        text(im, (1510, 752), 'A PROOF IS ANNOUNCED', 40, GOLD, BLACK, alpha=a, stroke=0)
    b = pop(t, st('hook2') + 0.05)
    if b > 0:
        panel(im, (1030, 600, 1860, 830), b)
        check(im, 1100, 670, 54, GREEN, b, prog=ramp(t, st('hook2') + 0.2, st('hook2') + 0.6))
        text(im, (1160, 670), 'CHECKED BY COMPUTERS', 46, GREEN, BLACK, 'lm', alpha=b, stroke=0)
        c = pop(t, at('hook2', 'No human') + 0.1); cross(im, 1100, 764, 46, RED, c)
        text(im, (1160, 764), 'READ IN FULL BY A HUMAN', 46, RED, BLACK, 'lm', alpha=c, stroke=0)
    small(im, 70, H - 50, '3D picture: the real zeta function (height = its size, compressed scale). Gold posts mark its zeros.', 27, GREY, 1.0, 'lm')
    return im

def sc_tease(t):
    im = hero_frame(t, 0, 28, 1.0, 1.14, 0.5, 0.5, 0.55, 0.47); im = Image.blend(im, Image.new('RGBA', (W, H), (2, 3, 10, 255)), 0.66)
    qs = [('IS IT FINALLY SOLVED?', 'So, is the', WHITE), ('WHAT DID CLAUDE ACTUALLY DO?', 'What did the AI', CYAN), ('WHO GETS THE $1,000,000?', 'And who gets', GOLD)]
    for i, (q, ph, col) in enumerate(qs):
        a = pop(t, at('tease', ph) - 0.1); y = 270 + i * 160
        if a > 0:
            panel(im, (290, y - 62, 1630, y + 62), a)
            disc(im, 372, y, 40, col, a); text(im, (372, y), f'{i + 1}', 50, INK, BLACK, 'mm', alpha=a, stroke=0)
            text(im, (450, y), q, 64, col, BLACK, 'lm', alpha=a, stroke=0)
    b = pop(t, at('tease', 'First, here') - 0.05)
    pill(im, W / 2, 800, 'FIRST: WHAT IT SAYS, IN PLAIN ENGLISH', 52, (30, 110, 220), WHITE, b)
    return im

# ---- primes
GX0, GY0, CELL = 150, 285, 124
def _cell(n): i = n - 1; return GX0 + (i % 10) * CELL, GY0 + (i // 10) * CELL
def sc_primes(t):
    im = bg('bg_blue', t, st('primes'), 0.35)
    text(im, (W / 2, 104), 'PRIME NUMBERS', 84, WHITE, BLACK, stroke=10)
    small(im, W / 2, 180, 'divisible only by 1 and themselves', 36, GREY)
    t2 = at('primes', 'Two,'); t11 = at('primes', 'eleven.'); tw_ = {2: t2, 3: t2 + (t11 - t2) * 0.25, 5: t2 + (t11 - t2) * 0.5, 7: t2 + (t11 - t2) * 0.75, 11: t11}
    tb = at('primes', 'Every other')
    for n in range(1, 51):
        x, y = _cell(n); lit = 0.0
        if n in PISET: lit = pop(t, tw_[n], 0.2) if n <= 11 else pop(t, tb - 0.25 + 0.012 * n, 0.25)
        colr = tuple(int(lerp(a, b, lit)) for a, b in zip((84, 98, 134), GOLD))
        rect_a(im, (x - 52, y - 52, x + 52, y + 52), (44, 34, 6) if lit > 0.5 else (14, 20, 44), 0.88, radius=16, outline=colr, owidth=4 if lit > 0.5 else 2)
        text(im, (x, y), str(n), 50 + 8 * lit, colr, BLACK, stroke=0)
    ex = [('12 = 2 \u00d7 2 \u00d7 3', 0.5), ('35 = 5 \u00d7 7', 1.2), ('2026 = 2 \u00d7 1013', 1.9)]
    for i, (s, d) in enumerate(ex):                                     # every whole number is built from primes
        a = pop(t, tb + d)
        if a > 0:
            y = 330 + i * 160; panel(im, (1400, y - 56, 1880, y + 56), a, outline=GOLD); text(im, (1640, y), s, 44, GOLD, BLACK, alpha=a, stroke=0)
    a = pop(t, tb + 0.3); small(im, 1640, 232, 'built from primes:', 34, WHITE, a)
    c = pop(t, at('primes', "They're the atoms"))
    pill(im, W / 2, 905, 'THE ATOMS OF ARITHMETIC', 52, (150, 100, 10), WHITE, c)
    return im

def sc_random(t):
    im = bg('bg_blue', t, st('primes'), 0.42)
    text(im, (W / 2, 120), 'BUT: NO OBVIOUS PATTERN', 84, WHITE, BLACK, stroke=10)
    x0, x1, y = 120, 1800, 540; n0, n1 = 95, 131
    def X(n): return x0 + (n - n0) / (n1 - n0) * (x1 - x0)
    line_a(im, [(x0 - 20, y), (x1 + 20, y)], (150, 165, 200), 5)
    for n in range(n0 + 1, n1):
        isp = n in PISET; h = 46 if isp else 16
        line_a(im, [(X(n), y - h), (X(n), y + h)], GOLD if isp else (110, 124, 160), 8 if isp else 3)
        if isp: disc(im, X(n), y, 14, GOLD); text(im, (X(n), y - 84), str(n), 44, GOLD, BLACK, stroke=6)
        elif n % 5 == 0: small(im, X(n), y + 92, str(n), 24, DIM)
    a = pop(t, at('random', 'Two close') - 0.1)
    if a > 0:
        for p in ((101, 103), (107, 109)): rect_a(im, (X(p[0]) - 36, y - 128, X(p[1]) + 36, y + 62), None, a, radius=18, outline=CYAN, owidth=5)
        text(im, (X(105), y + 150), 'TWO CLOSE TOGETHER', 40, CYAN, BLACK, alpha=a, stroke=6)
    b = pop(t, at('random', 'then a long'))
    if b > 0:
        line_a(im, [(X(113) + 22, y - 150), (X(113) + 22, y - 176), (X(127) - 22, y - 176), (X(127) - 22, y - 150)], RED, 6, b)
        text(im, (X(120), y - 228), 'THEN A LONG GAP: 13 NUMBERS, NO PRIMES', 44, RED, BLACK, alpha=b, stroke=6)
    c = pop(t, at('random', "There's no simple"))
    if c > 0:
        panel(im, (430, 790, 1490, 920), c); text(im, (W / 2, 855), 'THE NEXT PRIME = ?   no simple formula', 50, WHITE, BLACK, alpha=c, stroke=0)
    small(im, W / 2, NOTE_Y, 'the primes between 95 and 131, on a true number line', 27, GREY)
    return im

# ---- Gauss: the exact staircase against the smooth curve, zooming out to one million
PX0, PX1, PY0, PY1 = 230, 1690, 890, 290
def _sig2(x):
    e = 10 ** (math.floor(math.log10(x)) - 1); return int(round(x / e) * e)
def sc_gauss(t):
    im = bg('bg_deep', t, st('gauss'), 0.3)
    tz0 = st('gauss') + 0.2; tz1 = at('gauss', 'Below one million') + 1.0
    u = eramp(t, tz0, tz1); xmax = 10 ** lerp(2.0, 6.0, u); done = u >= 0.9999; ymax = max(pi_of(xmax), float(li(xmax))) * 1.08
    def X(x): return PX0 + np.asarray(x) / xmax * (PX1 - PX0)
    def Y(v): return PY0 + np.asarray(v) / ymax * (PY1 - PY0)
    line_a(im, [(PX0, PY1 - 30), (PX0, PY0), (PX1 + 30, PY0)], (160, 175, 210), 4)
    a = pop(t, at('gauss', 'As a teenager') + 0.4, 0.6); xs = np.linspace(2, xmax, 400)
    polyline(im, X(xs), Y(li(xs)), CYAN, 9, a * 0.9)
    if xmax <= 4000:
        ps = PR[PR <= xmax]; sx, sy = stairs(np.concatenate([[0], ps, [xmax]]).astype(float), np.arange(0, len(ps) + 1).astype(float)); polyline(im, X(sx), Y(sy), WHITE, 5)
    else:
        xs2 = np.linspace(2, xmax, 1400); polyline(im, X(xs2), Y(np.searchsorted(PR, xs2, side='right')), WHITE, 4)
    text(im, (W / 2, 104), 'STEP BACK: THE CHAOS SMOOTHS OUT', 72, WHITE, BLACK, stroke=9)
    xm = 1_000_000 if done else _sig2(xmax)
    small(im, PX1 + 30, PY0 + 42, f'numbers up to {xm:,}', 32, WHITE, 1.0, 'rm')
    text(im, (PX0 + 24, PY1 - 40), 'PRIMES SO FAR', 32, WHITE, BOLD, 'lm', stroke=5)
    np_ = pi_of(1e6 if done else xmax); text(im, (PX1 + 24, float(Y(np_)) - 6), f'{np_:,}', 46, WHITE, BLACK, 'lm', stroke=6)
    pill(im, 300, 410, 'white: the exact count (a staircase)', 30, (60, 66, 90), WHITE, 1.0, anchor='l'); pill(im, 300, 474, "blue: a smooth curve built on Gauss's idea", 30, (16, 90, 130), WHITE, a, anchor='l')
    g = hold(t, at('gauss', 'As a teenager'), at('gauss', 'Below one million') - 0.1, 0.3, 0.3)
    if g > 0:
        panel(im, (1120, 640, 1700, 810), g); text(im, (1410, 694), 'GAUSS, AGE 15 OR 16:', 42, GOLD, BLACK, alpha=g, stroke=0)
        text(im, (1410, 756), 'primes thin out at a steady rate', 32, WHITE, BOLD, alpha=g, stroke=0)
    b = pop(t, at('gauss', 'Below one million') + 1.0)
    if b > 0:
        panel(im, (1080, 600, 1870, 880), b, fa=0.93)
        text(im, (1120, 644), 'PRIMES BELOW 1,000,000', 32, GREY, BOLD, 'lm', alpha=b, stroke=0)
        text(im, (1120, 708), '78,498', 84, WHITE, BLACK, 'lm', alpha=b, stroke=0); text(im, (1470, 716), 'exact', 36, GREY, BOLD, 'lm', alpha=b, stroke=0)
        c = pop(t, at('gauss', 'A smooth curve') + 0.5)
        text(im, (1120, 790), '\u2248 78,628', 66, CYAN, BLACK, 'lm', alpha=c, stroke=0); text(im, (1470, 796), 'the smooth curve', 34, CYAN, BOLD, 'lm', alpha=c, stroke=0)
        d = pop(t, at('gauss', 'to within'))
        text(im, (1120, 850), 'OFF BY ABOUT 130  (0.17%)', 38, GOLD, BLACK, 'lm', alpha=d, stroke=0)
    small(im, W / 2, NOTE_Y, 'exact counts from a prime sieve; the smooth curve is the logarithmic integral li(x). Both computed, drawn to scale.', 27, GREY)
    return im

# ---- Riemann
def _sup(im, x, y, base_, sup, size, col, alpha=1.0):
    text(im, (x, y), base_, size, col, BLACK, 'lm', stroke=0, alpha=alpha); w = tw(base_, size)
    if sup: text(im, (x + w + 2, y - size * 0.36), sup, size * 0.55, col, BLACK, 'lm', stroke=0, alpha=alpha); w += tw(sup, size * 0.55) + 4
    return x + w

def _efactor(im, x, y, p, alpha, S=50):
    """One factor of Euler's product, 1 / (1 - p^(-s)), as a stacked fraction (the prime in gold). Returns the x where it ends."""
    w1 = tw('1 \u2212 ', S); w2 = tw(str(p), S); wd = w1 + w2 + 3 + tw('\u2212s', S * 0.6)
    text(im, (x + wd / 2, y - 38), '1', S, WHITE, BLACK, 'mm', stroke=0, alpha=alpha); line_a(im, [(x - 4, y), (x + wd + 4, y)], WHITE, 4, alpha)
    text(im, (x, y + 40), '1 \u2212 ', S, WHITE, BLACK, 'lm', stroke=0, alpha=alpha); text(im, (x + w1, y + 40), str(p), S, GOLD, BLACK, 'lm', stroke=0, alpha=alpha)
    text(im, (x + w1 + w2 + 3, y + 40 - S * 0.36), '\u2212s', S * 0.6, WHITE, BLACK, 'lm', stroke=0, alpha=alpha)
    return x + wd

def sc_riemann(t):
    im = bg('bg_violet', t, st('riemann'), 0.38)
    a = pop(t, st('riemann') + 0.05)
    text(im, (W / 2, 140), '1859', 150, GOLD, BLACK, stroke=14, alpha=a)
    text(im, (W / 2, 280), 'BERNHARD RIEMANN', 84, WHITE, BLACK, stroke=10, alpha=a)
    small(im, W / 2, 362, 'one short paper: \u201cOn the Number of Primes Less Than a Given Magnitude\u201d', 34, GREY, pop(t, at('riemann', 'In one short paper')))
    tb = at('riemann', 'he tied the primes') - 0.75; b = pop(t, tb)          # the whole card is up by 1:10 so that the product line can be read (step C, fact-check fix 5)
    if b > 0:
        panel(im, (180, 440, 1740, 900), b, fa=0.9)
        text(im, (240, 500), 'THE ZETA FUNCTION', 42, CYAN, BLACK, 'lm', alpha=b, stroke=0)
        x = 240; y = 608; S_ = 84
        x = _sup(im, x, y, '\u03b6(s) = 1 + ', None, S_, WHITE, b)
        for n in (2, 3, 4, 5):
            text(im, (x + 46, y - 40), '1', 56, WHITE, BLACK, 'mm', stroke=0, alpha=b); line_a(im, [(x + 4, y), (x + 92, y)], WHITE, 5, b)
            _sup(im, x + 16, y + 46, str(n), 's', 56, WHITE, b); x += 104
            x = _sup(im, x, y, ' + ', None, S_, WHITE, b)
        _sup(im, x, y, '\u2026', None, S_, WHITE, b)
        c = pop(t, tb + 0.12)                                                # Euler's product: zeta(s) = product over all primes p of 1 / (1 - p^(-s))
        text(im, (240, 722), 'the same thing, as a product with one factor for every prime:', 36, GREY, BOLD, 'lm', alpha=c, stroke=0)
        x = 244; y = 806
        for p in (2, 3, 5, 7):
            x = _efactor(im, x, y, p, c); text(im, (x + 40, y), '\u00d7', 42, WHITE, BLACK, 'mm', alpha=c, stroke=0); x += 80
        text(im, (x - 6, y), '\u2026', 46, WHITE, BLACK, 'lm', alpha=c, stroke=0)
        small(im, x + 96, y, '(Euler\u2019s product)', 34, GREY, c, 'lm')
    return im

# ---- the landscape (Blender fly-over, 510 frames)
_TR = None
def fly_frame(i):
    return Image.open(f'{FLYJ}/f_{int(round(min(max(i, 0), 509))):04d}.jpg').convert('RGBA')
def fly_track(i):
    global _TR
    if _TR is None: _TR = _json.load(open(os.path.join(HERE, 'assets', 'fly_track.json')))
    return _TR[str(int(round(min(max(i, 0), 509))))]

KYB, NFLY = 0.42, 510                                            # same numbers as bl_zeta.py
def fly_cam(f):
    u = f / (NFLY - 1); e = u * u * (3 - 2 * u); tt = 1.0 + 26.0 * (0.25 * u + 0.75 * e)
    return np.array([3.0 - 0.9 * e, tt * KYB, 2.4 - 0.5 * e]), np.array([0.4, (tt + 19.0) * KYB, 0.1]), 26.0
def fly_proj(f, P):
    """Screen position (pixels) and depth of the scene point P in fly-over frame f."""
    Lc, Tc, lens = fly_cam(int(round(min(max(f, 0), 509)))); d = Tc - Lc; d /= np.linalg.norm(d); r = np.cross(d, [0, 0, 1.0]); r /= np.linalg.norm(r); up = np.cross(r, d)
    v = np.asarray(P, float) - Lc; z = float(v @ d); k = lens / 36.0
    if z <= 0.05: return 0.0, 0.0, -1.0
    return (0.5 + float(v @ r) / z * k) * W, (1 - (0.5 + float(v @ up) / z * k * (W / H))) * H, z

def _zero_labels(im, f, alpha=1.0, zl=0.95, nmax=4):
    placed = []
    for k in range(13):
        px, py, z = fly_proj(f, (0.5, ZEROS[k] * KYB, zl))
        if z < 1.6 or z > 17 or not (60 < px < W - 260) or not (210 < py < 900): continue
        if any(abs(py - q) < 46 for q in placed): break                         # farther zeros crowd together: stop labelling there
        a = alpha * ramp(z, 1.6, 2.6) * (1 - ramp(z, 13, 17))
        pill(im, px + 16, py, f'ZERO {k + 1}', 30, (150, 100, 10), WHITE, a, anchor='l'); placed.append(py)
        if len(placed) >= nmax: break

def land_f(t): return (t - (st('land') - 0.3)) * 30
LAND_END = (nx('land') - (st('land') - 0.3)) * 30 + 4          # fly-over frame reached when the scene hands over to the formula
def hyp_f(t):
    s = (t - (st('hyp') - 0.3)) * 30; n = 509 - LAND_END; k = n - 36
    return LAND_END + (s if s < k else k + 36 * (1 - math.exp(-(s - k) / 36)))

def sc_land(t):
    f = land_f(t); im = fly_frame(f)
    im.alpha_composite(scrim(300, True, 200)); im.alpha_composite(scrim(200, False, 170), (0, H - 200))
    text(im, (70, 88), 'THE ZETA LANDSCAPE', 76, WHITE, BLACK, 'lm', stroke=10)
    small(im, 72, 158, 'computed from the real function: height = the size of \u03b6 at each point (compressed scale)', 30, GREY, 1.0, 'lm')
    a = pop(t, at('land', 'its height drops') - 0.2)
    if a > 0:
        panel(im, (1130, 770, 1860, 940), a); text(im, (1495, 822), 'HEIGHT = EXACTLY 0', 50, GOLD, BLACK, alpha=a, stroke=0)
        small(im, 1495, 892, 'at the bottom of each funnel (gold posts)', 30, WHITE, a)
    _zero_labels(im, f, pop(t, at('land', 'Those points') + 0.2))
    return im

# ---- Riemann's formula: zeros -> waves -> the prime staircase (real data)
def sc_waves(t):
    im = bg('bg_deep', t, st('waves'), 0.5)
    ta, tb, tc, td, te = at('waves', 'Every zero'), at('waves', 'Add a few'), at('waves', 'then dozens'), at('waves', 'and the curve bends'), at('waves', 'The zeros are')
    kf = float(np.interp(t, [ta + 0.3, ta + 1.0, tb, tc, tc + 0.9, td + 2.6, te], [0, 1, 1, 8, 36, 200, 200])); k = int(round(kf))
    xs = EX['xs']; X0, X1, Y0, Y1 = 170, 1750, 900, 250
    def X(x): return X0 + (np.asarray(x) - 2) / 98.0 * (X1 - X0)
    def Y(v): return Y0 + np.asarray(v) / 26.5 * (Y1 - Y0)
    line_a(im, [(X0, Y1 - 20), (X0, Y0), (X1 + 20, Y0)], (150, 165, 200), 4)
    for v in (5, 10, 15, 20, 25): line_a(im, [(X0, float(Y(v))), (X1, float(Y(v)))], (52, 64, 96), 2); small(im, X0 - 16, float(Y(v)), str(v), 26, GREY, 1.0, 'rm')
    for v in (20, 40, 60, 80, 100): small(im, float(X(v)), Y0 + 32, str(v), 26, GREY)
    polyline(im, X(xs), Y(EX['stair']), (235, 238, 250), 5)
    polyline(im, X(xs), Y(EX['base'] + EX['corr']), CYAN, 4, 0.95 if k == 0 else 0.4)
    if k > 0: polyline(im, X(xs), Y(explicit(k)), GOLD, 6)
    text(im, (W / 2, 92), 'EVERY ZERO ADDS ONE WAVE', 76, WHITE, BLACK, stroke=10)
    panel(im, (230, 270, 760, 470), 1.0, fa=0.9)
    text(im, (270, 322), 'ZEROS ADDED', 34, GREY, BOLD, 'lm', stroke=0); text(im, (270, 404), f'{k}', 100, GOLD, BLACK, 'lm', stroke=0)
    text(im, (290 + tw(f'{k}', 100), 418), 'pairs' if k != 1 else 'pair', 36, GOLD, BOLD, 'lm', stroke=0)
    pill(im, 1250, 760, 'white: the exact staircase of the primes', 30, (60, 66, 90), WHITE, 1.0)
    pill(im, 1250, 822, 'gold: the smooth curve + the waves', 30, (150, 100, 10), WHITE, 1.0 if k > 0 else 0.0)
    pill(im, W / 2, 176, 'THE HIDDEN NOTES IN THE MUSIC OF THE PRIMES', 42, (150, 100, 10), WHITE, pop(t, te - 0.1))
    small(im, W / 2, NOTE_Y, 'Riemann\u2019s formula for the number of primes up to x (here x = 2 to 100), computed with the first 200 pairs of zeros', 26, GREY)
    return im

def sc_hyp(t):
    f = hyp_f(t); im = fly_frame(f)
    im.alpha_composite(scrim(340, True, 210)); im.alpha_composite(scrim(240, False, 190), (0, H - 240))
    t1, t2 = at('hyp', 'They all sit') - 0.15, at('hyp', 'And he suspected') - 0.15
    a = hold(t, st('hyp') - 1, t1, 0.3, 0.25)
    text(im, (70, 88), 'THE FIRST FEW ZEROS', 76, WHITE, BLACK, 'lm', stroke=10, alpha=a)
    small(im, 72, 158, 'Riemann worked them out by hand (found later in his unpublished notes)', 30, GREY, hold(t, st('hyp') - 1, t1 + 0.9, 0.3, 0.25), 'lm')      # unspoken note: readable for 3 s or longer (dwell_check.py)
    _zero_labels(im, f, 1.0)
    b = hold(t, t1, t2, 0.25, 0.25)
    text(im, (70, 88), 'ALL ON ONE STRAIGHT LINE', 86, GOLD, BLACK, 'lm', stroke=11, alpha=b)          # 8 px higher than before: clear of the note that now stays under it
    c = pop(t, t2)
    if c > 0:
        text(im, (70, 84), 'RIEMANN\u2019S GUESS:', 60, WHITE, BLACK, 'lm', stroke=9, alpha=c)
        text(im, (70, 176), 'EVERY ZERO IS ON THIS LINE', 86, GOLD, BLACK, 'lm', stroke=11, alpha=c)
    pill(im, W / 2, 925, 'ALL OF THEM. INFINITELY MANY.', 54, (150, 100, 10), WHITE, pop(t, at('hyp', 'All infinitely') - 0.05))
    return im

# ---- the statement in plain English + the error staying under the bound (computed)
_ERRX = np.unique(np.round(np.exp(np.linspace(math.log(10), math.log(1e6), 1600))).astype(int))
_ERR = np.abs(li(_ERRX.astype(float)) - np.searchsorted(PR, _ERRX, side='right'))
_BND = np.sqrt(_ERRX) * np.log(_ERRX) / (8 * math.pi); _BOK = _ERRX >= 2657
assert np.all(_ERR[_BOK] < _BND[_BOK]) and abs(_BND[-1] - 549.7) < 0.1
def sc_plain(t):
    im = bg('bg_violet', t, st('riemann'), 0.45)
    pill(im, W / 2, 80, 'THE RIEMANN HYPOTHESIS', 46, (200, 40, 40), WHITE)
    a = pop(t, at('plain', 'In plain English') - 0.05)
    text(im, (W / 2, 172), 'IN PLAIN ENGLISH:', 48, GREY, BLACK, stroke=7, alpha=a)
    b = pop(t, at('plain', 'the primes are spread') - 0.1)
    text(im, (W / 2, 262), 'THE PRIMES ARE SPREAD AS EVENLY', 84, WHITE, BLACK, stroke=11, alpha=b)
    text(im, (W / 2, 362), 'AS THEY POSSIBLY CAN BE', 84, GOLD, BLACK, stroke=11, alpha=b)
    small(im, W / 2, 440, 'precisely: every non-trivial zero of \u03b6 has real part exactly \u00bd', 32, GREY, b)
    ts = at('plain', 'That smooth estimate'); c = pop(t, ts - 0.25)
    if c > 0:
        X0, X1, Y0, Y1 = 330, 1590, 890, 560; panel(im, (250, 490, 1670, 950), c, fa=0.9)
        def X(x): return X0 + (np.log10(x) - 1) / 5.0 * (X1 - X0)
        def Y(v): return Y0 + np.asarray(v) / 570.0 * (Y1 - Y0)
        line_a(im, [(X0, Y1 - 10), (X0, Y0), (X1 + 10, Y0)], (150, 165, 200), 3, c)
        for e_, lab in ((1, '10'), (2, '100'), (3, '1,000'), (4, '10,000'), (5, '100,000'), (6, '1,000,000')): small(im, float(X(10 ** e_)), Y0 + 28, lab, 24, GREY, c)
        u = eramp(t, ts, ts + 2.6); n = max(2, int(len(_ERRX) * u)); m = _BOK[:n]
        if m.sum() >= 2: polyline(im, X(_ERRX[:n][m]), Y(_BND[:n][m]), RED, 5, c)
        polyline(im, X(_ERRX[:n]), Y(_ERR[:n]), CYAN, 4, c)
        pill(im, 350, 560, 'red: the limit, if Riemann is right', 28, (150, 30, 30), WHITE, c, anchor='l'); pill(im, 350, 616, 'blue: how far the smooth estimate is really off', 28, (16, 90, 130), WHITE, c, anchor='l')
    small(im, W / 2, NOTE_Y, 'error of li(x), computed up to 1,000,000, against the bound \u221ax\u00b7ln x / 8\u03c0 (valid from 2,657 on if the hypothesis is true; Schoenfeld 1976)', 24, GREY, c)
    return im

# ---- ten trillion checks
LAD = [('c. 1859', 3, 'Riemann, by hand'), ('1903', 15, 'J. P. Gram'), ('1953', 1104, 'Alan Turing, on an early computer'), ('1986', 1_500_000_001, 'van de Lune, te Riele & Winter'), ('2004', 10 ** 13, 'Gourdon & Demichel')]
def sc_check(t):
    im = bg('bg_blue', t, st('check'), 0.5)
    text(im, (W / 2, 96), 'ZEROS CHECKED', 80, WHITE, BLACK, stroke=10)
    t0 = st('check') - 0.1; step = (at('check', 'Every one') - t0 - 0.75) / 5          # rungs 0.58 s apart: every credit line stays readable for 3 s or longer (dwell_check.py)
    for i, (yr, n, who) in enumerate(LAD):
        a = pop(t, t0 + i * step, 0.25); y = 228 + i * 140
        if a <= 0: continue
        text(im, (120, y), yr, 50, GREY, BLACK, 'lm', alpha=a, stroke=6)
        wbar = 30 + 760 * math.log10(n) / 13.0; rect_a(im, (360, y - 34, 360 + wbar * a, y + 34), GOLD if i == 4 else (40, 120, 200), 0.95 * a, radius=12)
        text(im, (380 + wbar, y - 10), f'{n:,}', 50 if i < 4 else 58, GOLD if i == 4 else WHITE, BLACK, 'lm', alpha=a, stroke=6)
        small(im, 380 + wbar, y + 40, who, 26, GREY, a, 'lm')
    b = pop(t, at('check', 'Every one') - 0.1)
    if b > 0:
        panel(im, (1270, 250, 1860, 440), b, outline=GREEN, ow=4); check(im, 1345, 345, 70, GREEN, b); text(im, (1415, 315), 'EVERY ONE', 52, GREEN, BLACK, 'lm', alpha=b, stroke=0)
        text(im, (1415, 379), 'ON THE LINE', 52, GREEN, BLACK, 'lm', alpha=b, stroke=0)
    small(im, W / 2, NOTE_Y, 'bar lengths: logarithmic scale. A rigorous 2021 check (Platt & Trudgian) confirms the hypothesis for the first 12 trillion zeros and more.', 26, GREY)
    return im

def sc_never(t):
    im = bg('bg_blue', t, st('check'), 0.62)
    text(im, (W / 2, 210), '10,000,000,000,000', 150, GOLD, BLACK, stroke=14, alpha=pop(t, st('never') - 0.1))
    text(im, (W / 2, 390), 'OUT OF  \u221e', 130, WHITE, BLACK, stroke=13, alpha=pop(t, at('never', 'out of infinity') - 0.1))
    c = pop(t, at('never', 'is zero percent') - 0.05)
    if c > 0:
        text(im, (W / 2, 590), '= 0%', 200, RED, BLACK, stroke=16, alpha=c)
        small(im, W / 2, 722, 'of all the zeros there are', 36, GREY, c)
    pill(im, W / 2, 860, 'ONLY A PROOF COVERS THEM ALL', 58, (30, 110, 220), WHITE, pop(t, at('never', 'Only a proof') - 0.05))
    return im

def sc_stakes(t):
    im = bg('bg_warm', t, st('stakes'), 0.55)
    ts = at('stakes', 'And since') - 0.1; out = 1 - ramp(t, ts, ts + 0.35)
    for i in range(6):
        a = pop(t, st('stakes') + 0.1 + i * 0.3, 0.3) * out
        if a <= 0.004: continue
        x = 150 + (i % 3) * 550; y = 330 + (i // 3) * 270
        panel(im, (x, y - 105, x + 520, y + 105), a, fill=(28, 22, 12), outline=GOLD)
        text(im, (x + 260, y - 50), 'THEOREM', 30, GOLD, BOLD, alpha=a, stroke=0)
        text(im, (x + 260, y), 'If the Riemann hypothesis', 34, WHITE, BLACK, alpha=a, stroke=0); text(im, (x + 260, y + 46), 'is true, then\u2026', 34, WHITE, BLACK, alpha=a, stroke=0)
    text(im, (W / 2, 110), 'MANY RESULTS START THE SAME WAY', 70, WHITE, BLACK, stroke=9, alpha=out)
    b = pop(t, ts + 0.3)
    if b > 0:
        text(im, (W / 2, 420), '$1,000,000', 240, GOLD, BLACK, stroke=18, alpha=b)
        pill(im, W / 2, 630, 'A MILLENNIUM PRIZE PROBLEM \u00b7 1 OF 7 \u00b7 SINCE 2000', 46, (150, 100, 10), WHITE, b)
        small(im, W / 2, 716, 'Clay Mathematics Institute', 34, GREY, b)
    return im
