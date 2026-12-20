"""Procedural (numpy) assets. Every image is RES x RES RGBA with the object's diameter = FILL * RES (same rule as assets_bpy.py)."""
import numpy as np, os, math
from PIL import Image, ImageDraw, ImageFilter
RES, FILL = 1000, 0.8
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets'); os.makedirs(OUT, exist_ok=True)
yy, xx = np.mgrid[0:RES, 0:RES].astype(np.float32); C = RES / 2; R = FILL * RES / 2
rr = np.hypot(xx - C, yy - C) / R
rng = np.random.default_rng(11)
def save(rgb, a, name):
    img = np.dstack([np.clip(rgb, 0, 1), np.clip(a, 0, 1)[..., None]])
    Image.fromarray((img * 255).astype(np.uint8), 'RGBA').save(os.path.join(OUT, name + '.png'))
def fbm(scale, octaves=5, seed=0):
    r = np.random.default_rng(seed); out = np.zeros((RES, RES), np.float32); amp = 1.0; tot = 0
    for o in range(octaves):
        n = max(2, int(scale * 2 ** o)); g = r.random((n + 1, n + 1)).astype(np.float32)
        im = np.array(Image.fromarray((g * 255).astype(np.uint8)).resize((RES, RES), Image.BICUBIC), np.float32) / 255
        out += amp * im; tot += amp; amp *= 0.55
    return out / tot
# 1) observable universe: sphere of cosmic web (filaments = ridges of noise), soft edge, CMB-orange rim
n = fbm(5, 6, 1); ridge = 1 - np.abs(n - 0.5) * 2; web = np.clip((ridge - 0.72) / 0.28, 0, 1) ** 2
dots = np.zeros((RES, RES), np.float32)
for _ in range(9000):
    x, y = rng.integers(0, RES, 2)
    if web[y, x] > 0.25: dots[y, x] += rng.uniform(0.5, 1.5)
dots = np.array(Image.fromarray((np.clip(dots, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255 * 3
inside = (rr < 1).astype(np.float32); edge = np.clip((1 - rr) * 40, 0, 1)
rim = np.exp(-((rr - 0.985) / 0.02) ** 2)
rgb = np.zeros((RES, RES, 3), np.float32)
rgb += (web * 0.55 + dots)[..., None] * np.array([0.55, 0.65, 1.0])
rgb += rim[..., None] * np.array([1.0, 0.55, 0.2]) * 0.9
rgb += inside[..., None] * np.array([0.03, 0.03, 0.08])
save(rgb, np.maximum(edge * inside * 0.92, rim), 'universe')
# 2) Laniakea: thousands of galaxy dots flowing along filaments into a centre, with stream lines
img = Image.new('RGBA', (RES, RES)); d = ImageDraw.Draw(img)
for k in range(70):  # flow lines
    a = rng.uniform(0, 2 * math.pi); r0 = rng.uniform(0.75, 1.0) * R
    pts = []
    for s in range(60):
        f = s / 59; r = r0 * (1 - f * 0.92); th = a + 1.2 * f * (1 if k % 2 else -1) * 0.6
        pts.append((C + r * math.cos(th), C + r * math.sin(th) * 0.85))
    d.line(pts, fill=(120, 190, 255, 70), width=2)
for _ in range(6000):
    t = rng.random() ** 0.6; th = rng.uniform(0, 2 * math.pi); r = t * R * 0.98
    x, y = C + r * math.cos(th) + rng.normal(0, 6), C + r * math.sin(th) * 0.85 + rng.normal(0, 6)
    s = rng.uniform(0.8, 2.2); b = int(rng.uniform(150, 255))
    d.ellipse((x - s, y - s, x + s, y + s), fill=(b, b, 255, 230))
d.ellipse((C - 9, C - 9, C + 9, C + 9), fill=(255, 220, 140, 255))  # the Great Attractor region marker (centre)
img = img.filter(ImageFilter.GaussianBlur(0.6)); img.save(os.path.join(OUT, 'laniakea.png'))
# 3) Milky Way face-on: two major arms + bar, warm bulge
pts = np.zeros((RES, RES), np.float32); col = np.zeros((RES, RES, 3), np.float32)
N = 220000
for arm in range(2):
    t = rng.random(N // 2) ** 0.8
    th = arm * math.pi + 4.2 * t * math.pi / 2 + rng.normal(0, 0.28, N // 2)
    r = (0.12 + 0.88 * t) * R + rng.normal(0, 0.035 * R, N // 2)
    x = (C + r * np.cos(th)).astype(int); y = (C + r * np.sin(th)).astype(int)
    m = (x >= 0) & (x < RES) & (y >= 0) & (y < RES); np.add.at(pts, (y[m], x[m]), 1)
disk = rng.normal(0, 0.45 * R, (40000, 2)); x = (C + disk[:, 0]).astype(int); y = (C + disk[:, 1]).astype(int)
m = (x >= 0) & (x < RES) & (y >= 0) & (y < RES) & (np.hypot(disk[:, 0], disk[:, 1]) < R); np.add.at(pts, (y[m], x[m]), 1)
pts = np.array(Image.fromarray(np.clip(pts / 6 * 255, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5)), np.float32) / 255
bulge = np.exp(-(((xx - C) / (0.16 * R)) ** 2 + ((yy - C) / (0.09 * R)) ** 2)) * 1.2
rgb = pts[..., None] * np.array([0.65, 0.75, 1.0]) * 1.6 + bulge[..., None] * np.array([1.0, 0.8, 0.5])
save(rgb, np.clip(pts * 1.6 + bulge, 0, 1) * (rr < 1.02), 'milkyway')
# 4) hydrogen atom: electron probability cloud (1s, exp(-2r/a0)); a0 so that cloud "width" 2*a0 = FILL*RES ... shown softly
r_a0 = rr  # 1 unit = Bohr radius
cloud = np.exp(-2 * r_a0 * 1.0)
rgb = cloud[..., None] * np.array([0.35, 0.7, 1.0]) * 1.2
save(rgb, np.clip(cloud * 1.15, 0, 1) * (rr < 2.2), 'atom')
# 5) quantum foam (ILLUSTRATION)
f1 = fbm(10, 6, 5); f2 = fbm(18, 5, 6)
foam = np.clip((np.abs(f1 - 0.5) < 0.04) * 1.0 + (np.abs(f2 - 0.5) < 0.03) * 0.7, 0, 1)
foam = np.array(Image.fromarray((foam * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5)), np.float32) / 255
rgb = foam[..., None] * np.array([0.75, 0.5, 1.0]) * 1.6
save(rgb, np.clip(foam * 1.4, 0, 1) * np.clip((1.05 - rr) * 8, 0, 1), 'foam')
print('np assets ok')
