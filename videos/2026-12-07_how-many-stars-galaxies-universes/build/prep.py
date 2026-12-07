"""2-D asset prep (NumPy/PIL) from the Blender renders: galaxy sprites -> the 10,000-galaxy deep-field ILLUSTRATION,
the 4,548-star night sky, the re-developed cosmic-web ball. Run after `assets_bpy.py sprites|web`."""
import numpy as np, json, os, sys
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import develop as D
RAW = '/tmp/em_work/raw'; OUT = os.path.join(HERE, 'assets')
N_GAL = 10_000          # Hubble Ultra Deep Field: "an estimated 10,000 galaxies" (NASA/ESA 2004) -> exactly this many sprites are drawn
N_EYE = 4_548           # naked-eye stars above the horizon at once (Sky & Telescope, from the Yale Bright Star Catalog)

# ---------------------------------------------------------------- sprites (developed, on black)
names = ['s0', 's1', 's2', 's3', 's4', 's5', 's6', 's7', 'e0', 'e1', 'i0', 'i1']
expo = dict(e0=0.10, e1=0.10, i0=0.07, i1=0.07)
SPR = {}
for n in names:
    a = np.load(f'{RAW}/{n}.npy')
    srgb = D.tonemap(a, exposure=expo.get(n, 0.75), bloom=((1.5, 0.5), (5, 0.35), (14, 0.25)))
    SPR[n] = Image.fromarray((srgb * 255 + 0.5).astype(np.uint8))
