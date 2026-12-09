"""Second development pass on two Blender renders (no re-render): reads raw/<name>.npy, writes assets/<name>.jpg.
lhc: the tunnel came out over-exposed at the first settings, so it is developed darker.
blackhole: bloom haze inside the hole's shadow is pulled back to black (levels inside the shadow only; the disc in front of it is far brighter and is unaffected)."""
import json, os
import numpy as np
import develop as DV
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, 'raw'); OUT = os.path.join(HERE, 'assets')
a = np.load(os.path.join(RAW, 'lhc.npy')).astype(np.float32)
DV.to_img(DV.tonemap(a, exposure=0.42, bloom=((3, 0.10), (18, 0.08)), sat=1.12)).save(os.path.join(OUT, 'lhc.jpg'), quality=93)
a = np.load(os.path.join(RAW, 'blackhole.npy')).astype(np.float32); j = json.load(open(os.path.join(OUT, 'blackhole.json')))
y = DV.tonemap(a, exposure=1.0, bloom=((3, 0.35), (16, 0.28), (70, 0.2)))
h, w = y.shape[:2]; yy, xx = np.mgrid[0:h, 0:w]; r = np.hypot(xx - j['centre'][0], yy - j['centre'][1]); rad = j['rim'][0] - j['centre'][0]
m = np.clip((rad * 1.0 - r) / (rad * 0.10), 0, 1)[..., None]                      # 1 inside the shadow, soft edge
lv = np.clip((y - 0.30) / 0.70, 0, 1) ** 1.25
DV.to_img(y * (1 - m) + lv * m).save(os.path.join(OUT, 'blackhole.jpg'), quality=94)
print('redeveloped lhc.jpg and blackhole.jpg')
