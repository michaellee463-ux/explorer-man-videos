"""Develop every Blender render (raw/*.npy, linear) into the PNG sprites the compositor uses (assets/*.png)."""
import os, sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from develop import develop_array, RAW, OUT
# name: (exposure, bloom, bloom sigma as a fraction of the width)
OBJ = {'omniverse': (0.80, 0.30, 0.008), 'foam': (0.55, 0.30, 0.008), 'universe': (1.0, 0.45, 0.006), 'laniakea': (1.0, 0.55, 0.006), 'milkyway': (1.05, 0.55, 0.006),
       'sun': (0.92, 0.40, 0.020), 'earth': (1.25, 0.0, 0.01), 'person': (1.0, 0.06, 0.01), 'rbc': (1.05, 0.0, 0.01), 'virus': (1.0, 0.0, 0.01), 'dna': (1.0, 0.06, 0.01),
       'atom': (0.42, 0.9, 0.010), 'proton': (1.0, 0.35, 0.012)}
FADE = {'sun': (0.84, 0.985), 'atom': (0.88, 0.99), 'laniakea': (0.93, 0.995)}      # (start, end) of the alpha fade, in half-widths from the centre
STILLS = ('rest', 'hero')
only = sys.argv[1:]
os.makedirs(OUT, exist_ok=True)
for n, (ex, bl, sg) in OBJ.items():
    if only and n not in only: continue
    p = os.path.join(RAW, n + '.npy')
    if not os.path.exists(p): print('missing', n); continue
    Image.fromarray(develop_array(np.load(p), exposure=ex, bloom=bl, sigma_frac=sg, fade=FADE.get(n)), 'RGBA').save(os.path.join(OUT, n + '.png')); print('ok', n)
for f in sorted(os.listdir(RAW)):
    if not (f.startswith('sw_') and f.endswith('.npy')): continue
    n = f[3:-4]
    if only and ('sw_' + n) not in only and 'sword' not in only: continue
    a = np.load(os.path.join(RAW, f)).astype(np.float32)
    if n not in STILLS: a = gaussian_filter(a, (1.3, 1.3, 0))            # motion-blurred frames: take the grain out
    Image.fromarray(develop_array(a, exposure=0.62, bloom=0.75, sigma_frac=0.0055), 'RGBA').save(os.path.join(OUT, 'sw_' + n + '.png')); print('ok sw_' + n)
