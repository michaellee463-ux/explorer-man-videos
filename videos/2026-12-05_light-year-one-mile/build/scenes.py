"""Explorer Man Short (2026-12-05): Sun 1 inch away -> a light-year is about a mile.
python3 scenes.py frame T out.jpg | info | video A B out.mp4
To scale: the Sun speck vs the 1-inch ruler (0.236 mm vs 25.4 mm). Diagrams (tape, road, bars) show the stated model distances;
the ruler, road and Earth/Moon art are illustration; magnified insets are labelled."""
exec(open('base.py').read())

def big(name, w, h):
    return sp(('big', name), lambda: load(name).convert('RGBA').resize((w, h), Image.LANCZOS))
RULER = big('ruler.png', W, H)
_rd = np.asarray(big('road.png', W, H)).astype(np.float32) / 255
_sky = np.zeros((H, W, 3), np.float32); kk_ = (yy / 950).clip(0, 1)[..., None]
_sky += np.array([0.01, 0.015, 0.05]) * (1 - kk_) + np.array([0.33, 0.17, 0.12]) * kk_
_r = np.random.default_rng(3)
for _ in range(700):
    x, y = _r.integers(0, W), _r.integers(0, 800); _sky[y, x] += _r.uniform(0.2, 0.9) * (1 - y / 900)
_m = (yy < 952)[..., None]
ROAD = Image.fromarray((np.clip(np.where(_m, _sky, _rd[..., :3] * 0.9), 0, 1) * 255).astype(np.uint8)).convert('RGBA')
X0, X1, RY = 296, 784, 790          # ruler 0 and 1-inch marks (px) and the tick base line
PPI = X1 - X0

def disc(im, cx, cy, r, col, alpha=1.0):
    if alpha <= 0 or r <= 0.3: return
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).ellipse((cx - r, cy - r, cx + r, cy + r), fill=tuple(col) + (int(255 * alpha),)); im.alpha_composite(lay)
def ring(im, cx, cy, r, col, alpha=1.0, width=5):
    if alpha <= 0: return
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).ellipse((cx - r, cy - r, cx + r, cy + r), outline=tuple(col) + (int(255 * alpha),), width=width); im.alpha_composite(lay)
def line(im, p, q, col, alpha=1.0, width=5):
    if alpha <= 0: return
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).line((p, q), fill=tuple(col) + (int(255 * alpha),), width=width); im.alpha_composite(lay)
GL = {}
def glow(r, col, p=2.0):
    key = (int(r), col, p)
    if key not in GL:
        r = int(r); n = 2 * r; y, x = np.mgrid[0:n, 0:n]; dd = np.sqrt((x - r) ** 2 + (y - r) ** 2) / r
        GL[key] = Image.fromarray(np.dstack([np.full((n, n), c, np.uint8) for c in col] + [(np.clip(1 - dd, 0, 1) ** p * 255).astype(np.uint8)]), 'RGBA')
    return GL[key]
def bracket(im, x0, x1, y, label, col=GOLD, alpha=1.0, size=34):
    if alpha <= 0: return
    line(im, (x0, y), (x1, y), col, alpha, 6); line(im, (x0, y - 20), (x0, y + 20), col, alpha, 6); line(im, (x1, y - 20), (x1, y + 20), col, alpha, 6)
    text(im, ((x0 + x1) / 2, y + 46), label, size, col, POP_B, stroke=5, alpha=alpha)
