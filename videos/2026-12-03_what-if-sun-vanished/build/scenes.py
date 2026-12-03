"""Explorer Man Short (2026-12-03): What If the Sun Vanished? (What If #7)
python3 scenes.py frame T out.jpg | info | video A B out.mp4
Numbers from ../facts.md / ../compute_output.txt. Body sizes are illustrations; the pivot/setup map has DISTANCES to scale (Sun–Earth 1 AU, Sun–Saturn 9.54 AU)."""
exec(open('base.py').read())

GLOWC = {}
def glow(r, col, p=2.0):
    key = (r, col, p)
    if key not in GLOWC:
        n = 2 * r; y, x = np.mgrid[0:n, 0:n]; d = np.sqrt((x - r) ** 2 + (y - r) ** 2) / r
        a = np.clip(1 - d, 0, 1) ** p
        GLOWC[key] = Image.fromarray(np.dstack([np.full((n, n), c, np.uint8) for c in col] + [(a * 255).astype(np.uint8)]), 'RGBA')
    return GLOWC[key]

def body(name, w): return scaled(name, w)

def dashed_circle(im, cx, cy, r, col, alpha=1.0, n=48, width=5):
    if alpha <= 0: return
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(n):
        a0 = 360 * i / n; d.arc((cx - r, cy - r, cx + r, cy + r), a0, a0 + 360 / n * 0.55, fill=tuple(col) + (int(255 * alpha),), width=width)
    im.alpha_composite(lay)

def ring(im, cx, cy, r, col, alpha, width=8):
    if alpha <= 0 or r <= 1: return
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=tuple(col) + (int(255 * alpha),), width=width); im.alpha_composite(lay)

def disc(im, cx, cy, r, col, alpha):
    if alpha <= 0 or r <= 1: return
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).ellipse((cx - r, cy - r, cx + r, cy + r), fill=tuple(col) + (int(255 * alpha),)); im.alpha_composite(lay)

def line(im, p, q, col, alpha=1.0, width=6, dash=None):
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); c = tuple(col) + (int(255 * alpha),)
    if dash:
        L = math.hypot(q[0] - p[0], q[1] - p[1]); n = int(L / dash)
        for i in range(0, n, 2):
            a, b = i / n, min(1, (i + 1) / n)
            d.line(((lerp(p[0], q[0], a), lerp(p[1], q[1], a)), (lerp(p[0], q[0], b), lerp(p[1], q[1], b))), fill=c, width=width)
    else: d.line((p, q), fill=c, width=width)
    im.alpha_composite(lay)

def hud_pill(im, s, alpha=1.0, y=1770, bg=(20, 40, 80)):
    pill(im, 540, y, s, 44, bg, WHITE, alpha)

# ------------------------------------------------------------- timing helpers
TV = 0.30                       # moment the Sun vanishes (just after frame 1)
TD = st('dark') + 0.1           # moment the last sunlight reaches Earth (daytime goes dark)
LIGHT_S = 492                   # ≈8 min 12 s in early December (compute_output: 8 min 11.9 s)
def clock(t):
    if t < TV: return None
    s = LIGHT_S * min(1, (t - TV) / (TD - TV)); return f"SUN GONE  +{int(s // 60)}:{int(s % 60):02d}"

S0 = (540, 1120)                # Sun on the orbit map
R_ORB = 360
def earth_angle(t): return math.radians(-120 + 25 * min(t, TD) / TD)   # slow orbit (time sped up), below the Sun
def earth_on_orbit(t):
    a = earth_angle(t); return S0[0] + R_ORB * math.cos(a), S0[1] - R_ORB * math.sin(a)

