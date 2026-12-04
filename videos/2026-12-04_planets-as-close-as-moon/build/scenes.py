"""Explorer Man Short (2026-12-04): every planet at the Moon's distance, to scale in our sky.
python3 scenes.py frame T out.jpg | info | video A B out.mp4
Sizes in the sky: every body's width in pixels = its angular diameter at 384,400 km (compute_output.txt) x the current
pixels-per-degree, the same factor used for the dashed MOON circle. Landscape, colours and surface detail are illustration.
Sun diagram: Moon-orbit radius and Sun radius to scale (695,700 : 384,400); Earth and Moon are enlarged dots."""
exec(open('base.py').read())

MOON_D = 0.518
DEG = {'moon_day.png': 0.518, 'mercury.png': 0.727, 'mars.png': 1.012, 'venus.png': 1.804, 'neptune.png': 7.37,
       'uranus.png': 7.61, 'jupiter.png': 21.07, 'saturn.png': 39.17}      # saturn.png sprite width = main-ring span
SAT_GLOBE = 17.82
BODY = {'hook': 'jupiter.png', 'widest': 'jupiter.png', 'rule': 'moon_day.png', 'mercury': 'mercury.png', 'mars': 'mars.png',
        'venus': 'venus.png', 'neptune': 'neptune.png', 'uranus': 'uranus.png', 'jupiter': 'jupiter.png', 'twofists': 'jupiter.png',
        'area': 'jupiter.png', 'mass': 'jupiter.png', 'tease': 'jupiter.png', 'saturn': 'saturn.png', 'rings': 'saturn.png',
        'fourfists': 'saturn.png', 'sun': None, 'share': 'saturn.png', 'ask': 'saturn.png', 'loop': 'jupiter.png'}
PPD = {'hook': 42, 'widest': 42, 'rule': 560, 'mercury': 500, 'mars': 380, 'venus': 260, 'neptune': 80, 'uranus': 78,
       'jupiter': 42, 'twofists': 42, 'area': 42, 'mass': 42, 'tease': 42, 'saturn': 42, 'rings': 25.5, 'fourfists': 25.5,
       'sun': 25.5, 'share': 25.5, 'ask': 25.5, 'loop': 42}
RATIO = {'mercury': '≈1.4×', 'mars': '≈2×', 'venus': '≈3.5×', 'neptune': '≈14×', 'uranus': '≈15×', 'jupiter': '≈40×',
         'hook': '≈40×', 'widest': '≈40×', 'twofists': '≈40×', 'area': '≈40×', 'mass': '≈40×', 'tease': '≈40×', 'loop': '≈40×',
         'saturn': '≈34×', 'rings': '≈75×', 'fourfists': '≈75×', 'share': '≈75×', 'ask': '≈75×', 'rule': '1×'}
RUNGS = [('MERCURY', 'mercury'), ('MARS', 'mars'), ('VENUS', 'venus'), ('NEPTUNE', 'neptune'), ('URANUS', 'uranus'),
         ('JUPITER', 'jupiter'), ('SATURN', 'saturn'), ('THE SUN', 'sun')]
CY = 1060; HZ = 1560
SKY_KEYS = [k for k in KEYS if k not in ('cant', 'reveal', 'orbit')]

def ppd_at(t):
    i = cur(t); k = KEYS[i]
    if k not in PPD: return 25.5
    if i == 0: return PPD[k]
    pk = KEYS[i - 1]; p0 = PPD.get(pk, PPD[k]); u = ease(ramp(t, st(k) - 0.05, st(k) + 0.65))
    return math.exp(lerp(math.log(p0), math.log(PPD[k]), u))