sheet = Image.new('RGB', (360 * 6, 360 * 2))
for k, n in enumerate(names): sheet.paste(SPR[n], ((k % 6) * 360, (k // 6) * 360))
sheet.save(OUT + '/sprites.jpg', quality=92)

# ---------------------------------------------------------------- deep field: exactly 10,000 galaxies
CW, CH = 2160, 3840
g = np.random.default_rng(2026_12_07)
canvas = np.zeros((CH, CW, 3), np.float32)
sizes = np.concatenate([g.uniform(190, 400, 12), g.uniform(74, 190, 60), g.uniform(26, 74, 520), 6 + 20 * g.random(N_GAL - 592) ** 2.2])
assert len(sizes) == N_GAL
g.shuffle(sizes)
big = []
weights = np.array([1.0, 1.4, 1.0, 1.3, 1.0, 1.0, 1.0, 1.0, 1.5, 1.5, 0.9, 0.9]); weights /= weights.sum()
small_cache = {}
def rot_small(n, k):      # 16 pre-rotated 96-px copies for the tiny ones
    if (n, k) not in small_cache: small_cache[(n, k)] = SPR[n].resize((96, 96), Image.LANCZOS).rotate(k * 22.5, Image.BICUBIC)
    return small_cache[(n, k)]
placed = 0; occupied = []
for d in sorted(sizes, reverse=True):
    n = names[g.choice(len(names), p=weights)]; d = float(d)
    for _try in range(200):
        cx, cy = g.uniform(d * 0.3, CW - d * 0.3), g.uniform(d * 0.3, CH - d * 0.3)
        if d < 74 or all((cx - ox) ** 2 + (cy - oy) ** 2 > (0.42 * (d + od)) ** 2 for ox, oy, od in occupied): break
    if d >= 74: occupied.append((cx, cy, d))
    di = max(3, int(round(d)))
    if d >= 40: spr = SPR[n].rotate(float(g.uniform(0, 360)), Image.BICUBIC).resize((di, di), Image.LANCZOS)
    else: spr = rot_small(n, int(g.integers(0, 16))).resize((di, di), Image.LANCZOS)
    a = np.asarray(spr, np.float32) / 255.0
    # colour: far (small) galaxies skew red/orange, some blue-white; brightness falls with size
    u = g.random()
    if d < 40: tint = np.array([1.0, 0.62, 0.38]) if u < 0.5 else (np.array([0.72, 0.82, 1.0]) if u < 0.75 else np.array([1.0, 0.9, 0.75]))
    else: tint = np.array([1.0, 0.86, 0.68]) if u < 0.35 else (np.array([0.85, 0.9, 1.0]) if u < 0.6 else np.array([1.0, 1.0, 1.0]))
    gain = float(g.uniform(0.55, 1.0)) * (1.15 if d < 26 else 1.0) * (2.2 if d < 12 else 1.0)
    a = a * tint * gain
    x0, y0 = int(round(cx - di / 2)), int(round(cy - di / 2)); x1, y1 = x0 + di, y0 + di
    sx0, sy0 = max(0, -x0), max(0, -y0); sx1, sy1 = di - max(0, x1 - CW), di - max(0, y1 - CH)
    canvas[max(0, y0):min(CH, y1), max(0, x0):min(CW, x1)] += a[sy0:sy1, sx0:sx1]
    placed += 1
    if d >= 74: big.append(dict(x=cx / CW, y=cy / CH, d=d / CW, name=n))
assert placed == N_GAL
df = np.clip(canvas, 0, 1) ** 0.92
Image.fromarray((df * 255 + 0.5).astype(np.uint8)).save(OUT + '/deepfield.jpg', quality=92)
json.dump(dict(n_galaxies=placed, canvas=[CW, CH], big=big), open(OUT + '/deepfield.json', 'w'))
print('deep field: galaxies drawn =', placed, '| big ones logged =', len(big))

# ---------------------------------------------------------------- cosmic-web ball (re-developed, much lower exposure)
if os.path.exists(f'{RAW}/web.npy'):
    a = np.load(f'{RAW}/web.npy'); srgb = D.tonemap(a, exposure=0.045, bloom=((2, 0.6), (8, 0.5), (30, 0.45)))
    Image.fromarray((srgb * 255 + 0.5).astype(np.uint8)).save(OUT + '/web.jpg', quality=93); print('web re-developed')

# ---------------------------------------------------------------- naked-eye sky: exactly 4,548 stars above a horizon
W, H = 1080, 1920
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
sky = np.zeros((H, W, 3), np.float32)
k = (yy / H)[..., None]
sky += np.array([0.010, 0.016, 0.045]) * (1 - k) + np.array([0.045, 0.06, 0.12]) * k ** 2.2
band = np.exp(-(((xx - 0.42 * yy - 250) / 190.0) ** 2))[..., None]            # faint Milky Way glow (no stars counted in it)
gb = np.random.default_rng(5); nz = gb.random((H // 8, W // 8)).astype(np.float32)
nz = np.asarray(Image.fromarray((nz * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(14)), np.float32)[..., None] / 255
sky += band * (0.035 + 0.05 * nz) * np.array([0.75, 0.8, 1.0])
HORIZ = 1215            # horizon height on screen: the hill sits just above the caption line and the pinned strip
hx = np.arange(W); horizon = HORIZ + 26 * np.sin(hx / 170.0 + 1.0) + 14 * np.sin(hx / 61.0) + 34 * np.exp(-((hx - 820) / 210.0) ** 2) * -1
gs = np.random.default_rng(9); stars = []
while len(stars) < N_EYE:
    x, y = gs.uniform(4, W - 4), gs.uniform(40, HORIZ)
    if y < horizon[int(x)] - 6: stars.append((x, y))
stars = np.array(stars)
m = 6.5 + np.log10(gs.random(N_EYE)) / 0.51; m = np.clip(m, -1.0, 6.5)             # counts rise ~3.2x per magnitude
flux = 10 ** (-0.4 * (m - 6.5))                                                 # 1 at the faintest
star_layer = np.zeros((H, W, 3), np.float32)
for (x, y), f in zip(stars, flux):
    s = 0.75 + 0.42 * np.log10(f + 1e-6) if f > 1 else 0.75; s = min(3.2, max(0.75, s)); r = int(4 * s) + 1
    xi, yi = int(x), int(y); y0, y1, x0, x1 = max(0, yi - r), min(H, yi + r + 1), max(0, xi - r), min(W, xi + r + 1)
    gy, gx = np.mgrid[y0:y1, x0:x1]; blob = np.exp(-((gx - x) ** 2 + (gy - y) ** 2) / (2 * s * s))
    tint = np.array([1.0, 0.93, 0.82]) if gs.random() < 0.3 else (np.array([0.82, 0.9, 1.0]) if gs.random() < 0.5 else np.array([1.0, 1.0, 1.0]))
    star_layer[y0:y1, x0:x1] += blob[..., None] * tint * min(1.6, 0.34 + 0.2 * np.log10(f + 1.0) * 2.2)
np.save('/tmp/em_work/eyes_stars.npy', np.clip(star_layer, 0, 2).astype(np.float16))
ground = (yy > horizon[None, :].repeat(H, 0))[..., None]
sky_bg = np.where(ground, np.array([0.004, 0.006, 0.012]), sky)
Image.fromarray((np.clip(sky_bg, 0, 1) ** (1 / 2.2) * 255 + 0.5).astype(np.uint8)).save(OUT + '/eyes_bg.png')
Image.fromarray((np.clip(star_layer, 0, 1) * 255 + 0.5).astype(np.uint8)).save(OUT + '/eyes_stars.png')
json.dump(dict(n_stars=int(len(stars)), horizon_base=HORIZ, horizon=[float(v) for v in horizon[::20]]), open(OUT + '/eyes.json', 'w'))
print('night sky: stars drawn =', len(stars))
