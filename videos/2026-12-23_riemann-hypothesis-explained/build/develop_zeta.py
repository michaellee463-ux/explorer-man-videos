"""Develop the Blender renders (linear float .npy) to sRGB pictures.
  python3 develop_zeta.py stills      -> assets/hero.jpg, assets/thumb_bg.jpg (+ .json with the screen positions of the zeros)
  python3 develop_zeta.py fly         -> /tmp/em_work/flyjpg/f_XXXX.jpg (1920x1080, from the 1440x810 fly-over frames; not committed, re-made by bl_zeta.py)"""
import sys, os, glob, json, shutil
import numpy as np
from PIL import Image
from multiprocessing import Pool
from develop import tonemap, to_img
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = '/tmp/em_work/raw'; FLY = '/tmp/em_work/fly'; OUT = '/tmp/em_work/flyjpg'
EXPO = 1.15; BLOOM = ((2, 0.26), (8, 0.18), (26, 0.12))

def dev(a, scale=1.0):
    return to_img(tonemap(a.astype(np.float32), exposure=EXPO, bloom=tuple((s * scale, w) for s, w in BLOOM), sat=1.08))

def one(p):
    out = os.path.join(OUT, os.path.basename(p)[:-4] + '.jpg')
    if os.path.exists(out): return
    dev(np.load(p)).resize((1920, 1080), Image.LANCZOS).save(out, quality=93)

if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        for n, o in (('hero', 'hero.jpg'), ('thumb', 'thumb_bg.jpg')):
            dev(np.load(f'{RAW}/{n}.npy'), 1.8).save(os.path.join(HERE, 'assets', o), quality=93)
            shutil.copy(f'{RAW}/{n}.json', os.path.join(HERE, 'assets', n + '.json'))
        print('stills developed')
    else:
        os.makedirs(OUT, exist_ok=True); ps = sorted(glob.glob(f'{FLY}/f_*.npy'))
        with Pool(4) as pool: pool.map(one, ps)
        tr = {}
        for p in sorted(glob.glob(f'{FLY}/track_*.json')): tr.update(json.load(open(p)))
        json.dump(tr, open(os.path.join(HERE, 'assets', 'fly_track.json'), 'w'))
        print('fly frames', len(ps), 'tracked', len(tr))