# ------------------------------------------------------------- scene A: orbit map (hook → straight → speed), and share/ask/loop
def scene_map(im, t, k):
    loopmode = t >= st('share') - 0.05
    if loopmode:   # back to the frame-1 picture so the video loops
        sun_a = 1.0 if t < TOTAL - 0.45 else lerp(1.0, 0.6, ramp(t, TOTAL - 0.45, TOTAL)); front = 0; dark = 0
        ex, ey = earth_on_orbit(0); dd = 0; e_night = 0
    else:
        sun_a = 0.6 * (1 - ease(ramp(t, 0.0, TV)))          # frame 1: the Sun mid-vanish
        front = R_ORB * min(1.0, max(0, (t - TV) / (TD - TV)))
        dark = ease(ramp(t, TD - 0.1, TD + 0.4))
        e_night = dark
        if t < st('straight'): ex, ey = earth_on_orbit(t); dd = 0
        else:
            a = earth_angle(TD); x0, y0 = earth_on_orbit(TD); dx, dy = -math.sin(a), -math.cos(a)  # screen tangent (counter-clockwise)
            dd = 260 * ease(ramp(t, st('straight') + 0.4, nx('speed') - 0.2)); ex, ey = x0 + dx * dd, y0 + dy * dd
    # dim whole sky when dark
    if dark > 0: disc(im, 540, 960, 2400, (0, 0, 0), 0.35 * dark)
    # orbit
    orb_alpha = 0.55 if t < st('straight') or loopmode else 0.35
    dashed_circle(im, S0[0], S0[1], R_ORB, (120, 150, 200), orb_alpha, 90, 4)
    if st('straight') <= t < st('share') - 0.05:
        a = earth_angle(TD); x0, y0 = earth_on_orbit(TD); dx, dy = -math.sin(a), -math.cos(a)
        line(im, (x0, y0), (x0 + dx * 1200, y0 + dy * 1200), GOLD, 0.8 * ease(ramp(t, st('straight'), st('straight') + 0.4)), 6, dash=18)
        text(im, (S0[0], S0[1] - R_ORB - 40), 'OLD ORBIT', 34, (150, 170, 210), POP_B, stroke=4, alpha=ease(ramp(t, st('straight') + 0.6, st('straight') + 1.0)))
    # "dark bubble": sunlight already stopped inside `front`; light still in transit outside
    if 0 < front and not loopmode:
        disc(im, S0[0], S0[1], front, (0, 0, 0), 0.55 * (1 - dark))
        ring(im, S0[0], S0[1], front, (255, 210, 110), 0.9 * (1 - dark), 9)
        if front > 120 and t < st('gravity'):
            text(im, (S0[0], S0[1] - front - 34), 'LAST SUNLIGHT', 32, GOLD, POP_B, stroke=4, alpha=1 - dark)
        ga = ease(ramp(t, st('gravity'), st('gravity') + 0.3)) * (1 - dark)
        if ga > 0:
            for j in range(3):
                ring(im, S0[0], S0[1], max(2, front - 14 * j), (90, 215, 255), ga * (0.9 - 0.25 * j), 5)
            text(im, (S0[0], S0[1] - front - 34), 'GRAVITY STOPS HERE TOO', 32, CYAN, POP_B, stroke=4, alpha=ga)
    # Sun
    if sun_a > 0:
        paste_c(im, glow(320, (255, 170, 60), 2.2), *S0, 0.85 * sun_a); paste_c(im, body('sun.png', 210), *S0, sun_a)
    if not loopmode and t >= 0.0:
        dashed_circle(im, S0[0], S0[1], 105, (255, 200, 120), 0.9 * ease(ramp(t, 0.0, TV + 0.1)) * (1 - dark * 0.5), 32, 5)
        text(im, (S0[0], S0[1]), '?', 90, (255, 210, 140), alpha=0.85 * ease(ramp(t, TV, TV + 0.3)) * (1 - dark))
    # Earth + Moon
    ew = 120
    if e_night < 1: paste_c(im, sp(('flip', ew), lambda: body('earth_day.png', ew).transpose(Image.FLIP_LEFT_RIGHT)), ex, ey, 1 - e_night if not loopmode else 1)
    if e_night > 0 and not loopmode: paste_c(im, body('earth_night.png', ew), ex, ey, e_night)
    if not loopmode and st('moon') - 0.1 <= t < st('share') - 0.05:
        mx, my = ex - 8, ey + 96; mn = ease(ramp(t, st('moon') + 1.6, st('moon') + 2.2))
        paste_c(im, body('moon_day.png', 40), mx, my, 1 - mn); paste_c(im, body('moon_night.png', 40), mx, my, mn)
        if k == 'moon': ring(im, mx, my, 34, GOLD, 0.9 * (1 - mn), 4)
    if dd > 0:  # speed lines behind Earth
        a = earth_angle(TD); dx, dy = -math.sin(a), -math.cos(a)
        for j in range(5):
            o = (j - 2) * 22; px, py = ex - dx * 80 + dy * o, ey - dy * 80 - dx * o
            line(im, (px, py), (px - dx * (90 + 30 * (j % 2)), py - dy * (90 + 30 * (j % 2))), (200, 220, 255), 0.5, 4)
    text(im, (540, 1640), 'illustration · not to scale · time sped up', 30, GREY, POP_B, stroke=4, alpha=0.8)
    c = clock(t)
    if c and not loopmode and t < st('straight'): hud_pill(im, c if t < TD else 'SUN GONE  +≈8 MIN', 1.0, bg=(90, 30, 20) if t >= TD else (20, 40, 80))
    if k == 'speed': hud_pill(im, 'AVG 29.78 km/s  ·  ≈107,000 km/h', ease(ramp(t, st('speed'), st('speed') + 0.25)), bg=(110, 70, 10))