def earth_sprite(r):
    def mk():
        n = 2 * r + 4; y, x = np.mgrid[0:n, 0:n].astype(np.float32); dx, dy = (x - n / 2) / r, (y - n / 2) / r; d = np.sqrt(dx ** 2 + dy ** 2)
        g = np.random.default_rng(5); nz = np.zeros((n, n), np.float32)
        for s in (6, 13, 27):
            a = g.normal(size=(s, s)); nz += np.asarray(Image.fromarray(a.astype(np.float32)).resize((n, n), Image.BICUBIC)) / s ** 0.3
        land = nz > 0.35
        col = np.where(land[..., None], np.array([0.22, 0.45, 0.2]), np.array([0.08, 0.25, 0.65]))
        cloud = (nz < -0.6)[..., None]; col = np.where(cloud, np.array([0.85, 0.88, 0.92]), col)
        shade = np.clip(0.35 + 0.75 * (1 - np.clip(d, 0, 1)) ** 0.4 - 0.35 * (dx + dy) * 0.5, 0.1, 1.2)[..., None]
        rgb = np.clip(col * shade + np.clip(d - 0.85, 0, 1)[..., None] * np.array([0.3, 0.5, 1.0]) * 2, 0, 1)
        a = np.clip((1 - d) * r, 0, 1)
        return Image.fromarray((np.dstack([rgb, a]) * 255).astype(np.uint8), 'RGBA')
    return sp(('earth', r), mk)
def moon_sprite(r):
    def mk():
        n = 2 * r + 4; y, x = np.mgrid[0:n, 0:n].astype(np.float32); d = np.sqrt(((x - n / 2) / r) ** 2 + ((y - n / 2) / r) ** 2)
        g = np.random.default_rng(8); nz = np.asarray(Image.fromarray(g.normal(size=(9, 9)).astype(np.float32)).resize((n, n), Image.BICUBIC))
        v = np.clip(0.72 + 0.08 * nz - 0.25 * d ** 3, 0, 1)[..., None] * np.array([1, 1, 0.97])
        return Image.fromarray((np.dstack([v, np.clip((1 - d) * r, 0, 1)]) * 255).astype(np.uint8), 'RGBA')
    return sp(('moon', r), mk)

STAGE = {'hook': 'ruler', 'promise': 'ruler', 'why': 'num', 'lightyear': 'num', 'match': 'num', 'sun': 'sunzoom', 'earth': 'earthzoom',
         'neptune': 'tape', 'voyager': 'tape', 'tease': 'tease', 'light': 'road', 'mileyear': 'road', 'walk': 'road', 'proxima': 'road',
         'race': 'road', 'share': 'road', 'milkyway': 'laps', 'laps': 'laps', 'andromeda': 'moons', 'moon': 'moons', 'setup': 'tease',
         'universe': 'au', 'reveal': 'au', 'ask': 'ruler', 'loop': 'ruler'}

def ruler_stage(im, t, k):
    im.alpha_composite(RULER)
    # Sun speck at the 0 mark, drawn to scale (0.236 mm on a 25.4 mm inch) + glow
    sr = 0.236 / 25.4 * PPI / 2
    paste_c(im, glow(70, (255, 170, 60), 2.2), X0, RY + 40, 0.9); disc(im, X0, RY + 40, max(sr, 1.6), (255, 240, 200))
    ring(im, X1, RY + 40, 16, (110, 200, 255), 0.95, 4)
    text(im, (X0, RY + 360), 'SUN', 40, GOLD, POP_B, stroke=5); text(im, (X0, RY + 405), 'to scale', 26, GREY, POP_B, stroke=4)
    text(im, (X1, RY + 360), 'EARTH', 40, CYAN, POP_B, stroke=5); text(im, (X1, RY + 405), 'too small to see', 26, GREY, POP_B, stroke=4)
    bracket(im, X0, X1, RY - 90, '', GOLD, 1.0, 44); text(im, (540, RY - 44), '1 INCH', 32, GOLD, POP_B, stroke=5)

