"""Numbers the pictures need so that they are to scale -> assets/sizes.json
 y97: the height below which 96.9 % of the body's VOLUME lies (the machine-1 human is missing exactly the top 3.1 %)
 rows: cumulative area of the front silhouette from the feet up (the '% built' meter fills by area, so its picture matches its number)
 grid: positions of the 10,000 molecules by kind (7,808 N2, 2,095 O2, 93 argon and others, 4 CO2; dry air, 429 ppm)"""
import json, numpy as np
from PIL import Image
d = np.load('/tmp/em_work/human.npz'); V, F = d['V'].astype(float), d['F']; a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]
def vol_below(y):                                                  # volume of the closed mesh below height y, by fine slicing (area of each slice from Green's theorem on the cut edges)
    return np.interp(y, ys, cum)
ys = np.linspace(0, 1.75, 701); area = []
for y in ys:
    s = 0.0; tri = np.stack([a, b, c], 1); up = tri[:, :, 1] > y; k = up.sum(1); m = (k == 1) | (k == 2); t = tri[m]; u = up[m]
    odd = np.where(u.sum(1) == 1, np.argmax(u, 1), np.argmin(u, 1)); r = np.arange(len(t)); p = t[r, odd]; q1 = t[r, (odd + 1) % 3]; q2 = t[r, (odd + 2) % 3]
    f1 = (y - p[:, 1]) / (q1[:, 1] - p[:, 1] + 1e-15); f2 = (y - p[:, 1]) / (q2[:, 1] - p[:, 1] + 1e-15); A = p + f1[:, None] * (q1 - p); B = p + f2[:, None] * (q2 - p); sg = np.where(u.sum(1) == 1, 1, -1)
    area.append(abs(np.sum(sg * (A[:, 0] * B[:, 2] - B[:, 0] * A[:, 2])) / 2))
cum = np.r_[0, np.cumsum((np.array(area)[1:] + np.array(area)[:-1]) / 2 * np.diff(ys))]; tot = cum[-1]; y97 = float(np.interp(0.969 * tot, cum, ys)); print('mesh volume (L)', tot * 1000, 'y97', y97)
al = np.asarray(Image.open('assets/sil.png'))[:, :, 3].astype(float) / 255; row = al.sum(1)[::-1]; cr = np.cumsum(row) / row.sum(); print('silhouette rows', len(cr), 'row at 97%', int(np.searchsorted(cr, 0.969)))
rng = np.random.default_rng(4); g = np.r_[np.zeros(7808), np.ones(2095), np.full(93, 2), np.full(4, 3)].astype(int); g = rng.permutation(g); idx = np.where(g == 3)[0]
want = [23 * 100 + 71, 38 * 100 + 18, 66 * 100 + 55, 79 * 100 + 84]                  # move the four CO2 to well separated, visible places (a random scatter, tidied for legibility)
for w, i in zip(want, idx): g[w], g[i] = g[i], g[w]
assert [int((g == k).sum()) for k in range(4)] == [7808, 2095, 93, 4]
json.dump(dict(y97=y97, rows=[round(float(x), 5) for x in cr], grid=''.join(map(str, g))), open('assets/sizes.json', 'w'))