# ------------------------------------------------------------- scene B: Earth close-up (perday → freeze)
def scene_earth(im, t, k):
    cx, cy = 540, 1160
    tw = 0.03 * math.sin(t * 3)
    if k == 'perday':
        u = ease(ramp(t, st('perday') + 0.2, nx('perday') - 0.4))
        x0 = 120; seg = 120
        ew = 90; paste_c(im, body('earth_night.png', ew), x0, cy, 1)
        for i in range(7):
            frac = min(1, max(0, u * 6.7 - i))
            if frac <= 0: break
            line(im, (x0 + 50 + i * seg, cy), (x0 + 50 + (i + frac) * seg, cy), CYAN if i % 2 == 0 else (60, 160, 220), 1, 12)
            if frac >= 1 or i == 6: text(im, (x0 + 50 + (i + 0.5) * seg, cy + 52), str(i + 1), 34, WHITE, POP_B, stroke=4)
        text(im, (540, cy + 140), 'each segment = the Earth–Moon distance (384,400 km)', 30, GREY, POP_B, stroke=4)
        text(im, (540, cy + 185), 'Earth not to scale', 30, GREY, POP_B, stroke=4)
        hud_pill(im, '≈2.6 MILLION KM PER DAY', ease(ramp(t, st('perday') + 0.6, st('perday') + 0.9)), bg=(20, 70, 120))
        return
    ew = 420
    zoom = 1 + 0.06 * ramp(t, st('moonstays'), nx('freeze'))
    ew = int(ew * zoom)
    paste_c(im, glow(330, (70, 120, 200), 2.5), cx, cy, 0.25)
    text(im, (540, 1640), 'illustration · not to scale', 30, GREY, POP_B, stroke=4, alpha=0.8)
    ang = (t - st('moonstays')) * 0.9 + 0.6; r = ew * 0.75; mxy = (cx + r * math.cos(ang), cy + r * 0.35 * math.sin(ang)); moon_on = k in ('moonstays', 'tease', 'plants', 'freeze')
    if moon_on and math.sin(ang) < 0: paste_c(im, body('moon_night.png', 70), *mxy, 1)
    paste_c(im, body('earth_night.png', ew), cx, cy, 1)
    if k == 'freeze':
        fr = ease(ramp(t, st('freeze') + 0.3, nx('freeze') - 0.2))
        frost = sp(('frost', ew), lambda: Image.new('RGBA', body('earth_night.png', ew).size, (215, 235, 255, 0)))
        a = body('earth_night.png', ew).getchannel('A').point(lambda v: int(v * 0.55))
        f2 = Image.new('RGBA', a.size, (200, 225, 255, 255)); f2.putalpha(a); paste_c(im, f2, cx, cy, fr)
        # thermometer
        tx, ty0, ty1 = 930, 760, 1500; ImageDraw.Draw(im).rounded_rectangle((tx - 26, ty0, tx + 26, ty1), 26, outline=WHITE, width=5)
        lvl = lerp(ty0 + 160, ty0 + 520, fr); zero = ty0 + 400
        ImageDraw.Draw(im).rounded_rectangle((tx - 14, lvl, tx + 14, ty1 - 12), 14, fill=(90, 190, 255) if lvl > zero else (255, 120, 80))
        line(im, (tx - 50, zero), (tx + 50, zero), WHITE, 1, 4); text(im, (tx - 130, zero), '0 °C', 34, WHITE, POP_B, stroke=4)
        text(im, (tx - 130, zero + 42), '32 °F', 28, GREY, POP_B, stroke=4)
    # Moon orbiting Earth (moonstays onward)
    if k in ('moonstays', 'tease', 'plants', 'freeze'):
        ang = (t - st('moonstays')) * 0.9 + 0.6; r = ew * 0.75
        mx, my = cx + r * math.cos(ang), cy + r * 0.35 * math.sin(ang)
        if math.sin(ang) >= 0: paste_c(im, body('moon_night.png', 70), mx, my, 1)
        if k == 'moonstays': ring(im, mx, my, 50, CYAN, 0.8, 4)
    if k == 'tease':
        # a dot of light in the night sky (the answer comes later)
        p = 0.6 + 0.4 * math.sin(t * 6)
        paste_c(im, glow(40, (255, 220, 150), 1.5), 860, 820, p); text(im, (860, 760), '?', 70, GOLD, alpha=ease(ramp(t, st('tease') + 0.6, st('tease') + 1.0)))
    if k == 'plants':
        u = ease(ramp(t, st('plants') + 0.4, nx('plants') - 0.2))
        col = (int(lerp(70, 120, u)), int(lerp(200, 95, u)), int(lerp(80, 40, u)))
        lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); lx, ly = 210, 860
        pts = [(lx + 90 * math.sin(math.pi * s) * (1 if j == 0 else -1) * 0.55 + 0, ly - 170 * s) for j in (0, 1) for s in ([i / 20 for i in range(21)] if j == 0 else [1 - i / 20 for i in range(21)])]
        d.polygon(pts, fill=col + (255,)); d.line(((lx, ly + 30), (lx, ly - 170)), fill=(30, 50, 25, 255), width=6)
        im.alpha_composite(lay); text(im, (lx, ly + 75), 'NO LIGHT = NO FOOD', 30, WHITE, POP_B, stroke=4)