def num_stage(im, t, k):
    im.alpha_composite(BG)
    a1 = ease(ramp(t, st('why'), st('why') + 0.4)); a2 = ease(ramp(t, st('lightyear'), st('lightyear') + 0.4))
    n1 = int(63360 * ease(ramp(t, st('why') + 0.1, st('why') + 1.6))); n2 = int(63241 * ease(ramp(t, st('lightyear') + 0.2, st('lightyear') + 2.2)))
    text(im, (540, 760), 'INCHES IN A MILE', 44, GREY, POP_B, stroke=5, alpha=a1)
    text(im, (540, 880), f'{n1:,}', 170, WHITE, alpha=a1)
    text(im, (540, 1080), 'EARTH–SUN DISTANCES IN A LIGHT-YEAR', 40, GREY, POP_B, stroke=5, alpha=a2)
    text(im, (540, 1200), f'{n2:,}', 170, GOLD, alpha=a2)
    if k == 'match':
        a = ease(ramp(t, st('match'), st('match') + 0.3)); pill(im, 540, 1420, '≈ THE SAME NUMBER', 60, (30, 120, 60), WHITE, a)

def sunzoom(im, t, k):
    ruler_stage(im, t, k)
    a = ease(ramp(t, st('sun'), st('sun') + 0.5)); cx, cy, R = 540, 1420, 260
    if a <= 0: return
    line(im, (X0, RY + 40), (cx - R * 0.7, cy - R * 0.7), WHITE, a * 0.8, 3)
    disc(im, cx, cy, R + 8, (10, 12, 22), a); ring(im, cx, cy, R + 8, WHITE, a, 6)
    paste_c(im, glow(int(R * 0.95), (255, 150, 40), 2.0), cx, cy, a * 0.9); paste_c(im, scaled('sun.png', R * 1.25), cx, cy, a)
    text(im, (cx, cy + R + 55), 'MAGNIFIED · ≈0.24 mm WIDE', 34, GOLD, POP_B, stroke=5, alpha=a)

def earthzoom(im, t, k):
    ruler_stage(im, t, k)
    a = ease(ramp(t, st('earth'), st('earth') + 0.5)); cx, cy, R = 540, 1420, 260
    line(im, (X1, RY + 40), (cx + R * 0.7, cy - R * 0.7), WHITE, a * 0.8, 3)
    disc(im, cx, cy, R + 8, (10, 12, 22), a); ring(im, cx, cy, R + 8, WHITE, a, 6)
    # Earth (2.2 µm) beside an E. coli rod (~2 µm long, ~0.8 µm wide), same magnification
    s = 95  # px per µm in the inset
    e = earth_sprite(int(2.17 * s / 2)); paste_c(im, e, cx - 105, cy - 10, a)
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); bx, by = cx + 120, cy - 10
    d.rounded_rectangle((bx - s * 0.4, by - s * 1.0, bx + s * 0.4, by + s * 1.0), s * 0.4, fill=(120, 200, 110, int(235 * a)), outline=(200, 255, 180, int(255 * a)), width=4)
    im.alpha_composite(lay)
    text(im, (cx - 105, cy + 150), 'EARTH', 32, CYAN, POP_B, stroke=5, alpha=a); text(im, (bx, cy + 150), 'E. COLI', 32, GREEN, POP_B, stroke=5, alpha=a)
    text(im, (cx, cy + R + 55), 'MAGNIFIED · both about 2 µm', 32, GREY, POP_B, stroke=5, alpha=a)

