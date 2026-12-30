"""Point clouds and meshes for the 3D scenes -> assets/geo.bin + geo.json (Float32). Human: MakeHuman base mesh (CC0), posed by mkhuman.py. Tree: grown here procedurally. Element of each ball: drawn from the real atom shares of a human body."""
import json, numpy as np
from PIL import Image, ImageFilter
rng = np.random.default_rng(7); n = 130000
d = np.load('/tmp/em_work/human.npz'); V, F, N = d['V'].astype(float), d['F'], d['N'].astype(float)
A = np.linalg.norm(np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]), axis=1); t = rng.choice(len(F), n, p=A / A.sum()); u = rng.random((n, 2)); u = np.where(u.sum(1, keepdims=True) > 1, 1 - u, u)
P = V[F[t, 0]] + u[:, :1] * (V[F[t, 1]] - V[F[t, 0]]) + u[:, 1:] * (V[F[t, 2]] - V[F[t, 0]])
nn = N[F[t, 0]] * (1 - u.sum(1, keepdims=True)) + N[F[t, 1]] * u[:, :1] + N[F[t, 2]] * u[:, 1:]; nn /= np.linalg.norm(nn, axis=1, keepdims=True) + 1e-9
P = P + nn * rng.uniform(-0.004, 0.002, (n, 1))
share = np.array([62.23, 24.09, 11.94, 1.15, 0.59]); el = rng.choice(5, n, p=share / share.sum())            # 0 H, 1 O, 2 C, 3 N, 4 everything else
# ---- tree: recursive branches (cylinder points) + leaf clusters; 6.5 m tall
br = []; tips = []
def grow(p, dr, L, r, dep):
    q = p + dr * L; br.append((p, q, r, r * 0.72))
    if dep == 0: tips.append((q, dr)); return
    k = rng.integers(2, 4) + (1 if dep > 4 else 0)
    for _ in range(k):
        v = dr + rng.normal(0, 0.52, 3) + np.array([0, 0.16, 0]); v /= np.linalg.norm(v); grow(q, v, L * rng.uniform(0.66, 0.84), r * 0.62, dep - 1)
grow(np.array([0, 0, 0.]), np.array([0.02, 1, 0.01]), 1.75, 0.17, 6)
nb = int(n * 0.16); wt = np.array([np.linalg.norm(b[1] - b[0]) * (b[2] + 0.012) for b in br]); bi = rng.choice(len(br), nb, p=wt / wt.sum()); s = rng.random(nb); a = rng.random(nb) * 2 * np.pi; T = np.zeros((n, 3)); TN = np.zeros((n, 3))
p0 = np.array([br[i][0] for i in bi]); p1 = np.array([br[i][1] for i in bi]); r0 = np.array([br[i][2] for i in bi]); r1 = np.array([br[i][3] for i in bi]); ax = p1 - p0; ax /= np.linalg.norm(ax, axis=1, keepdims=True); up = np.where(np.abs(ax[:, 1:2]) > 0.9, [[1., 0, 0]], [[0, 1., 0]]); e1 = np.cross(ax, up); e1 /= np.linalg.norm(e1, axis=1, keepdims=True); e2 = np.cross(ax, e1)
nr = e1 * np.cos(a)[:, None] + e2 * np.sin(a)[:, None]; T[:nb] = p0 + (p1 - p0) * s[:, None] + nr * (r0 + (r1 - r0) * s)[:, None]; TN[:nb] = nr
nl = n - nb; ti = rng.integers(0, len(tips), nl // 40 + 1); lc = np.array([tips[i][0] for i in ti]) + rng.normal(0, 0.20, (len(ti), 3)); ln = rng.normal(0, 1, (len(ti), 3)) + [0, 1.1, 0]; ln /= np.linalg.norm(ln, axis=1, keepdims=True)
k = np.repeat(np.arange(len(ti)), 40)[:nl]; h = np.cross(ln, rng.normal(0, 1, ln.shape)); h /= np.linalg.norm(h, axis=1, keepdims=True); g = np.cross(ln, h); x = rng.uniform(-1, 1, nl); y = rng.uniform(-1, 1, nl) * (1 - x ** 2) * 0.55; T[nb:] = lc[k] + h[k] * (x * 0.105)[:, None] + g[k] * (y * 0.105)[:, None]; TN[nb:] = ln[k]
kind = np.r_[np.zeros(nb), np.ones(nl)]; o = rng.permutation(n); T, TN, kind = T[o], TN[o], kind[o]; sc = 6.5 / T[:, 1].max(); T *= sc; print('tree', T.min(0), T.max(0), 'tips', len(tips), 'branches', len(br))
arr = dict(P=P, PN=nn, el=el, T=T, TN=TN, kind=kind, V=V, VN=N, F=F.astype(np.float32)); off = 0; meta = {}; f = open('assets/geo.bin', 'wb')
for kx, v in arr.items(): b = np.asarray(v, np.float32).ravel(); f.write(b.tobytes()); meta[kx] = [off, b.size]; off += b.size
f.close(); json.dump(meta, open('assets/geo.json', 'w')); print(meta)
# ---- front silhouette for the "% built" meter (from the same mesh)
S = 520; im = np.zeros((int(1.80 * S), int(0.72 * S)), np.uint8); px = np.clip(((P[:, 0] + 0.36) * S).astype(int), 0, im.shape[1] - 1); py = np.clip(((1.775 - P[:, 1]) * S).astype(int), 0, im.shape[0] - 1); im[py, px] = 255
im = Image.fromarray(im).filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.2)); rgba = Image.new('RGBA', im.size, (255, 255, 255, 0)); rgba.putalpha(im); rgba.save('assets/sil.png'); print(im.size)
