"""Contact sheets straight from scenes.frame_im (before rendering): python3 sheet.py [fractions...] -> /tmp/em_work/qc/pre_N.jpg"""
import sys, time
from multiprocessing import Pool
import base as B
def one(job):
    import scenes
    k, t = job; t0 = time.time(); im = scenes.frame_im(t).convert('RGB').resize((960, 540)); return k, t, im, time.time() - t0
if __name__ == '__main__':
    fr = [float(x) for x in sys.argv[1:]] or [0.45, 0.93]
    jobs = []
    for i, k in enumerate(B.KEYS):
        for f in fr: jobs.append((k, B.T0[i] + f * (B.nx(k) - B.T0[i])))
    with Pool(4) as p: res = p.map(one, jobs)
    from PIL import Image, ImageDraw
    per = 8
    for pg in range(0, len(res), per):
        sh = Image.new('RGB', (2 * 960, 4 * 540))
        for n, (k, t, im, dt) in enumerate(res[pg:pg + per]):
            ImageDraw.Draw(im).text((8, 6), f'{k} {t:.2f}s ({dt:.2f}s)', fill=(255, 255, 0)); sh.paste(im, ((n % 2) * 960, (n // 2) * 540))
        sh.save(f'/tmp/em_work/qc/pre_{pg // per}.jpg', quality=88)
    print('frames', len(res), 'mean render s', sum(r[3] for r in res) / len(res), 'max', max((r[3], r[0]) for r in res))
