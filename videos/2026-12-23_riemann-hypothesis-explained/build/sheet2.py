"""Targeted contact sheet: python3 sheet2.py name key:frac key:frac ...  (or t=SECONDS) -> /tmp/em_work/qc/name.jpg (3 columns of 640x360)"""
import sys
from multiprocessing import Pool
import base as B
def one(job):
    import scenes
    lab, t = job; return lab, t, scenes.frame_im(t).convert('RGB').resize((960, 540))
if __name__ == '__main__':
    name = sys.argv[1]; jobs = []
    for a in sys.argv[2:]:
        if a.startswith('t='): jobs.append((a, float(a[2:])))
        else: k, f = a.split(':'); i = B.KEYS.index(k); jobs.append((a, B.T0[i] + float(f) * (B.nx(k) - B.T0[i])))
    with Pool(4) as p: res = p.map(one, jobs)
    from PIL import Image, ImageDraw
    rows = (len(res) + 1) // 2; sh = Image.new('RGB', (2 * 960, rows * 540))
    for n, (lab, t, im) in enumerate(res):
        ImageDraw.Draw(im).text((8, 6), f'{lab} {t:.2f}s', fill=(255, 255, 0)); sh.paste(im, ((n % 2) * 960, (n // 2) * 540))
    sh.save(f'/tmp/em_work/qc/{name}.jpg', quality=88); print('ok', len(res))