def tape(im, t, k):
    im.alpha_composite(BG)
    # zoom: px per inch goes from 30 (Neptune view) to 5 (Voyager view)
    u = ease(ramp(t, st('voyager') - 0.05, st('voyager') + 0.9)) if k == 'voyager' else 0.0
    ppi = math.exp(lerp(math.log(26), math.log(4.8), u)); x0, y = 150, 1150
    xmax = x0 + 900
    line(im, (x0, y), (xmax, y), (230, 220, 150), 1, 14)
    step = 12 if ppi < 12 else 6  # tick every foot or half foot
    for i in range(0, 400, step):
        x = x0 + i * ppi
        if x > xmax: break
        line(im, (x, y - 22), (x, y + 22), (40, 40, 30), 1, 4)
        if i % 12 == 0 and (ppi > 12 or i % 24 == 0): text(im, (x, y + 60), f'{i // 12} ft', 28, GREY, POP_B, stroke=4)
    paste_c(im, glow(40, (255, 170, 60), 2), x0, y - 70, 1); disc(im, x0, y - 70, 3, (255, 240, 200))
    text(im, (x0, y - 140), 'SUN', 34, GOLD, POP_B, stroke=5)
    xn = x0 + 30.07 * ppi; paste_c(im, scaled('neptune.png', 30), xn, y - 70, 1); text(im, (xn, y - 140), 'NEPTUNE', 30, CYAN, POP_B, stroke=5)
    if k == 'voyager':
        a = ease(ramp(t, st('voyager') + 0.6, st('voyager') + 1.0)); xv = x0 + 173.1 * ppi
        lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.polygon([(xv - 14, y - 70), (xv + 14, y - 70), (xv, y - 92)], fill=(240, 240, 240, int(255 * a))); im.alpha_composite(lay)
        text(im, (xv - 30, y - 140), 'VOYAGER 1', 30, WHITE, POP_B, stroke=5, alpha=a)
        bracket(im, x0, xv, y + 150, '≈14 FEET', GOLD, a, 40)
    else:
        bracket(im, x0, xn, y + 150, '≈30 INCHES', GOLD, ease(ramp(t, st('neptune') + 0.4, st('neptune') + 0.8)), 40)
    text(im, (540, y + 330), 'distances to scale · Sun and Neptune enlarged', 26, GREY, POP_B, stroke=4)

def tease(im, t, k):
    im.alpha_composite(BG)
    a = ease(ramp(t, st(k), st(k) + 0.5)); pulse = 1 + 0.04 * math.sin(t * 6)
    text(im, (540, 1150), '?', int(420 * pulse), GOLD, alpha=a)

def road(im, t, k):
    im.alpha_composite(ROAD)
    # light pulse crawling along the road edge (illustration of 'about 1 inch per 8 minutes')
    if k in ('light', 'mileyear'):
        a = ease(ramp(t, st('light') + 0.3, st('light') + 0.7))
        paste_c(im, glow(60, (255, 245, 180), 1.6), 760, 1560, a); disc(im, 760, 1560, 7, (255, 255, 230), a)
        text(im, (760, 1650), 'LIGHT (at this scale)', 32, GOLD, POP_B, stroke=5, alpha=a)
        clock = 8 * ramp(t, st('light') + 0.6, nx('mileyear'))
        pill(im, 540, 1430, f'≈1 INCH EVERY 8 MIN', 44, (110, 70, 15), WHITE, a)
    if k in ('walk', 'race', 'share'):
        a = ease(ramp(t, st('walk'), st('walk') + 0.4)); p = ease(ramp(t, st('walk') + 0.2, nx('share')))
        # walker silhouette heading down the road
        sx, sy, sc_ = lerp(640, 560, p), lerp(1720, 1150, p), lerp(1.0, 0.35, p)
        lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); h = 260 * sc_; ph = math.sin(t * 9)
        c = (250, 250, 255, int(255 * a)); wdt = max(3, int(16 * sc_))
        d.ellipse((sx - h * 0.07, sy - h, sx + h * 0.07, sy - h * 0.86), fill=c)
        d.line((sx, sy - h * 0.85, sx, sy - h * 0.45), fill=c, width=wdt)
        d.line((sx, sy - h * 0.45, sx + h * 0.15 * ph, sy), fill=c, width=wdt); d.line((sx, sy - h * 0.45, sx - h * 0.15 * ph, sy), fill=c, width=wdt)
        d.line((sx, sy - h * 0.78, sx - h * 0.14 * ph, sy - h * 0.5), fill=c, width=wdt); d.line((sx, sy - h * 0.78, sx + h * 0.14 * ph, sy - h * 0.5), fill=c, width=wdt)
        im.alpha_composite(lay)
        paste_c(im, glow(40, (255, 245, 180), 1.6), 760, 1560, 0.8); disc(im, 760, 1560, 6, (255, 255, 230), 0.9)
        text(im, (760, 1640), 'LIGHT', 30, GOLD, POP_B, stroke=5, alpha=0.9)
    if k in ('proxima', 'race', 'share'):
        a = ease(ramp(t, st('proxima'), st('proxima') + 0.4))
        pill(im, 540, 1000, 'PROXIMA CENTAURI ≈4.2 MILES →', 38, (20, 60, 120), WHITE, a)
    if k == 'share':
        pill(im, 540, 1450, 'SEND THIS TO THE SLOWEST WALKER 📤'.replace(' 📤', ''), 40, (30, 120, 60), WHITE, ease(ramp(t, st('share'), st('share') + 0.3)))
    text(im, (540, 1860), 'model: Sun–Earth = 1 inch · 1 light-year ≈ 1 mile · scene is illustration', 24, GREY, POP_B, stroke=4, alpha=0.85)

