"""Explorer Man Short (2026-12-06): How Long #4 — if Earth stopped orbiting, how long until it hits the Sun?
python3 scenes.py frame T out.jpg | info | video A B out.mp4
To scale: the approach shot (Blender orthographic, Earth = 1/109 of the Sun's width), the day-1 drop vs Earth's width,
the fall map distances (Sun disc to scale, Earth dot enlarged), the Sun's apparent size in the sky shots, the NASA energy bars.
Illustration: the orbit diagram (sizes/distances not to scale), planet icons in the ladder, landscape."""
exec(open('base.py').read())
import math as _m

GM = 1.32712440018e20; AU = 1.495978707e11; RSUN = 6.957e8; DAY = 86400.0
def t_fall(a, r_end):
    x = r_end / a; T = _m.pi * _m.sqrt(a ** 3 / (8 * GM))
    return T * (2 / _m.pi) * (_m.acos(_m.sqrt(x)) + _m.sqrt(x * (1 - x)))
_rs = np.linspace(RSUN, AU * 0.999999, 20000); _ts = np.array([t_fall(AU, r) for r in _rs]) / DAY
def r_at_day(d): return float(np.interp(d, _ts[::-1], _rs[::-1])) if d > 0 else AU
def v_at(r): return _m.sqrt(2 * GM * (1 / r - 1 / AU))

def disc(im, cx, cy, r, col, alpha=1.0):
    if alpha <= 0 or r <= 0.3: return
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).ellipse((cx - r, cy - r, cx + r, cy + r), fill=tuple(col) + (int(255 * alpha),)); im.alpha_composite(lay)
def ring(im, cx, cy, r, col, alpha=1.0, width=5):
    if alpha <= 0: return
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).ellipse((cx - r, cy - r, cx + r, cy + r), outline=tuple(col) + (int(255 * alpha),), width=width); im.alpha_composite(lay)
def line(im, p, q, col, alpha=1.0, width=5):
    if alpha <= 0: return
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).line((p, q), fill=tuple(col) + (int(255 * alpha),), width=width); im.alpha_composite(lay)
def arrow(im, p, q, col, alpha=1.0, width=12, head=34):
    if alpha <= 0: return
    dx, dy = q[0] - p[0], q[1] - p[1]; L = _m.hypot(dx, dy)
    if L < 2: return
    ux, uy = dx / L, dy / L; hb = (q[0] - ux * head, q[1] - uy * head)
    line(im, p, hb, col, alpha, width)
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).polygon([q, (hb[0] - uy * head * 0.6, hb[1] + ux * head * 0.6), (hb[0] + uy * head * 0.6, hb[1] - ux * head * 0.6)], fill=tuple(col) + (int(255 * alpha),)); im.alpha_composite(lay)
GL = {}
def glow(r, col, p=2.0):
    key = (int(r), col, p)
    if key not in GL:
        r = max(2, int(r)); n = 2 * r; y, x = np.mgrid[0:n, 0:n]; dd = np.sqrt((x - r) ** 2 + (y - r) ** 2) / r
        GL[key] = Image.fromarray(np.dstack([np.full((n, n), c, np.uint8) for c in col] + [(np.clip(1 - dd, 0, 1) ** p * 255).astype(np.uint8)]), 'RGBA')
    return GL[key]
def note(im, s, y=1872, alpha=0.9): text(im, (540, y), s, 26, GREY, POP_B, stroke=4, alpha=alpha)

