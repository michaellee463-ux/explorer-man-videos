"""Frame renderer for the Dec 7, 2026 Short: How Many Stars, Galaxies... and UNIVERSES Are There?
frame(t) -> PIL RGB 1080x1920. Backgrounds are Blender renders (assets_bpy.py) and NumPy composites (prep.py)."""
from base import *
SEQ = os.path.join(HERE, 'assets', 'dive')          # 72 Blender frames (assets_bpy.py dive)
DFJ = json.load(open(os.path.join(HERE, 'assets', 'deepfield.json')))
HERO = json.load(open(os.path.join(HERE, 'assets', 'mw_hero.json'))); FACE = json.load(open(os.path.join(HERE, 'assets', 'mw_face.json')))
MV = json.load(open(os.path.join(HERE, 'assets', 'multiverse.json')))
EYES = json.load(open(os.path.join(HERE, 'assets', 'eyes.json')))
NDIVE = 72

# ---------------------------------------------------------------- image sources
def DF(): return load('deepfield.jpg')
def df_mips():
    def mk():
        out = []; im = DF()
        for w in (1080, 540, 270, 135, 68, 34):
            out.append(np.asarray(im.resize((w, int(round(w * 16 / 9))), Image.LANCZOS)))
        return out
    return sp('dfmips', mk)

def bg_df(scale, cx=0.5, cy=0.5, dim=1.0):
    """deep field, scale >= 1: 1.0 shows the whole 10,000-galaxy canvas"""
    im = DF(); sw, sh = im.width / scale, im.height / scale
    x0 = min(max(cx * im.width - sw / 2, 0), im.width - sw); y0 = min(max(cy * im.height - sh / 2, 0), im.height - sh)
    out = im.resize((W, H), Image.BILINEAR if scale > 1.7 else Image.LANCZOS, box=(x0, y0, x0 + sw, y0 + sh))
    if dim < 0.999: out = Image.eval(out, lambda v: int(v * dim))
    return out

def bg_tiles(scale, dim=1.0):
    """zoomed out past the canvas: the same field mirrored and tiled (illustrating 'cover the whole sky')"""
    mips = df_mips(); tw_ = W * scale
    mip = mips[0]
    for m in mips:
        if m.shape[1] >= tw_ * 0.99: mip = m
    mh, mw = mip.shape[:2]
    u = (np.arange(W) - W / 2) / (W * scale) + 0.5; v = (np.arange(H) - H / 2) / (H * scale) + 0.5
    def mirror(a):
        f = np.mod(a, 2.0); f = np.where(f > 1, 2 - f, f); return f
    xi = np.clip((mirror(u) * (mw - 1)).round().astype(np.int32), 0, mw - 1); yi = np.clip((mirror(v) * (mh - 1)).round().astype(np.int32), 0, mh - 1)
    arr = mip[yi][:, xi]
    if dim < 0.999: arr = (arr.astype(np.float32) * dim).astype(np.uint8)
    return Image.fromarray(arr)

def place(src, scale, cx, cy, sx=None, sy=None, resample=Image.BILINEAR, bg=(0, 0, 0)):
    """draw `src` scaled by `scale` so that its point (sx, sy) (default: centre) lands on screen (cx, cy); returns an RGB W x H image"""
    if sx is None: sx, sy = src.width / 2, src.height / 2
    # screen (X, Y) -> src ((X - cx) / scale + sx, ...)
    x0 = (0 - cx) / scale + sx; y0 = (0 - cy) / scale + sy; x1 = (W - cx) / scale + sx; y1 = (H - cy) / scale + sy
    out = Image.new('RGB', (W, H), bg)
    ix0, iy0, ix1, iy1 = max(x0, 0), max(y0, 0), min(x1, src.width), min(y1, src.height)
    if ix1 - ix0 < 1 or iy1 - iy0 < 1: return out
    dx0, dy0 = (ix0 - sx) * scale + cx, (iy0 - sy) * scale + cy; dx1, dy1 = (ix1 - sx) * scale + cx, (iy1 - sy) * scale + cy
    dw, dh = int(round(dx1 - dx0)), int(round(dy1 - dy0))
    if dw < 1 or dh < 1: return out
    out.paste(src.resize((dw, dh), resample, box=(ix0, iy0, ix1, iy1)), (int(round(dx0)), int(round(dy0))))
    return out

def dim_img(im, k):
    return im if k >= 0.999 else Image.eval(im, lambda v: int(v * k))

class Layer:
    """draw with real alpha: ImageDraw on an RGBA image overwrites pixels, so shapes go on a clear layer that is then composited"""
    def __init__(self, im): self.im = im
    def __enter__(self):
        self.lay = Image.new('RGBA', self.im.size, (0, 0, 0, 0)); return ImageDraw.Draw(self.lay)
    def __exit__(self, *a): self.im.alpha_composite(self.lay)

def xfade(a, b, u):
    if u <= 0.001: return a
    if u >= 0.999: return b
    return Image.blend(a, b, u)

def dive_frame(i):
    i = int(min(max(i, 0), NDIVE - 1))
    return sp(('dive', i), lambda: Image.open(f'{SEQ}/dive_{i:03d}.jpg').convert('RGB').resize((W, H), Image.BICUBIC))