def laps(im, t, k):
    im.alpha_composite(BG); cx, cy = 540, 1180; R = 170
    paste_c(im, glow(260, (80, 140, 255), 2.5), cx, cy, 0.5); paste_c(im, earth_sprite(R), cx, cy, 1)
    text(im, (cx, cy + R + 175), 'THE REAL EARTH', 34, CYAN, POP_B, stroke=5)
    if k == 'laps':
        n = 4 * ease(ramp(t, st('laps') + 0.1, st('laps') + 2.2))
        for j in range(4):
            fr = min(max(n - j, 0), 1)
            if fr <= 0: continue
            r = R + 40 + j * 34
            lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).arc((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * fr, fill=(255, 205, 90, 255), width=10); im.alpha_composite(lay)
        pill(im, 540, 1660, f'LAP {min(4, int(n) + 1 if n < 4 else 4)} OF 4', 46, (110, 70, 15), WHITE, 1)
    text(im, (540, 1860), 'Milky Way in the model ≈ 100,000 miles · laps drawn as a diagram', 24, GREY, POP_B, stroke=4, alpha=0.85)

def moons(im, t, k):
    im.alpha_composite(BG); y = 1180; ex = 120
    paste_c(im, earth_sprite(40), ex, y, 1); text(im, (ex, y + 80), 'EARTH', 28, CYAN, POP_B, stroke=4)
    span = 84  # px per real Earth–Moon distance
    n = 10 * ease(ramp(t, st('moon') + 0.1, st('moon') + 2.0)) if k == 'moon' else 1
    for j in range(int(math.ceil(n))):
        fr = min(n - j, 1); x0 = ex + 50 + j * span
        line(im, (x0, y), (x0 + span * fr - 6, y), GOLD if j else WHITE, 1, 6)
        if fr >= 1: paste_c(im, moon_sprite(10), x0 + span - 6, y, 1)
    text(im, (ex + 50 + span, y - 50), 'MOON', 28, WHITE, POP_B, stroke=4)
    if k == 'moon': pill(im, 540, 1500, f'×{min(10, int(n) if n < 10 else 10)} REAL EARTH–MOON DISTANCES', 40, (110, 70, 15), WHITE, 1)
    text(im, (540, 1860), 'Andromeda in the model ≈ 2.5 million miles · Earth & Moon enlarged', 24, GREY, POP_B, stroke=4, alpha=0.85)

def au(im, t, k):
    im.alpha_composite(BG); y = 1200
    # 1 real Earth–Sun distance as a bar, then 1,000 of them (zoom out)
    u = ease(ramp(t, st('reveal') - 0.05, st('reveal') + 1.2)) if k == 'reveal' else 0.0
    px = math.exp(lerp(math.log(700), math.log(0.8), u))  # px per AU
    x0 = 190
    paste_c(im, glow(int(lerp(110, 40, u)), (255, 150, 40), 2), x0, y, 1); paste_c(im, scaled('sun.png', lerp(90, 22, u)), x0, y, 1)
    if u < 0.5:
        xe = x0 + px; paste_c(im, earth_sprite(14), min(xe, 1300), y, 1 - 2 * u)
        bracket(im, x0, min(xe, 1060), y + 120, 'REAL SUN–EARTH: 93 MILLION MILES', CYAN, 1 - 2 * u, 32)
    if k == 'reveal':
        a = ease(ramp(t, st('reveal') + 0.4, st('reveal') + 1.0)); L = min(1000 * px, 860)
        line(im, (x0, y + 40), (x0 + L, y + 40), GOLD, a, 16)
        for j in range(0, 1001, 50):
            xx_ = x0 + j * px
            if xx_ <= x0 + L: line(im, (xx_, y + 25), (xx_, y + 55), (60, 40, 0), a, 3)
        bracket(im, x0, x0 + L, y + 130, '≈1,000 × 93 MILLION MILES', GOLD, a, 38)
    text(im, (540, 1860), 'observable universe in the model ≈ 93 billion miles · Sun & Earth enlarged', 24, GREY, POP_B, stroke=4, alpha=0.85)

FN = {'ruler': ruler_stage, 'num': num_stage, 'sunzoom': sunzoom, 'earthzoom': earthzoom, 'tape': tape, 'tease': tease, 'road': road,
      'laps': laps, 'moons': moons, 'au': au}

def hook_text(im, al):
    text(im, (540, 200), 'IF THE SUN WERE', 80, WHITE, alpha=al)
    text(im, (540, 300), '1 INCH AWAY…', 96, WHITE, alpha=al)
    text(im, (540, 470), '1 LIGHT-YEAR', fit('1 LIGHT-YEAR', 150, 1010), GOLD, alpha=al)
    text(im, (540, 610), '≈ 1 MILE', fit('≈ 1 MILE', 150, 1010), GOLD, alpha=al)

def frame(t):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 255)); k = KEYS[cur(t)]; i = KEYS.index(k)
    FN[STAGE[k]](im, t, k)
    # crossfade from the previous stage over 0.25 s when it changes
    if i > 0 and STAGE[KEYS[i - 1]] != STAGE[k]:
        u = ramp(t, st(k) - 0.08, st(k) + 0.17)
        if u < 1:
            prev = Image.new('RGBA', (W, H), (0, 0, 0, 255)); FN[STAGE[KEYS[i - 1]]](prev, t, KEYS[i - 1]); im = Image.blend(prev, im, ease(u))
    im.alpha_composite(TOPG)
    if k in ('hook', 'promise'):
        hook_text(im, 1.0)
        if k == 'promise':
            pill(im, 540, 1500, 'AT THIS SCALE: YOU OUTWALK LIGHT', 42, (30, 120, 60), WHITE, ease(ramp(t, st('promise'), st('promise') + 0.3)))
        text(im, (540, 1860), 'Sun speck & 1-inch gap to scale · ruler is illustration', 26, GREY, POP_B, stroke=4, alpha=0.9)
    elif k == 'loop':
        b = ease(ramp(t, TOTAL - 0.45, TOTAL - 0.32)); a = ease(ramp(t, TOTAL - 0.32, TOTAL - 0.1))
        if b < 1:
            text(im, (540, 230), 'ALL BECAUSE OF', 70, GREY, alpha=1 - b); text(im, (540, 390), '1 INCH', 200, GOLD, alpha=1 - b)
        hook_text(im, a)
    else:
        col = GOLD if k in ('reveal', 'universe', 'mileyear', 'match') else (CYAN if k in ('tease', 'setup') else WHITE)
        yb = headline(im, t, k, y=220, size=108 if k in ('reveal', 'universe', 'tease', 'setup', 'ask') else 92, col=col)
        subline(im, t, k, yb + 6, 34)
        if k == 'ask': pill(im, 540, 1500, 'COMMENT ONE WORD', 56, (30, 120, 60), WHITE, ease(ramp(t, st('ask'), st('ask') + 0.3)))
    return im.convert('RGB')

TOPG = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), (np.clip(1 - np.arange(H) / 760, 0, 1) ** 1.2 * 200).astype(np.uint8)[:, None].repeat(W, 1)]), 'RGBA')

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