# ------------------------------------------------------------- scene C: to-scale distance map + Saturn (pivot → after)
SUNP = (540, 720); AUPX = 90          # distances to scale: 1 AU = 90 px; Saturn 9.54 AU
EP = (SUNP[0], SUNP[1] + 1.0 * AUPX); SATP = (SUNP[0], SUNP[1] + 9.54 * AUPX)
def scene_map2(im, t, k):
    dashed_circle(im, *SUNP, 26, (255, 200, 120), 0.9, 16, 4); text(im, (SUNP[0] - 120, SUNP[1]), 'SUN (GONE)', 30, (255, 200, 140), POP_B, stroke=4)
    paste_c(im, body('earth_night.png', 34), *EP); text(im, (EP[0] - 100, EP[1]), 'EARTH', 30, CYAN, POP_B, stroke=4)
    line(im, (SUNP[0], SUNP[1] + 30), (SATP[0], SATP[1] - 70), (110, 130, 170), 0.6, 3, dash=10)
    sw = 230; paste_c(im, glow(170, (255, 220, 160), 2), *SATP, 0.25); paste_c(im, body('saturn.png', sw), *SATP)
    text(im, (SATP[0] + 200, SATP[1]), 'SATURN', 32, GOLD, POP_B, stroke=4)
    text(im, (540, 1790), 'distances to scale (Saturn ≈ 9.5× farther than Earth) · sizes are not', 28, GREY, POP_B, stroke=4)
    if k == 'setup':
        a, b = st('setup') + 0.2, st('setup') + 2.8; c_, d_ = b + 0.1, nx('setup') - 0.1
        u = ease(ramp(t, a, b)); v = ease(ramp(t, c_, d_))
        if u > 0:
            py = lerp(SUNP[1] + 30, SATP[1] - 80, u); line(im, (SUNP[0] - 6, SUNP[1] + 30), (SUNP[0] - 6, py), GOLD, 0.9, 8)
            paste_c(im, glow(36, (255, 230, 150)), SUNP[0] - 6, py, 1)
            text(im, (SUNP[0] - 190, (SUNP[1] + SATP[1]) / 2), '≈80 MIN', 50, GOLD, alpha=u)
        if v > 0:
            px = SUNP[0] + 26; py = lerp(SATP[1] - 80, EP[1] + 20, v); line(im, (px, SATP[1] - 80), (px, py), (255, 240, 200), 0.9, 6)
            paste_c(im, glow(30, (255, 245, 210)), px, py, 1)
            text(im, (SUNP[0] + 200, (SUNP[1] + SATP[1]) / 2 + 60), 'THEN BACK', 44, WHITE, alpha=v)