# ------------------------------------------------------------------ approach (Blender, orthographic, to scale)
APP = load('approach.png').copy()
EX, EY, ER = 630, 900, 15.0            # Blender Earth centre / radius in px (1 unit = 15 px; Earth r = 1 unit, Sun r = 109 units)
_e = scaled('earth_day.png', 2 * ER); APP.alpha_composite(_e, (int(EX - _e.width / 2), int(EY - _e.height / 2)))
# limb glow (corona-like haze above the surface): illustration
_yy = (yy - 1185).clip(-2000, 0); _haze = np.exp(_yy / 90.0) * 0.55
_h = np.dstack([np.full((H, W), 255), np.full((H, W), 150), np.full((H, W), 50), (np.clip(_haze, 0, 1) * 255) * (yy < 1235)]).astype(np.uint8)
APPB = Image.new('RGBA', (W, H), (0, 0, 0, 255)); APPB.alpha_composite(Image.fromarray(_h, 'RGBA')); APPB.alpha_composite(APP)
def approach(im, t, k):
    im.alpha_composite(APPB)
    a = ease(ramp(t, 0.0, 0.01)) if k == 'hook' else 1.0
    ring(im, EX, EY, 34, CYAN, 0.9, 4); line(im, (EX + 34, EY - 10), (EX + 150, EY - 70), CYAN, 0.9, 4)
    text(im, (EX + 250, EY - 92), 'EARTH', 40, CYAN, BLACK, stroke=5); text(im, (EX + 250, EY - 50), 'to scale', 28, GREY, POP_B, stroke=4)
    text(im, (540, 1500), 'THE SUN', 54, (255, 240, 210), BLACK, stroke=6, alpha=0.85)
    if k == 'speed':
        u = ease(ramp(t, st('speed'), st('speed') + 1.2)); arrow(im, (EX, EY + 40), (EX, EY + 40 + 180 * u + 20), GOLD, 1.0, 10, 30)
    note(im, 'Earth and Sun drawn to scale · thought experiment')

# ------------------------------------------------------------------ orbit diagram (illustration)
OC = (540, 1180); ORr = 400
def orbit(im, t, k):
    im.alpha_composite(BG)
    paste_c(im, glow(230, (255, 170, 60), 2.0), *OC, 0.9); paste_c(im, scaled('sun.png', 150), *OC)
    ring(im, *OC, ORr, (110, 140, 200), 0.55, 3)
    if k in ('falling', 'sideways'):
        ang = -_m.pi / 2 + (t - st('falling')) * 0.10
    elif k == 'cancel':
        ang = -_m.pi / 2
    else:
        ang = -_m.pi / 2 + (st('stop') - st('falling')) * 0.10
    ex, ey = OC[0] + ORr * _m.cos(ang), OC[1] + ORr * _m.sin(ang)
    tx, ty = -_m.sin(ang), _m.cos(ang)        # direction of motion (counter-clockwise on screen)
    side = 1.0
    if k == 'stop': side = 1 - ease(ramp(t, st('stop') + 0.2, en('stop')))
    if k == 'cancel': side = 1 - (1 - 6000 / 66627) * ease(ramp(t, st('cancel') + 0.6, st('cancel') + 2.0))
    gx, gy = OC[0] - ex, OC[1] - ey; gl = _m.hypot(gx, gy)
    arrow(im, (ex, ey), (ex + gx / gl * 170, ey + gy / gl * 170), GOLD, 1.0, 12, 34)
    text(im, (ex + gx / gl * 170 + 120, ey + gy / gl * 170 - 20), 'GRAVITY', 34, GOLD, BLACK, stroke=5)
    if side > 0.02:
        arrow(im, (ex, ey), (ex + tx * 300 * side, ey + ty * 300 * side), CYAN, 1.0, 12, 34)
        text(im, (ex + tx * 300 * side - 20, ey + ty * 300 * side - 60), 'SIDEWAYS', 34, CYAN, BLACK, stroke=5)
    if k in ('falling', 'sideways'):
        # dashed 'would fall straight in' path vs the curved path it actually takes
        for j in range(0, 10):
            if j % 2 == 0: line(im, (ex + gx / gl * (190 + j * 18), ey + gy / gl * (190 + j * 18)), (ex + gx / gl * (205 + j * 18), ey + gy / gl * (205 + j * 18)), GOLD, 0.6, 4)
    paste_c(im, scaled('earth_day.png', 70), ex, ey)
    mph = int(round(66627 * side / 1000.0) * 1000)
    if k in ('sideways', 'stop', 'cancel'):
        pill(im, 540, 1720, f'ORBIT SPEED ≈{mph:,} MPH', 46, (20, 80, 130), WHITE, 1.0)
    note(im, 'illustration · sizes and distances not to scale')