# ---------------------------------------------------------------- pinned ladder strip (the three questions + all stars)
ROWS = [('STARS IN OUR GALAXY', '100–400 BILLION'), ('GALAXIES', '200 BILLION – 2 TRILLION?'), ('STARS IN ALL OF THEM', 'UP TO 1 SEPTILLION'), ('UNIVERSES', '1 …THAT WE KNOW OF')]
def reveal_times():
    return [st('milky') + 1.45, st('sky') + 1.5, st('septillion') + 1.0, st('answer') + 1.85]
def strip(im, t, alpha=1.0, hot=None):
    if alpha <= 0.004: return
    x0, y0, x1, y1 = 46, 1290, 940, 1528
    rect_a(im, (x0, y0, x1, y1), (6, 9, 24), 0.74 * alpha, radius=26, outline=(70, 90, 140), owidth=2)
    rt = reveal_times(); k = cur(t)
    active = 0
    for i, r in enumerate(rt):
        if t >= r - 0.0: active = i + 1
    for i, (lab, val) in enumerate(ROWS):
        cy = y0 + 34 + i * 57
        shown = t >= rt[i]
        v = val
        if i == 1 and shown and t < st('study') + 1.5: v = 'UP TO 200 BILLION'
        is_hot = (hot == i) or (hot is None and i == min(active, 3) and not shown)
        if is_hot:
            pul = 0.5 + 0.5 * math.sin(t * 7.0)
            rect_a(im, (x0 + 8, cy - 25, x1 - 8, cy + 25), (255, 205, 90), (0.10 + 0.10 * pul) * alpha, radius=14)
        text(im, (x0 + 26, cy), lab, 29, GREY if not is_hot else WHITE, BOLD, anchor='lm', stroke=3, alpha=alpha)
        if shown:
            fl = 1 - ramp(t, rt[i], rt[i] + 0.7)
            if i == 1 and t >= st('study') + 1.5: fl = max(fl, 1 - ramp(t, st('study') + 1.5, st('study') + 2.2))
            sz = int(33 * (1 + 0.22 * fl)); sz = fit(v, sz, 500)
            col = tuple(int(lerp(c1, c2, fl)) for c1, c2 in zip(WHITE, GOLD))
            text(im, (x1 - 26, cy), v, sz, col, BLACK, anchor='rm', stroke=3, alpha=alpha)
        else:
            pul = 0.5 + 0.5 * math.sin(t * 5.0 + i)
            text(im, (x1 - 30, cy), '?', 38, GOLD if (is_hot or i == 3) else (150, 160, 190), BLACK, anchor='rm', stroke=3, alpha=alpha * (0.75 + 0.25 * pul))

def top_scrim(im, h=600, strength=205): im.alpha_composite(scrim(h, True, strength), (0, 0))
def bot_scrim(im, h=760, strength=215): im.alpha_composite(scrim(h, False, strength), (0, H - h))
def tag(im, t, s, t0, y=455, col=(40, 52, 96), size=27, x=540):
    pill(im, x, y, s, size, col, WHITE, alpha=eramp(t, t0, t0 + 0.3))

# ---------------------------------------------------------------- scenes
LOOP_S = 1.045          # deep-field scale at t = 0 and at t = TOTAL (same framing -> seamless loop)
def df_scale(t):
    """slow push-in on the deep field through the hook and the ask; ends the video arriving back at the same framing (loop)"""
    return LOOP_S + 0.075 * ramp(t, 0.0, st('eyes'))

def sc_hook(t):
    s = df_scale(t); im = bg_df(s).convert('RGBA')
    top_scrim(im, 640, 215); bot_scrim(im)
    # a few galaxies get ringed, one after another
    picks = sp('picks', lambda: [b for b in DFJ['big'] if 0.30 < b['y'] < 0.63 and 0.12 < b['x'] < 0.88][:5])
    labs = ['A GALAXY', 'ALSO A GALAXY', 'GALAXY', 'GALAXY', 'GALAXY']
    for j, b in enumerate(picks):
        t0 = 0.28 + 0.36 * j
        if t < t0: continue
        x = ((b['x'] - 0.5) * s + 0.5) * W; y = ((b['y'] - 0.5) * s + 0.5) * H; r = b['d'] * W * s * 0.62 + 10
        a = eramp(t, t0, t0 + 0.18) * (1 - 0.0 * ramp(t, st('ask') + 0.4, st('ask') + 0.9))
        a *= 1 - ramp(t, st('ask') + 0.3, st('ask') + 0.8)
        ring(im, x, y, r * (1.25 - 0.25 * eramp(t, t0, t0 + 0.22)), GOLD, 5, a)
        text(im, (x, y + r + 26), labs[j], 28, GOLD, BLACK, stroke=4, alpha=a)
    return im