# ---------------------------------------------------------------- sky backdrop and horizon (illustration)
def make_sky():
    a = np.zeros((H, W, 3), np.float32); k = (yy / HZ).clip(0, 1)[..., None]
    a += np.array([0.005, 0.01, 0.035]) * (1 - k) + np.array([0.03, 0.07, 0.13]) * k
    a += np.exp(-(((yy - HZ) / 260) ** 2))[..., None] * np.array([0.05, 0.08, 0.12])
    r = np.random.default_rng(4)
    for _ in range(1500):
        x, y = r.integers(0, W), r.integers(0, HZ); a[y, x] += r.uniform(0.1, 0.8) * (1 - 0.7 * y / HZ)
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).convert('RGBA')
SKY = make_sky()
def make_land():
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); r = np.random.default_rng(9)
    xs = np.arange(0, W + 9, 8); ys = HZ + 25 * np.sin(xs / 170) + 14 * np.sin(xs / 61 + 1) + 8
    d.polygon([(0, H)] + list(zip(xs.tolist(), ys.tolist())) + [(W, H)], fill=(4, 6, 10, 255))
    for x in list(r.integers(0, 260, 7)) + list(r.integers(820, W, 7)):
        h = r.integers(50, 130); y0 = HZ + 25 * math.sin(x / 170) + 14
        for j in range(5):
            w_ = (5 - j) * h * 0.09; d.polygon([(x - w_, y0 - j * h * 0.18), (x + w_, y0 - j * h * 0.18), (x, y0 - (j + 1.6) * h * 0.18 - 8)], fill=(4, 6, 10, 255))
    return lay
LAND = make_land()
TOPG = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), (np.clip(1 - np.arange(H) / 700, 0, 1) ** 1.3 * 190).astype(np.uint8)[:, None].repeat(W, 1)]), 'RGBA')

def dashed_circle(im, cx, cy, r, col, alpha=1.0, n=40, width=4):
    if alpha <= 0 or r < 2: return
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    n = max(8, min(n, int(r / 3)))
    for i in range(n):
        a0 = 360 * i / n; d.arc((cx - r, cy - r, cx + r, cy + r), a0, a0 + 360 / n * 0.55, fill=tuple(col) + (int(255 * alpha),), width=width)
    im.alpha_composite(lay)
def line(im, p, q, col, alpha=1.0, width=5):
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).line((p, q), fill=tuple(col) + (int(255 * alpha),), width=width); im.alpha_composite(lay)
def disc(im, cx, cy, r, col, alpha):
    if alpha <= 0 or r <= 0.5: return
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).ellipse((cx - r, cy - r, cx + r, cy + r), fill=tuple(col) + (int(255 * alpha),)); im.alpha_composite(lay)
GLOWC = {}
def glow(r, col, p=2.0):
    key = (r, col, p)
    if key not in GLOWC:
        n = 2 * r; y, x = np.mgrid[0:n, 0:n]; dd = np.sqrt((x - r) ** 2 + (y - r) ** 2) / r
        GLOWC[key] = Image.fromarray(np.dstack([np.full((n, n), c, np.uint8) for c in col] + [(np.clip(1 - dd, 0, 1) ** p * 255).astype(np.uint8)]), 'RGBA')
    return GLOWC[key]