# ------------------------------------------------------------------ day 1 drop (to scale vs Earth's width)
def day1(im, t, k):
    im.alpha_composite(BG)
    R = 140; cx, cy = 470, 760; drop = 22135 / 12742 * 2 * R
    u = ease(ramp(t, st('day1') + 0.3, st('day1') + 1.8))
    ring(im, cx, cy, R, GREY, 0.35, 3)
    for j in range(0, 30):
        y0 = cy + R + j * 22
        if y0 + 12 < cy + drop * u + R and j % 2 == 0: line(im, (cx, y0), (cx, y0 + 12), GOLD, 0.8, 4)
    paste_c(im, scaled('earth_day.png', 2 * R), cx, cy + drop * u)
    bx = cx + R + 70
    line(im, (bx, cy), (bx, cy + drop * u), GOLD, 1.0, 6); line(im, (bx - 18, cy), (bx + 18, cy), GOLD, 1, 6); line(im, (bx - 18, cy + drop * u), (bx + 18, cy + drop * u), GOLD, 1, 6)
    text(im, (bx + 140, cy + drop * u / 2), '≈22,000 KM', 40, GOLD, BLACK, stroke=5, alpha=u)
    bx2 = cx - R - 60
    line(im, (bx2, cy - R), (bx2, cy + R), CYAN, 0.9, 5); text(im, (bx2 - 10, cy - R - 40), '12,742 KM', 30, CYAN, BLACK, stroke=4)
    paste_c(im, glow(420, (255, 160, 50), 1.6), 540, 2250, 0.9)
    text(im, (540, 1790), 'SUN THIS WAY ↓', 34, (255, 200, 120), BLACK, stroke=5)
    note(im, 'Earth and the day-1 drop drawn to scale', 1860)

# ------------------------------------------------------------------ planet ladder
RUNGS = [('MERCURY', 'mercury.png', 'mercury', '≈15½ DAYS'), ('VENUS', 'venus.png', 'venus', '≈40 DAYS'), ('EARTH', 'earth_day.png', 'earthlock', '?'),
         ('MARS', 'mars.png', 'mars', '≈4 MONTHS'), ('JUPITER', 'jupiter.png', 'jupiter', '≈2.1 YEARS'), ('SATURN', 'saturn.png', 'saturn', '≈5.2 YEARS'),
         ('NEPTUNE', 'neptune.png', 'neptune', '≈29 YEARS')]
def ladder(im, t, k):
    im.alpha_composite(BG)
    y0, dy = 600, 172
    for j, (nm, spr, key, val) in enumerate(RUNGS):
        y = y0 + j * dy; ap = ease(ramp(t, st('ladder') + j * 0.12, st('ladder') + j * 0.12 + 0.3))
        lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle((60, y - 70, 1020, y + 70), 30, fill=(20, 28, 55, int(200 * ap)))
        im.alpha_composite(lay)
        paste_c(im, scaled(spr, 150 if nm == 'SATURN' else 110), 150, y, ap)
        text(im, (250, y), nm, 52, WHITE, BLACK, anchor='lm', stroke=5, alpha=ap)
        if nm == 'EARTH':
            pul = 1.0 + (0.06 * _m.sin((t - st('earthlock')) * 6) if k in ('earthlock', 'tease') else 0)
            pill(im, 860, y, '?', int(60 * pul), (150, 100, 10), WHITE, ap)
        else:
            shown = t >= st(key) - 0.05
            if shown: text(im, (980, y), val, 50, GOLD, BLACK, anchor='rm', stroke=5, alpha=ease(ramp(t, st(key) - 0.05, st(key) + 0.2)))
    note(im, 'stopped dead at its average distance · fall to the Sun · icons not to scale', 1850)

# ------------------------------------------------------------------ the fall (to-scale distances)
SX, SY, PAU = 540, 1720, 1150.0       # Sun position, px per AU
DAY_ANCH = [(st('earthfall') - 0.1, 0.0), (st('venuscross') + 0.2, 41.16), (en('venuscross'), 43.0), (st('halfway') + 0.2, 52.84), (en('halfway'), 54.0),
            (st('mercurycross') + 0.2, 56.99), (en('mercurycross') + 0.3, 57.3)]
def model_day(t):
    xs, ys = zip(*DAY_ANCH); return float(np.interp(t, xs, ys))