def sc_eyes(t):
    a = st('eyes'); u = t - a
    bg = load('eyes_bg.png'); stars = load('eyes_stars.png')
    k = eramp(t, a - 0.1, a + 0.9)
    im = ImageChops.add(dim_img(bg, 0.62), dim_img(stars, 0.25 + 0.75 * k))
    im = im.convert('RGBA')
    # tiny person on the hill (illustration)
    px, py = 300, EYES['horizon_base'] + 26 * math.sin(300 / 170.0 + 1.0) + 14 * math.sin(300 / 61.0) + 4
    d = ImageDraw.Draw(im); d.ellipse((px - 9, py - 78, px + 9, py - 60), fill=(2, 3, 7, 255)); d.rounded_rectangle((px - 11, py - 60, px + 11, py - 22), 6, fill=(2, 3, 7, 255))
    d.rectangle((px - 10, py - 24, px - 2, py + 2), fill=(2, 3, 7, 255)); d.rectangle((px + 2, py - 24, px + 10, py + 2), fill=(2, 3, 7, 255))
    top_scrim(im, 620, 190); bot_scrim(im, 700, 170)
    pill(im, 540, 1146, '4,548 STARS DRAWN · ILLUSTRATION', 26, (40, 52, 96), alpha=eramp(t, a + 0.9, a + 1.2))
    return im

def hero_view(z, cy):
    hero = load('mw_hero.jpg'); sc = (H / hero.height) * z
    return place(hero, sc, 540, cy, resample=Image.LANCZOS if sc < 1 else Image.BICUBIC), sc
def hero_pt(p, sc, cy): return (540 + (p[0] - HERO['size'][0] / 2) * sc, cy + (p[1] - HERO['size'][1] / 2) * sc)

def sc_milky(t):
    a, c = st('milky'), st('count'); b = st('inside')
    if t < c: z = lerp(0.72, 0.80, ramp(t, a - 0.3, c)); cy = 930
    else: u = eramp(t, c, b); z = lerp(0.80, 1.0, u); cy = lerp(930, 960, u)
    bgim, sc = hero_view(z, cy); im = bgim.convert('RGBA')
    top_scrim(im, 560, 150); bot_scrim(im, 700, 150)
    sx, sy = hero_pt(HERO['sun'], sc, cy)
    ma = eramp(t, a + 0.7, a + 1.0)
    pul = 0.5 + 0.5 * math.sin((t - a) * 6.0)
    ring(im, sx, sy, 22 + 5 * pul, CYAN, 5, ma); ring(im, sx, sy, 5, WHITE, 5, ma)
    lx, ly = sx - 150, sy + 92
    ma2 = ma * (1 - eramp(t, c - 0.25, c + 0.05))
    if ma2 > 0.004:
        with Layer(im) as d: d.line((sx - 14, sy + 20, lx + 60, ly - 26), fill=CYAN + (int(255 * ma2),), width=4)
    text(im, (lx, ly), 'YOU ARE HERE', 34, CYAN, BLACK, stroke=5, alpha=ma2)
    text(im, (lx, ly + 36), 'about halfway out', 25, GREY, BOLD, stroke=4, alpha=ma2)
    if t >= c:      # counting, one star per second
        n = int(t - c) + 1; frac = (t - c) % 1.0
        ca = eramp(t, c, c + 0.25)
        pill(im, 540, 1150, f'COUNTED SO FAR:  {n}', 40, (30, 40, 84), GOLD, alpha=ca)
        # a ping on a new star each second, near the Sun marker
        gg = np.random.default_rng(100 + n); ox, oy = gg.uniform(-170, 170), gg.uniform(-70, 70)
        ring(im, sx + ox, sy + oy, 8 + 26 * frac, GOLD, 4, (1 - frac) * ca); ring(im, sx + ox, sy + oy, 4, GOLD, 4, ca)
    return im

def sc_inside(t):
    a = st('inside'); f = (t - a) * FPS
    im = dive_frame(f)
    if f < 5: im = xfade(hero_view(1.0, 960)[0], im, ramp(f, 0, 5))
    if f > NDIVE - 1:       # hold: very slow push so the frame is never frozen
        k = 1 + 0.02 * ramp(t, a + NDIVE / FPS, nx('inside')); im = place(dive_frame(NDIVE - 1), k, 540, 960, resample=Image.BICUBIC)
    im = im.convert('RGBA'); top_scrim(im, 600, 190); bot_scrim(im, 720, 170)
    pill(im, 540, 1166, 'VIEW FROM INSIDE THE DISK · ILLUSTRATION', 26, (40, 52, 96), alpha=eramp(t, a + 1.7, a + 2.0))
    return im

def face_view(scale, cx=540, cy=800, dim=1.0):
    return dim_img(place(load('mw_face.jpg'), scale, cx, cy, resample=Image.LANCZOS if scale < 1 else Image.BICUBIC), dim)
def face_pt(p, scale, cx=540, cy=800): return (cx + (p[0] - FACE['size'][0] / 2) * scale, cy + (p[1] - FACE['size'][1] / 2) * scale)

def gaia_dots():
    def mk():
        g = np.random.default_rng(77); pts = []
        sun = np.array(FACE['sun']); cen = np.array(FACE['centre']); ppu = FACE['px_per_unit']
        while len(pts) < 900:
            ang = g.uniform(0, 2 * math.pi); d = g.exponential(0.20) * ppu
            p = sun + d * np.array([math.cos(ang), math.sin(ang)])
            if np.linalg.norm(p - cen) < 0.98 * ppu: pts.append((p[0], p[1], g.uniform(0, 1)))
        return pts
    return sp('gaiadots', mk)

