"""Safe-area check: every text item a scene draws (alpha >= 0.5) must stay inside the frame and above the status strip
(x 10..1910, y 8..1000; the hook's bottom caption may use the strip area because the strip is not shown yet). Prints offenders."""
import sys, os
import base as B
from PIL import ImageDraw
from multiprocessing import Pool
REC = []; _orig = B.text
def _text(im, xy, s, size, col=B.WHITE, font=B.BLACK, anchor='mm', stroke=None, alpha=1.0, stroke_col=B.INK):
    if alpha >= 0.5 and s and im.size == (B.W, B.H):
        REC.append((s, tuple(int(round(v)) for v in ImageDraw.Draw(im).textbbox(xy, s, font=B.F(font, int(size)), anchor=anchor))))
    return _orig(im, xy, s, size, col, font, anchor, stroke, alpha, stroke_col)
B.text = _text
import scenes
def chk(job):
    i, t = job; REC.clear(); scenes.SC[i][1](t); bad = []
    ymax = 1066 if t < scenes.T_HUD else 1000
    for s, b in REC:
        if b[0] < 10 or b[2] > B.W - 10 or b[1] < 8 or b[3] > ymax: bad.append((scenes.SC[i][1].__name__, s, b))
    return bad
if __name__ == '__main__':
    jobs = []
    for i, (s, fn) in enumerate(scenes.SC):
        e = (scenes.SC[i + 1][0] + scenes.XF) if i + 1 < len(scenes.SC) else B.NFRAMES / B.FPS; t = max(0.0, s)
        while t < e - 1e-9: jobs.append((i, t)); t += 0.2
    with Pool(4) as p: res = p.map(chk, jobs, chunksize=16)
    bad = sorted(set(x for r in res for x in r)); print('scene-times', len(jobs), 'text items outside the safe area:', len(bad))
    for b in bad[:60]: print(' ', b)