def fall(im, t, k):
    im.alpha_composite(BG)
    for nm, a_, col in (('MERCURY', 0.387098, (200, 190, 180)), ('VENUS', 0.723332, (240, 210, 150)), ('EARTH', 1.0, (110, 170, 255))):
        ring(im, SX, SY, a_ * PAU, col, 0.45, 3)
        ly = SY - _m.sqrt((a_ * PAU) ** 2 - 380 ** 2) - 24
        text(im, (SX - 380, ly), nm + "'S ORBIT", 26, col, POP_B, stroke=4, alpha=0.9)
    paste_c(im, glow(60, (255, 170, 60), 2.0), SX, SY, 1.0)
    disc(im, SX, SY, max(RSUN / AU * PAU, 1.0), (255, 245, 210))
    text(im, (SX, SY + 60), 'SUN (to scale)', 30, GOLD, POP_B, stroke=4)
    d = model_day(t); r = r_at_day(d); ey = SY - r / AU * PAU
    for j in range(0, 40):
        yd = SY - PAU + j * 30
        if yd < ey - 20 and j % 2 == 0: line(im, (SX, yd), (SX, yd + 14), CYAN, 0.5, 4)
    paste_c(im, glow(40, (110, 170, 255), 2.0), SX, ey, 0.8); disc(im, SX, ey, 13, (120, 180, 255))
    text(im, (SX - 30, ey + 40), 'EARTH', 30, CYAN, BLACK, anchor='rm', stroke=4)
    # HUD
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle((640, 560, 1040, 830), 26, fill=(10, 14, 30, 210)); im.alpha_composite(lay)
    text(im, (670, 610), f'DAY {int(d)}', 50, WHITE, BLACK, anchor='lm', stroke=0)
    text(im, (670, 690), f'SPEED {v_at(r) / 1e3:,.0f} KM/S', 34, GOLD, POP_B, anchor='lm', stroke=0)
    text(im, (670, 760), f'SUNLIGHT ×{(AU / r) ** 2:,.1f}', 34, (255, 200, 120), POP_B, anchor='lm', stroke=0)
    note(im, 'time-lapse · distances to scale · Earth dot enlarged', 1872)

# ------------------------------------------------------------------ the Sun in the sky (angular size to scale; view 40° wide)
PXDEG = W / 40.0
_sky = np.zeros((H, W, 3), np.float32); _k = (yy / 1700).clip(0, 1)[..., None]
_sky += np.array([0.02, 0.02, 0.06]) * (1 - _k) + np.array([0.45, 0.22, 0.08]) * _k
_g = np.random.default_rng(4); _hz = 1640 + np.cumsum(_g.normal(0, 2.2, W)); _hz = _hz - _hz.mean() + 1650
_mask = (yy > _hz[None, :])[..., None]
SKY = Image.fromarray((np.clip(np.where(_mask, np.array([0.03, 0.025, 0.03]), _sky), 0, 1) * 255).astype(np.uint8)).convert('RGBA')
def sky(im, t, k):
    im.alpha_composite(SKY)
    if k == 'lastday': deg = 4.93; cy = 1150
    else:
        deg = 4.93 + (36.2 - 4.93) * ease(ramp(t, st('lasthour') - 0.1, st('lasthour') + 1.0)); cy = 1150 + 0 * deg
    D = deg * PXDEG
    paste_c(im, glow(int(D * 0.9 + 60), (255, 170, 60), 1.8), 540, cy, 0.9)
    paste_c(im, scaled('sun.png', D), 540, cy)
    # today's Sun for comparison, to scale (0.53°)
    dt = 0.533 * PXDEG; tx = 150 if k == 'lastday' else 120; ty = 1530
    disc(im, tx, ty, dt / 2 - 0.5, (255, 240, 200)); ring(im, tx, ty, dt / 2 + 9, GREY, 0.8, 2)
    text(im, (tx, ty + 50), "TODAY'S SUN", 26, GREY, POP_B, stroke=4)
    note(im, 'Sun sizes to scale in a view 40° wide · landscape is illustration', 1872)