def scene_saturn(im, t, k):
    s = 1 + 0.05 * ramp(t, st('reveal'), nx('after'))
    sw = int(860 * s); cx, cy = 540, 1150
    paste_c(im, glow(520, (255, 215, 150), 2.4), cx, cy, 0.35 + 0.1 * math.sin(t * 4))
    paste_c(im, body('saturn.png', sw), cx, cy)
    text(im, (540, 1790), 'illustration', 30, GREY, POP_B, stroke=4, alpha=0.8)
    pa = ease(ramp(t, st('reveal') + 0.4, st('reveal') + 0.8))
    if k == 'reveal': hud_pill(im, '≥ 2.2 HOURS AFTER OUR SKY GOES DARK', pa, y=1680, bg=(120, 80, 10))
    if k == 'after':
        dashed_circle(im, 160, 760, 60, (255, 200, 120), 0.9, 24, 5); text(im, (160, 860), 'THE SUN: GONE', 30, (255, 200, 140), POP_B, stroke=4)
        line(im, (220, 790), (cx - 300, cy - 120), (255, 230, 160), 0.7, 4, dash=14)

# ------------------------------------------------------------- main
TOPG = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), (np.clip(1 - np.arange(H) / 760, 0, 1) ** 1.3 * 200).astype(np.uint8)[:, None].repeat(W, 1)]), 'RGBA')
MAP_KEYS = ('hook', 'light', 'gravity', 'orbit', 'dark', 'moon', 'straight', 'speed', 'share', 'ask', 'loop')
EARTH_KEYS = ('perday', 'moonstays', 'tease', 'plants', 'freeze')
def frame(t):
    im = BG.copy(); k = KEYS[cur(t)]
    if k in MAP_KEYS: scene_map(im, t, k)
    elif k in EARTH_KEYS: scene_earth(im, t, k)
    elif k in ('pivot', 'setup'): scene_map2(im, t, k)
    else: scene_saturn(im, t, k)
    im.alpha_composite(TOPG)
    if k in ('hook',) or (k == 'loop'):
        text(im, (540, 215), 'IF THE SUN VANISHED', 84, WHITE)
        text(im, (540, 320), "YOU WOULDN'T KNOW FOR", fit("YOU WOULDN'T KNOW FOR", 70, 1000), GREY)
        text(im, (540, 470), '≈8 MINUTES', fit('≈8 MINUTES', 190, 1010), GOLD)
        if k == 'hook': text(im, (540, 600), 'a thought experiment · sunlight takes 8 min 19 s on average', 32, GREY, POP_B, stroke=4)
        if k == 'loop': pass
    else:
        big = k in ('reveal',)
        col = GOLD if k in ('reveal', 'speed', 'pivot', 'after') else (CYAN if k in ('gravity', 'moonstays', 'perday') else WHITE)
        if k == 'reveal':
            pop = 0.6 + 0.4 * ease(ramp(t, st('reveal') - 0.05, st('reveal') + 0.25))
            text(im, (540, 230), 'SATURN KEEPS SHINING', fit('SATURN KEEPS SHINING', int(84 * pop), 1000), WHITE)
            text(im, (540, 400), 'OVER 2 HOURS', fit('OVER 2 HOURS', int(190 * pop), 1020), GOLD)
            subline(im, t, 'reveal', 530, 34)
        else:
            yb = headline(im, t, k, y=220, size=104 if k not in ('share',) else 88, col=col)
            subline(im, t, k, yb + 6, 34)
    if k in ('ask', 'loop'):
        a2 = ease(ramp(t, st('ask'), st('ask') + 0.3))
        pill(im, 330, 1730, 'YES', 90, (30, 150, 70), WHITE, a2 if k == 'ask' else 0.0); pill(im, 750, 1730, 'NO', 90, (170, 40, 40), WHITE, a2 if k == 'ask' else 0.0)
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