def aadisc(im, cx, cy, r, col, ss=8):
    n = int(2 * r + 6); lay = Image.new('L', (n * ss, n * ss), 0); c = n * ss / 2
    fx, fy = cx - int(cx), cy - int(cy)
    ImageDraw.Draw(lay).ellipse((c + fx * ss - r * ss, c + fy * ss - r * ss, c + fx * ss + r * ss, c + fy * ss + r * ss), fill=255)
    a = lay.resize((n, n), Image.LANCZOS); spr = Image.new('RGBA', (n, n), tuple(col) + (255,)); spr.putalpha(a)
    im.alpha_composite(spr, (int(cx) - n // 2, int(cy) - n // 2))

def layout(name, ppd):
    """centre of the body and of the MOON marker"""
    Rb = DEG[name] * ppd / 2; rm = MOON_D * ppd / 2
    if name == 'saturn.png': return (540, CY), (95, CY - 330)
    if name == 'moon_day.png': return (540, CY), (540, CY)
    cx = max(560, W - 60 - Rb) if Rb < 470 else 540 + 38
    mx = max(rm + 40, cx - Rb - 55 - rm); my = CY if rm > 40 else CY - Rb * 0.55
    return (cx, CY), (mx, my)

def bracket(im, x0, x1, y, label, col=GOLD, alpha=1.0):
    if alpha <= 0: return
    line(im, (x0, y), (x1, y), col, alpha, 6); line(im, (x0, y - 22), (x0, y + 22), col, alpha, 6); line(im, (x1, y - 22), (x1, y + 22), col, alpha, 6)
    text(im, ((x0 + x1) / 2, y + 48), label, 32, col, POP_B, stroke=5, alpha=alpha)

def sky(im, t, k):
    im.alpha_composite(SKY); ppd = ppd_at(t); i = KEYS.index(k)
    names = [(BODY.get(k), 1.0)]
    if i > 0 and BODY.get(KEYS[i - 1]) != BODY.get(k):
        u = ease(ramp(t, st(k) - 0.05, st(k) + 0.35)); names = [(BODY.get(KEYS[i - 1]), 1 - u), (BODY.get(k), u)]
    if k == 'loop':   # crossfade Saturn -> Jupiter frame-1 composition
        u = ease(ramp(t, st('loop') - 0.1, TOTAL - 0.35)); names = [('saturn.png', 1 - u), ('jupiter.png', u)]
        ppd = math.exp(lerp(math.log(25.5), math.log(42), u))
    marker = None
    for nm, a in names:
        if not nm or a <= 0.01: continue
        (cx, cy), (mx, my) = layout(nm, ppd)
        if nm == 'saturn.png' or nm == 'jupiter.png': paste_c(im, glow(int(DEG[nm] * ppd * 0.62), (120, 140, 190), 2.5), cx, cy, 0.22 * a)
        paste_c(im, scaled(nm, DEG[nm] * ppd), cx, cy, a)
        if a >= 0.5: marker = (mx, my, nm, cx, cy)
    if k == 'saturn':   # Jupiter's width as a ghost ring around Saturn's globe
        dashed_circle(im, 540, CY, DEG['saturn.png'] * ppd * 120536 / 273550 * 142984 / 120536 / 2, (255, 210, 150), 0.7 * ease(ramp(t, st(k) + 0.3, st(k) + 0.7)), 70, 4)
        text(im, (540, CY - DEG['saturn.png'] * ppd * 142984 / 273550 / 2 - 30), "JUPITER'S WIDTH", 30, (255, 210, 150), POP_B, stroke=4, alpha=0.9)
    im.alpha_composite(LAND)
    if marker and k != 'sun':
        mx, my, nm, cx, cy = marker; rm = MOON_D * ppd / 2
        if nm != 'moon_day.png':
            if rm > 25: paste_c(im, scaled('moon_day.png', 2 * rm), mx, my, 0.95)
            else: aadisc(im, mx, my, rm, (225, 225, 220))
        if rm >= 30: dashed_circle(im, mx, my, rm + 3, (255, 255, 255), 0.95, 40, 4)
        else: line(im, (mx, my + rm + 6), (mx, my + rm + 22), WHITE, 0.9, 2)
        text(im, (mx, my + rm + 44), 'MOON', 30, WHITE, POP_B, stroke=5)
    if k == 'sun':
        rm = MOON_D * ppd / 2; aadisc(im, 540, CY - 200, rm, (225, 225, 220)); line(im, (540, CY - 200 + rm + 6), (540, CY - 200 + rm + 22), WHITE, 0.9, 2)
        text(im, (540, CY - 200 + rm + 44), 'MOON', 30, WHITE, POP_B, stroke=5)
        text(im, (540, CY + 60), '?', 260, GOLD, alpha=ease(ramp(t, st('sun') + 0.5, st('sun') + 0.8)))
    # ---- overlays
    if k == 'twofists':
        x0 = 578 - DEG['jupiter.png'] * 42 / 2; f = 10 * 42
        for j in range(2):
            a = ease(ramp(t, st(k) + 0.4 + 0.5 * j, st(k) + 0.7 + 0.5 * j)); bracket(im, x0 + j * f + 4, x0 + (j + 1) * f - 4, CY + 40, f'FIST {j + 1} ≈10°', GOLD, a)
    if k == 'area':
        a = ease(ramp(t, st(k), st(k) + 0.4)); n = int(1600 * ease(ramp(t, st(k) + 0.2, st(k) + 2.0)))
        pill(im, 540, 1470, '≈1,600 FULL MOONS OF SKY' if n >= 1600 else f'{n:,} FULL MOONS OF SKY', 44, (110, 70, 15), WHITE, a)
    if k == 'rings':
        bracket(im, 540 - DEG['saturn.png'] * 25.5 / 2, 540 + DEG['saturn.png'] * 25.5 / 2, CY + 250, 'MAIN RINGS · 273,550 km EDGE TO EDGE', CYAN, ease(ramp(t, st(k) + 0.5, st(k) + 0.9)))
    if k == 'fourfists':
        x0 = 540 - 2 * 10 * 25.5
        for j in range(4):
            a = ease(ramp(t, st(k) + 0.2 + 0.3 * j, st(k) + 0.45 + 0.3 * j)); bracket(im, x0 + j * 255 + 3, x0 + (j + 1) * 255 - 3, CY + 250, f'FIST {j + 1}', GOLD, a)
        a = ease(ramp(t, st(k) + 1.6, st(k) + 2.0)); top = 700; L = HZ - top
        if a > 0:
            line(im, (1064, HZ), (1064, top), GREY, a, 8); line(im, (1064, HZ), (1064, HZ - L * 39.2 / 90), GOLD, a, 14)
            text(im, (1000, top - 30), 'OVERHEAD 90°', 28, GREY, POP_B, anchor='rm', stroke=4, alpha=a)
            text(im, (1040, HZ - L * 39.2 / 90 + 40), 'RINGS ≈39°', 30, GOLD, POP_B, anchor='rm', stroke=4, alpha=a)
    # ---- HUD
    if k in RATIO and k not in ('rule', 'loop'):
        pill(im, 540, 1700, f'{RATIO[k]} THE MOON\'S WIDTH', 46, (20, 40, 85), WHITE, 1.0)
    if k in ('loop',): pill(im, 540, 1700, '≈40× THE MOON\'S WIDTH', 46, (20, 40, 85), WHITE, ease(ramp(t, TOTAL - 0.6, TOTAL - 0.3)))
    if k not in ('hook', 'loop'):
        lit = max([j for j, (_, kk) in enumerate(RUNGS) if kk in KEYS and st(kk) <= t + 0.05] + [-1])
        xs = np.linspace(80, 1000, len(RUNGS))
        for j, (nm, kk) in enumerate(RUNGS):
            shown = nm if j <= lit else '?'; c = GOLD if j == lit else (WHITE if j < lit else GREY)
            text(im, (xs[j], 1810), shown, 27 if j <= lit else 34, c, POP_B, stroke=4, alpha=1.0 if j <= lit else 0.7)
        text(im, (540, 1860), 'sizes in the sky to scale · scene is illustration', 24, GREY, POP_B, stroke=4, alpha=0.85)
    if k == 'hook':
        text(im, (540, 1860), 'sizes in the sky to scale · scene is illustration', 24, GREY, POP_B, stroke=4, alpha=0.85)

# ---------------------------------------------------------------- Sun diagram
E = (360, 1080); R0 = 175; RS = R0 * 695700 / 384400
def diagram(im, t, k):
    im.alpha_composite(BG)
    mo = (E[0] + R0, E[1])
    if k == 'cant': sc_, scx = 0.12, mo[0]
    elif k == 'reveal': sc_, scx = lerp(0.12, 1.0, ease(ramp(t, st('reveal') - 0.1, st('reveal') + 0.5))), mo[0]
    else: sc_, scx = 1.0, lerp(mo[0], E[0], ease(ramp(t, st('orbit'), st('orbit') + 1.2)))
    rs = RS * sc_
    paste_c(im, glow(int(rs * 1.35), (255, 150, 40), 2.2), scx, E[1], 0.8)
    paste_c(im, scaled('sun.png', 2 * rs), scx, E[1], 0.97)
    dashed_circle(im, E[0], E[1], R0, (140, 220, 255), 1.0, 60, 5)
    disc(im, mo[0], mo[1], 11, (225, 225, 220), 1.0); text(im, (mo[0] + (0 if k != 'cant' else 0), mo[1] - 40), 'MOON', 30, WHITE, POP_B, stroke=5)
    disc(im, E[0], E[1], 16, (60, 140, 255), 1.0); disc(im, E[0] - 4, E[1] - 4, 7, (120, 200, 255), 1.0)
    text(im, (E[0], E[1] + 46), 'EARTH · YOU', 30, WHITE, POP_B, stroke=5)
    if k == 'cant': text(im, (mo[0] + 120, mo[1] + 70), 'THE SUN, SHRUNK', 28, GOLD, POP_B, stroke=4)
    if k in ('reveal', 'orbit'):
        a = ease(ramp(t, st('reveal') + 0.4, st('reveal') + 0.8)); pill(im, 540, 1620, 'SUN RADIUS 695,700 km  >  MOON 384,400 km AWAY', 32, (120, 70, 10), WHITE, a)
    text(im, (540, 1860), 'Sun shown shrunk · Earth and Moon dots enlarged' if k == 'cant' else 'Moon orbit & Sun to scale · Earth and Moon dots enlarged', 26, GREY, POP_B, stroke=4, alpha=0.85)

def frame(t):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 255)); k = KEYS[cur(t)]
    if k in ('cant', 'reveal', 'orbit'): diagram(im, t, k)
    else: sky(im, t, k)
    im.alpha_composite(TOPG)
    if k == 'hook' or (k == 'loop' and t > TOTAL - 0.55):
        al = 1.0 if k == 'hook' else ease(ramp(t, TOTAL - 0.55, TOTAL - 0.3))
        text(im, (540, 200), 'IF JUPITER WERE', 86, WHITE, alpha=al)
        text(im, (540, 305), 'AS CLOSE AS THE MOON', fit('AS CLOSE AS THE MOON', 86, 1010), WHITE, alpha=al)
        text(im, (540, 470), '≈40× WIDER', fit('≈40× WIDER', 200, 1010), GOLD, alpha=al)
        text(im, (540, 600), 'than the Moon · both 384,400 km away · sizes to scale', 32, GREY, POP_B, stroke=4, alpha=al)
    elif k == 'loop':
        yb = headline(im, t, 'ask', y=220, size=96, col=WHITE); subline(im, t, 'ask', yb + 6, 34)
        a = 1 - ease(ramp(t, TOTAL - 0.65, TOTAL - 0.55))
        if a > 0: im.alpha_composite(Image.new('RGBA', (W, 1), (0, 0, 0, 0)))
    else:
        col = GOLD if k in ('reveal', 'rings', 'jupiter', 'area', 'orbit') else (CYAN if k in ('tease', 'widest') else WHITE)
        yb = headline(im, t, k, y=210, size=112 if k == 'reveal' else 92, col=col)
        subline(im, t, k, yb + 6, 32)
    if k == 'ask':
        pill(im, 540, 1560, 'COMMENT ONE WORD 👇'.replace(' 👇', ''), 56, (30, 140, 70), WHITE, ease(ramp(t, st('ask'), st('ask') + 0.3)))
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