# ------------------------------------------------------------------ NASA energy bars (to scale)
def nasa(im, t, k):
    im.alpha_composite(BG)
    u = ease(ramp(t, st('nasa') + 0.3, st('nasa') + 2.4)); base = 1700; full = 1050
    for x, val, nm, spr, col in ((330, 1, 'MARS', 'mars.png', (230, 110, 80)), (750, 55, 'SUN', 'sun.png', GOLD)):
        h = full * val / 55 * (u if val > 1 else 1)
        lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rectangle((x - 110, min(base - h + 1, base), x + 110, base), fill=tuple(col) + (235,)); im.alpha_composite(lay)
        paste_c(im, scaled(spr, 120), x, base - h - 90)
        text(im, (x, base + 50), nm, 48, WHITE, BLACK, stroke=5)
        text(im, (x, base - h - 190), '1×' if val == 1 else f'{int(round(55 * u))}×', 56, col, BLACK, stroke=5)
    note(im, 'energy to get there from Earth · NASA (bars to scale)', 1860)

STAGE = {'hook': 'approach', 'falling': 'orbit', 'sideways': 'orbit', 'stop': 'orbit', 'day1': 'day1', 'ladder': 'ladder', 'mercury': 'ladder', 'venus': 'ladder',
         'earthlock': 'ladder', 'mars': 'ladder', 'jupiter': 'ladder', 'saturn': 'ladder', 'neptune': 'ladder', 'tease': 'ladder', 'earthfall': 'fall',
         'venuscross': 'fall', 'halfway': 'fall', 'mercurycross': 'fall', 'lastday': 'sky', 'lasthour': 'sky', 'reveal': 'approach', 'speed': 'approach',
         'cancel': 'orbit', 'nasa': 'nasa', 'share': 'approach', 'ask': 'approach', 'loop': 'approach'}
FN = {'approach': approach, 'orbit': orbit, 'day1': day1, 'ladder': ladder, 'fall': fall, 'sky': sky, 'nasa': nasa}

TOPG = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), (np.clip(1 - np.arange(H) / 700, 0, 1) ** 1.2 * 190).astype(np.uint8)[:, None].repeat(W, 1)]), 'RGBA')
def hook_text(im, al):
    text(im, (540, 200), 'IF EARTH STOPPED ORBITING…', 50, GREY, BLACK, stroke=6, alpha=al)
    text(im, (540, 320), 'HOW LONG UNTIL', 96, WHITE, BLACK, stroke=9, alpha=al)
    text(im, (540, 435), 'WE HIT THE SUN?', 104, GOLD, BLACK, stroke=9, alpha=al)
    pill(im, 540, 580, 'ORBIT SPEED ≈67,000 MPH → 0', 40, (20, 80, 130), WHITE, al)

def frame(t):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 255)); k = KEYS[cur(t)]; i = KEYS.index(k)
    FN[STAGE[k]](im, t, k)
    if i > 0 and STAGE[KEYS[i - 1]] != STAGE[k]:
        u = ramp(t, st(k) - 0.08, st(k) + 0.17)
        if u < 1:
            prev = Image.new('RGBA', (W, H), (0, 0, 0, 255)); FN[STAGE[KEYS[i - 1]]](prev, t, KEYS[i - 1]); im = Image.blend(prev, im, ease(u))
    im.alpha_composite(TOPG)
    if k == 'hook':
        hook_text(im, 1.0)
    elif k == 'loop':
        b = ease(ramp(t, TOTAL - 0.5, TOTAL - 0.35)); a = ease(ramp(t, TOTAL - 0.35, TOTAL - 0.12))
        if b < 1:
            yb = headline(im, t, 'ask', y=230, size=92, col=WHITE);
            for j in range(1): pass
            im2 = im
        hook_text(im, a)
    else:
        col = GOLD if k in ('reveal', 'speed', 'nasa', 'mercurycross') else (CYAN if k in ('tease', 'earthlock') else WHITE)
        yb = headline(im, t, k, y=220, size=112 if k in ('reveal', 'tease', 'speed') else (80 if k == 'ask' else 92), col=col)
        subline(im, t, k, yb + 6, 34)
        if k == 'ask': pill(im, 540, 1650, 'COMMENT ONE WORD', 56, (30, 120, 60), WHITE, ease(ramp(t, st('ask'), st('ask') + 0.3)))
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