def sc_gaia(t):
    a = st('gaia'); p = st('percent'); te = st('tease'); z = st('zoom')
    sc = lerp(1.25, 0.70, eramp(t, a - 0.05, a + 0.9))
    if t >= te: sc = lerp(0.70, 0.76, ramp(t, te, z))
    dimk = 0.82 if t < p else lerp(0.82, 0.40, eramp(t, p, p + 0.3))
    if t >= te: dimk = 0.30
    im = face_view(sc, dim=dimk)
    if t < a + 0.35: im = xfade(dive_frame(NDIVE - 1), im, eramp(t, a - 0.02, a + 0.35))
    im = im.convert('RGBA'); top_scrim(im, 600, 190); bot_scrim(im, 720, 170)
    sx, sy = face_pt(FACE['sun'], sc)
    if t < te:
        # illustrative scatter of mapped stars, thickest on our side of the galaxy
        k = ramp(t, a + 0.9, a + 4.6); fa = 1.0 if t < p else 1 - ramp(t, p, p + 0.3)
        if fa > 0.004:
            with Layer(im) as d:
                for (x, y, o) in gaia_dots():
                    if o < k:
                        X, Y = face_pt((x, y), sc); d.ellipse((X - 2.6, Y - 2.6, X + 2.6, Y + 2.6), fill=GOLD + (int(235 * fa),))
        ring(im, sx, sy, 16, CYAN, 4, fa); text(im, (sx, sy + 40), 'US', 26, CYAN, BLACK, stroke=4, alpha=fa)
        # sweeping survey arc
        if t < p:
            ang = (t - a) * 2.4; r = 330 * ramp(t, a + 0.6, a + 1.3)
            lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
            dl.pieslice((sx - r, sy - r, sx + r, sy + r), math.degrees(ang) - 34, math.degrees(ang), fill=(90, 215, 255, 46))
            im.alpha_composite(lay)
        pill(im, 540, 452, 'ESA GAIA · DATA RELEASE 4', 28, (40, 52, 96), alpha=eramp(t, a + 0.3, a + 0.6))
        n = int(2_000_000_000 * eramp(t, a + 3.3, a + 4.7))
        ca = eramp(t, a + 3.0, a + 3.3) * (1.0 if t < p else 1 - ramp(t, p, p + 0.25))
        pill(im, 540, 1150, f'STARS MAPPED:  {n:,}', 40, (30, 40, 84), GOLD, alpha=ca)
    if p <= t < te:        # the 1-in-100 grid
        ga = eramp(t, p, p + 0.25); g0x, g0y, stp = 540 - 4.5 * 62, 540, 62
        rect_a(im, (g0x - 50, g0y - 50, g0x + 9 * stp + 50, g0y + 9 * stp + 50), (6, 9, 24), 0.80 * ga, radius=30, outline=(70, 90, 140))
        with Layer(im) as d:
            for i in range(100):
                X, Y = g0x + (i % 10) * stp, g0y + (i // 10) * stp
                if i == 44: d.ellipse((X - 14, Y - 14, X + 14, Y + 14), fill=GOLD + (int(255 * ga),))
                else: d.ellipse((X - 9, Y - 9, X + 9, Y + 9), fill=(96, 108, 150, int(255 * ga)))
        pul = 0.5 + 0.5 * math.sin((t - p) * 9); ring(im, g0x + 4 * stp, g0y + 4 * stp, 22 + 5 * pul, GOLD, 4, ga)
        text(im, (540, g0y + 9 * stp + 96), '1 IN EVERY 100 STARS', 40, GOLD, BLACK, stroke=5, alpha=ga)
    if t >= te:
        qa = eramp(t, te, te + 0.3); pul = 0.5 + 0.5 * math.sin((t - te) * 6)
        text(im, (540, 800), '?', int(430 + 26 * pul), GOLD, BLACK, stroke=16, alpha=qa)
        text(im, (540, 1080), 'UNIVERSES', 64, WHITE, BLACK, stroke=7, alpha=qa)
    return im

def sc_zoom(t):
    a = st('zoom'); b = st('patch'); u = eramp(t, a, b)
    # the Milky Way shrinks to a dot while a sky of galaxies opens up around it
    sky = bg_df(lerp(2.6, 1.6, u), dim=0.25 + 0.55 * u)
    scm = 0.76 * (1 - u) ** 2.2 + 0.012
    mw = place(load('mw_face.jpg'), scm, 540, 800, resample=Image.LANCZOS)
    im = ImageChops.add(sky, dim_img(mw, 0.35 + 0.65 * (1 - u))).convert('RGBA')
    top_scrim(im, 600, 190); bot_scrim(im, 720, 170)
    return im

MOON_D, MOON_C = 560, (470, 822)
PATCH = MOON_D / 10.0            # NASA/ESA: the Hubble Ultra Deep Field is 'one-tenth the diameter of the full Moon'
PATCH_C = (858, 1070)
def sc_patch(t):
    a = st('patch'); u = t - a
    z = math.exp(math.log(W / PATCH) * eramp(t, a + 2.15, a + 3.35))            # zoom into the patch until it is as wide as the screen
    fx = lerp(PATCH_C[0], 540, eramp(t, a + 2.15, a + 3.0)); fy = lerp(PATCH_C[1], 960, eramp(t, a + 2.15, a + 3.0))
    def S(p): return ((p[0] - PATCH_C[0]) * z + fx, (p[1] - PATCH_C[1]) * z + fy)
    k_in = eramp(t, a + 2.75, a + 3.35)                                         # deep field takes over the whole frame
    skyim = dim_img(load('eyes_stars.png'), 0.30 * (1 - k_in))
    base = Image.new('RGB', (W, H), (3, 5, 14)); base = ImageChops.add(base, skyim)
    im = base.convert('RGBA')
    # Moon (Blender), drawn 560 px wide at z = 1
    if z < 6:
        moon = load('moon.png', 'RGBA'); md = MOON_D * z * (700 / 679.6)
        mc = S(MOON_C)
        if md < 4000:
            m2 = moon.resize((int(md), int(md)), Image.LANCZOS if z < 1.5 else Image.BILINEAR)
            m2 = Image.merge('RGBA', [Image.eval(ch, lambda v: min(255, int(v * 1.55))) for ch in m2.split()[:3]] + [m2.getchannel('A')])
            paste_c(im, m2, mc[0], mc[1], 1 - ramp(z, 3.5, 6))
    # the patch itself: the deep-field illustration inside a square, exactly one-tenth of the Moon's width
    side = PATCH * z; pc = S(PATCH_C)
    dfs = DF().resize((max(2, int(side)), max(2, int(side * 16 / 9))), Image.BILINEAR if side > 300 else Image.LANCZOS)
    sq = dfs.crop((0, (dfs.height - dfs.width) // 2, dfs.width, (dfs.height - dfs.width) // 2 + dfs.width))
    if side < W * 1.02: im.paste(sq, (int(pc[0] - side / 2), int(pc[1] - side / 2)))
    if k_in > 0: im = xfade(im.convert('RGB'), bg_df(lerp(1.10, 1.0, eramp(t, a + 2.75, nx('patch')))), k_in).convert('RGBA')
    oa = 1 - ramp(z, 9, 17)
    if oa > 0.004:
        with Layer(im) as d: d.rectangle((pc[0] - side / 2 - 3, pc[1] - side / 2 - 3, pc[0] + side / 2 + 3, pc[1] + side / 2 + 3), outline=GOLD + (int(255 * oa),), width=5)
    la = eramp(t, a + 0.35, a + 0.6) * (1 - ramp(t, a + 2.1, a + 2.4))
    text(im, (PATCH_C[0] - 4, PATCH_C[1] - 96), "HUBBLE'S PATCH", 34, GOLD, BLACK, stroke=5, alpha=la)
    text(im, (PATCH_C[0] - 4, PATCH_C[1] - 60), 'to scale', 27, GREY, BOLD, stroke=4, alpha=la)
    text(im, (MOON_C[0] - 90, MOON_C[1] + MOON_D / 2 + 40), 'FULL MOON', 34, WHITE, BLACK, stroke=5, alpha=la)
    text(im, (MOON_C[0] + 110, MOON_C[1] + MOON_D / 2 + 42), 'illustration', 25, GREY, BOLD, stroke=4, alpha=la)
    # ten-patch ruler across the Moon: 10 squares = 1 Moon width
    ra = eramp(t, a + 0.9, a + 1.2) * (1 - ramp(t, a + 2.1, a + 2.4))
    if ra > 0:
        y0 = MOON_C[1] - MOON_D / 2 - 74; x0 = MOON_C[0] - MOON_D / 2
        with Layer(im) as d:
            for i in range(10):
                if i / 10 < ramp(t, a + 0.9, a + 1.9) + 0.001:
                    d.rectangle((x0 + i * PATCH, y0, x0 + (i + 1) * PATCH, y0 + PATCH), outline=GOLD + (int(255 * ra),), width=3)
        text(im, (MOON_C[0], y0 - 28), '10 PATCHES = 1 MOON WIDTH', 28, GOLD, BLACK, stroke=4, alpha=ra)
    top_scrim(im, 600, 190); bot_scrim(im, 720, 170)
    n = int(10_000 * eramp(t, a + 3.3, a + 4.9))
    pill(im, 540, 1150, f'GALAXIES IN THE PATCH:  ≈{n:,}', 38, (30, 40, 84), GOLD, alpha=eramp(t, a + 3.2, a + 3.5))
    return im

def tile_scale(t):
    a = st('sky'); b = st('study'); e = st('visible')
    if t < b: return math.exp(math.log(0.10) * eramp(t, a + 0.1, b))
    return math.exp(lerp(math.log(0.10), math.log(0.03), ramp(t, b, e - 0.2)))

def sc_sky(t):
    a = st('sky'); s_ = st('study'); d_ = st('debate'); sp_ = st('septillion'); z_ = st('zeros'); v_ = st('visible')
    dimk = 0.9 if t < s_ else lerp(0.9, 0.42, eramp(t, s_, s_ + 0.4))
    if t >= sp_: dimk = lerp(0.42, 0.26, eramp(t, sp_, sp_ + 0.5))
    im = bg_tiles(tile_scale(t), dimk).convert('RGBA')
    top_scrim(im, 600, 200); bot_scrim(im, 720, 180)
    if t < s_:
        k = tile_scale(t); n = (1 / k) ** 2
        pill(im, 540, 1150, f'PATCHES IN VIEW:  {max(1, int(n)):,}', 38, (30, 40, 84), GOLD, alpha=eramp(t, a + 0.2, a + 0.5))
    elif t < sp_:
        # bars to scale, 1 : 10
        x0 = 120; ya, yb = 700, 930; wa = 80; wb = lerp(80, 800, eramp(t, s_ + 1.3, s_ + 2.0))
        aa = eramp(t, s_ + 0.1, s_ + 0.4)
        rect_a(im, (70, 560, 1010, 1100), (6, 9, 24), 0.80 * aa, radius=30, outline=(70, 90, 140))
        text(im, (x0, ya - 62), '200 BILLION', 48, CYAN, BLACK, anchor='lm', stroke=5, alpha=aa)
        text(im, (x0 + 380, ya - 60), "Hubble's deep counts, scaled up", 26, GREY, BOLD, anchor='lm', stroke=3, alpha=aa)
        rect_a(im, (x0, ya - 22, x0 + wa, ya + 22), CYAN, aa, radius=8)
        ba = eramp(t, s_ + 1.1, s_ + 1.35)
        text(im, (x0, yb - 62), '2 TRILLION?', 48, GOLD, BLACK, anchor='lm', stroke=5, alpha=ba)
        text(im, (x0 + 380, yb - 60), '2016 study, with unseen faint ones', 26, GREY, BOLD, anchor='lm', stroke=3, alpha=ba)
        rect_a(im, (x0, yb - 22, x0 + wb, yb + 22), GOLD, ba, radius=8)
        if t >= d_:
            da = eramp(t, d_, d_ + 0.25)
            text(im, (760, 1040), '10× APART', 44, WHITE, BLACK, stroke=5, alpha=da)
            text(im, (300, 1040), 'STILL DEBATED', 44, RED, BLACK, stroke=5, alpha=da)
    else:
        # the septillion, written out: a 1 and 24 zeros
        t1 = sp_ + 1.0; rows = ['1,000,000,000,', '000,000,000,', '000,000']
        groups = [(0, '1,'), (0, '000,'), (0, '000,'), (0, '000,'), (1, '000,'), (1, '000,'), (1, '000,'), (2, '000,'), (2, '000')]
        tg = [t1] + list(np.linspace(t1 + 0.35, z_ + 1.25, 8))
        sz = 104; ys = [640, 770, 900]
        nz = 0
        for r in range(3):
            full = rows[r]; wfull = tw(full, sz); x = 540 - wfull / 2
            for gi, (rr, gtxt) in enumerate(groups):
                if rr != r: continue
                wgt = tw(gtxt, sz)
                if t >= tg[gi]:
                    fl = 1 - ramp(t, tg[gi], tg[gi] + 0.3)
                    col = tuple(int(lerp(c1, c2, fl)) for c1, c2 in zip(WHITE, GOLD))
                    text(im, (x, ys[r]), gtxt, int(sz * (1 + 0.10 * fl)), col, BLACK, anchor='lm', stroke=9)
                    if gi > 0: nz += 3
                x += wgt
        if t >= t1:
            pill(im, 540, 1030, f'ZEROS:  {nz}', 44, (30, 40, 84), GOLD, alpha=eramp(t, t1 + 0.2, t1 + 0.45))
            glow = 1 - ramp(t, t1, t1 + 0.5)
            if glow > 0: rect_a(im, (0, 0, W, H), (255, 220, 150), 0.22 * glow)
    return im

MV_CY = 830                       # centre line shared by the web ball and the multiverse shot
WEB_BALL = 560                    # on-screen diameter of the 'observable universe' ball at rest
def sc_visible(t):
    a = st('visible'); b = st('bubble'); u = eramp(t, a - 0.05, a + 1.1)
    web = load('web.jpg'); k = lerp(3.2, WEB_BALL / (web.width * 0.80), u)
    im = place(web, k, 540, MV_CY, resample=Image.BICUBIC)
    if t < a + 0.45: im = xfade(bg_tiles(tile_scale(t), 0.26), im, eramp(t, a - 0.05, a + 0.45))
    im = im.convert('RGBA')
    ra = eramp(t, a + 0.8, a + 1.1)
    ring(im, 540, MV_CY, WEB_BALL / 2 + 26, CYAN, 4, ra)
    text(im, (540, MV_CY + WEB_BALL / 2 + 66), 'THE OBSERVABLE UNIVERSE', 38, CYAN, BLACK, stroke=5, alpha=ra)
    text(im, (540, MV_CY + WEB_BALL / 2 + 104), 'illustration · not to scale', 25, GREY, BOLD, stroke=4, alpha=ra)
    top_scrim(im, 600, 190); bot_scrim(im, 720, 170)
    return im

def mv_layers():
    def mk():
        src = load('multiverse.jpg'); cx, cy = MV['centre']; R = abs(MV['edge'][0] - MV['centre'][0])
        # the central bubble sits above mid-frame on screen, so the render is extended downward (mirrored) to cover the frame bottom
        arr = np.asarray(src); arr = np.concatenate([arr, arr[::-1][:260]], 0); im = Image.fromarray(arr)
        yy, xx = np.mgrid[0:im.height, 0:im.width].astype(np.float32); d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
        m = np.clip((R * 1.16 - d) / (R * 0.13), 0, 1)          # 1 inside our bubble, 0 outside it (used to dim the other bubbles)
        return im, Image.fromarray((m * 255).astype(np.uint8)), R * 1.10
    return sp('mv', mk)

def mv_view(scale, others=1.0):
    im, mask, r = mv_layers()
    if others < 0.999: src = Image.composite(im, dim_img(im, others), mask)
    else: src = im
    return place(src, scale, 540, MV_CY, sx=MV['centre'][0], sy=MV['centre'][1], resample=Image.LANCZOS if scale < 1 else Image.BICUBIC), r * scale

def sc_multi(t):
    b = st('bubble'); e = st('evidence'); an = st('answer'); sh = st('share'); po = st('poll')
    im0, mask, r0 = mv_layers()
    s_start = (WEB_BALL / 2) / (r0 / 1.10 * 0.86)          # central bubble's web starts the same size as the ball before it
    s_full = W / im0.width * 1.02
    if t < e: sc = lerp(s_start, s_full, eramp(t, b, b + 2.6)); oth = 1.0
    elif t < an: sc = lerp(s_full, s_full * 1.03, ramp(t, e, an)); oth = lerp(1.0, 0.50, eramp(t, e + 0.5, e + 1.1))
    elif t < sh: sc = lerp(s_full * 1.03, s_full * 1.06, ramp(t, an, sh)); oth = lerp(0.50, 0.10, eramp(t, an + 1.5, an + 2.2))
    else: sc = s_full * 1.06 * math.exp(0.9 * eramp(t, sh, sh + 1.5)); oth = 0.10
    im, r = mv_view(sc, oth)
    if t < b + 0.55: im = xfade(sc_visible(t).convert('RGB'), im, eramp(t, b, b + 0.55))
    if t >= sh + 0.15: im = xfade(im, bg_df(end_scale(t)), eramp(t, sh + 0.15, sh + 1.35))     # back inside our own universe: the deep field again
    im = im.convert('RGBA')
    rr = r / 1.10 + 10
    if t < sh + 0.4:
        la = eramp(t, b + 1.4, b + 1.7) * (1 - eramp(t, sh, sh + 0.4))
        ring(im, 540, MV_CY, rr, CYAN, 4, la * (0.6 + 0.4 * math.sin(t * 5) ** 2))
        text(im, (540, MV_CY - rr - 34), 'OUR UNIVERSE', 34, CYAN, BLACK, stroke=5, alpha=la * (1 - eramp(t, an + 2.0, an + 2.3)))
        pa = eramp(t, b + 0.5, b + 0.8) * (1 - eramp(t, an + 1.45, an + 1.8))
        pill(im, 540, 452, "IDEA · NOT OBSERVED · ARTIST'S CONCEPT", 27, (120, 34, 40), alpha=pa)
    top_scrim(im, 640, 205); bot_scrim(im, 720, 180)
    if e <= t < an:
        za = eramp(t, e + 0.55, e + 0.8); text(im, (540, 1166), 'DIRECT EVIDENCE:  0', 62, RED, BLACK, stroke=8, alpha=za)
    return im

def end_scale(t):
    """the last shot pushes in on the deep field and arrives exactly at frame 0's framing (LOOP_S), so the loop is seamless"""
    return 1.0 + (LOOP_S - 1.0) * ramp(t, st('share') + 1.2, TOTAL)

def sc_poll(t):
    im = bg_df(end_scale(t)).convert('RGBA'); top_scrim(im, 640, 215); bot_scrim(im)
    return im

# ---------------------------------------------------------------- frame
def frame(t):
    k = cur(t)
    if k in ('hook', 'ask'): im = sc_hook(t)
    elif k == 'eyes': im = sc_eyes(t)
    elif k in ('milky', 'count'): im = sc_milky(t)
    elif k == 'inside': im = sc_inside(t)
    elif k in ('gaia', 'percent', 'tease'): im = sc_gaia(t)
    elif k == 'zoom': im = sc_zoom(t)
    elif k == 'patch': im = sc_patch(t)
    elif k in ('sky', 'study', 'debate', 'septillion', 'zeros'): im = sc_sky(t)
    elif k == 'visible': im = sc_visible(t)
    elif k in ('bubble', 'evidence', 'answer', 'share'): im = sc_multi(t)
    else: im = sc_poll(t)
    # cross-dissolves between unlike scenes
    for a_key, fn_prev, dur in (('eyes', sc_hook, 0.28), ('milky', sc_eyes, 0.32), ('zoom', None, 0), ('patch', sc_zoom, 0.25), ('sky', None, 0)):
        if fn_prev is None: continue
        a = st(a_key)
        if a - 0.06 <= t < a - 0.06 + dur:
            im = xfade(fn_prev(t).convert('RGB'), im.convert('RGB'), eramp(t, a - 0.06, a - 0.06 + dur)).convert('RGBA')
            top_scrim(im, 300, 60)
    # ---- headline + sub for the current line
    if k == 'hook':
        text(im, (540, 236), 'EVERY DOT', 136, WHITE, BLACK, stroke=14)
        text(im, (540, 378), '= A GALAXY', 136, GOLD, BLACK, stroke=14)
        text(im, (540, 478), "illustration of Hubble's Ultra Deep Field · 10,000 galaxies drawn", 27, GREY, BOLD, stroke=4)
    elif k == 'ask':
        a = st('ask'); headline(im, t, 'ask', y=250, size=84, main='HOW MANY…')
        for j, (w_, t0, col) in enumerate((('STARS?', a + 0.55, WHITE), ('GALAXIES?', a + 1.05, WHITE), ('UNIVERSES?', a + 1.95, GOLD))):
            if t >= t0:
                p = 0.8 + 0.2 * eramp(t, t0, t0 + 0.16); text(im, (540, 560 + j * 150), w_, int(128 * p), col, BLACK, stroke=13)
    elif k == 'count':
        c = st('count')
        if t < c + 2.0: headline(im, t, 'count', main='= ? YEARS', kicker='1 STAR PER SECOND')
        else: headline(im, t, 'count', main='3,000+ YEARS', kicker='1 STAR PER SECOND', col=GOLD, t0=c + 2.0)
        subline(im, t, 'count', t0=c + 2.0)
    elif k == 'tease':
        te = st('tease')
        if t < te + 1.6: headline(im, t, 'tease', main='THE LAST NUMBER?')
        else: headline(im, t, 'tease', main='NOBODY KNOWS IT', kicker='THE LAST NUMBER?', col=GOLD, t0=te + 1.6)
    elif k == 'evidence':
        e = st('evidence')
        if t < e + 2.15: headline(im, t, 'evidence', col=RED)
        else: headline(im, t, 'evidence', main='PHYSICISTS DISAGREE', kicker='CAN IT EVER BE TESTED?', col=GOLD, size=80, t0=e + 2.15)
        subline(im, t, 'evidence')
    elif k == 'answer':
        an = st('answer')
        text(im, (540, 196), 'THE HONEST COUNT OF UNIVERSES', 50, GREY, BLACK, stroke=6, alpha=eramp(t, an, an + 0.2))
        if t < an + 1.85: text(im, (540, 314), '?', int(150 * (0.86 + 0.14 * eramp(t, an, an + 0.18))), GOLD, BLACK, stroke=13)
        else:
            text(im, (540, 328), '1', int(196 * (0.84 + 0.16 * eramp(t, an + 1.85, an + 2.03))), GOLD, BLACK, stroke=14)
            text(im, (540, 462), '…THAT WE KNOW OF', 60, WHITE, BLACK, stroke=7, alpha=eramp(t, an + 2.3, an + 2.5))
    elif k == 'share':
        headline(im, t, 'share', size=74, kcol=WHITE, col=GOLD)
    elif k == 'poll':
        po = st('poll'); headline(im, t, 'poll', y=300, size=120, main='ONE OR MANY?', col=GOLD)
        text(im, (540, 420), 'COMMENT ONE WORD', 44, WHITE, BLACK, stroke=6, alpha=eramp(t, po + 1.1, po + 1.35))
    elif k == 'zoom':
        headline(im, t, 'zoom', size=100)
    elif k == 'gaia':
        g = st('gaia')
        if t < g + 3.3: headline(im, t, 'gaia', main='BIGGEST STAR MAP YET', kicker="GAIA'S NEW MAP · DEC 2, 2026", size=76)
        else: headline(im, t, 'gaia', col=GOLD, t0=g + 3.3)
        subline(im, t, k)
    elif k == 'bubble':
        b = st('bubble')
        if t < b + 3.4: headline(im, t, 'bubble', main='ONE BUBBLE AMONG MANY?', kicker='SOME THEORIES SAY OURS IS…', size=66)
        else: headline(im, t, 'bubble', col=GOLD, t0=b + 3.4)
        subline(im, t, k)
    elif k == 'debate':
        headline(im, t, 'debate', main='STILL DEBATED', kicker='200 BILLION… OR 2 TRILLION?', col=RED); subline(im, t, k)
    elif k in ('septillion', 'zeros'):
        headline(im, t, k, col=GOLD); subline(im, t, k)
    elif k == 'percent':
        headline(im, t, k, col=GOLD); subline(im, t, k)
    else:
        headline(im, t, k); subline(im, t, k)
    strip(im, t, hot=3 if k in ('tease', 'answer', 'bubble', 'evidence') else None)
    return im.convert('RGB')

if __name__ == '__main__':
    # contact sheet of key moments
    ts = [float(x) for x in sys.argv[1:]] if len(sys.argv) > 1 else [0.0, 1.0, 4.9, 8.0, 12.0, 16.0, 18.6, 19.9, 24.6, 27.0, 29.9, 31.8, 33.6, 35.2, 37.0, 39.5, 42.9, 44.9, 47.3, 49.6, 51.9, 55.5, 58.5, 60.8, 63.6, 65.3, 67.8, 70.5]
    ims = [frame(t_).resize((360, 640), Image.LANCZOS) for t_ in ts]
    cols = 7; rows = (len(ims) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * 360, rows * 640))
    for i, im_ in enumerate(ims): sheet.paste(im_, ((i % cols) * 360, (i // cols) * 640))
    sheet.save('/tmp/em_work/sheet.jpg', quality=88); print('sheet', sheet.size, 'TOTAL', TOTAL, 'frames', NFRAMES)
