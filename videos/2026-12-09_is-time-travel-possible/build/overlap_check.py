"""Text overprint check (added in step C after the fact-check caught two lines drawn on the same spot under the time-stretch chart).
Every text() call made while a scene draws is recorded (string, ink box, alpha). At each sampled time, for the scene that is on screen plus the HUD,
any two different text items that are both clearly visible (alpha >= 0.6) and whose ink boxes overlap by 20% or more of the smaller box are flagged.
An overlap that lasts 0.5 s or longer is a STANDING OVERPRINT (a defect). A shorter one is listed as a brief hand-over (one text fading out while its
replacement pops in) for a human to look at.
  python3 overlap_check.py [build_dir] [step_seconds]   -> ../overlap_check.txt (only when run on this folder) and a printed summary
Run it on another copy of the build folder (build_dir) to test older code. Exit code 1 if there is a standing overprint."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else HERE
STEP = float(sys.argv[2]) if len(sys.argv) > 2 else 0.2
sys.path.insert(0, BUILD)
import base as B
from PIL import ImageDraw
from multiprocessing import Pool

REC = []
_orig_text = B.text


def _text(im, xy, s, size, col=B.WHITE, font=B.BLACK, anchor='mm', stroke=None, alpha=1.0, stroke_col=B.INK):
    if alpha > 0.004 and s and im.size == (B.W, B.H):                      # full-frame draws only (sprites such as the invitation card have their own coordinates)
        box = ImageDraw.Draw(im).textbbox(xy, s, font=B.F(font, int(size)), anchor=anchor)
        REC.append((s, tuple(int(round(v)) for v in box), float(alpha)))
    return _orig_text(im, xy, s, size, col, font, anchor, stroke, alpha, stroke_col)


B.text = _text                                                              # patched before the scene modules do `from base import *`
import scenes                                                               # noqa: E402

A_MIN, FRAC, STANDING = 0.6, 0.20, 0.5


def check_time(job):
    i, t = job; REC.clear()
    im = scenes.SC[i][1](t); scenes.hud(im, t)
    items = [r for r in REC if r[2] >= A_MIN]; found = []
    for a in range(len(items)):
        for b in range(a + 1, len(items)):
            (s1, b1, a1), (s2, b2, a2) = items[a], items[b]
            if s1 == s2 and b1 == b2: continue
            w = min(b1[2], b2[2]) - max(b1[0], b2[0]); h = min(b1[3], b2[3]) - max(b1[1], b2[1])
            if w <= 0 or h <= 0: continue
            small = min((b1[2] - b1[0]) * (b1[3] - b1[1]), (b2[2] - b2[0]) * (b2[3] - b2[1]))
            if small > 0 and w * h / small >= FRAC: found.append((i, round(t, 2), s1, b1, s2, b2, round(w * h / small, 2)))
    return len(REC), found


if __name__ == '__main__':
    jobs = []
    for i, (s, fn) in enumerate(scenes.SC):
        e = (scenes.SC[i + 1][0] + scenes.XF) if i + 1 < len(scenes.SC) else B.NFRAMES / B.FPS      # a scene is on screen until the next one has fully faded in
        t = max(0.0, s)
        while t < e - 1e-9: jobs.append((i, t)); t += STEP
    with Pool(4) as pool: res = pool.map(check_time, jobs, chunksize=16)
    ncalls = sum(r[0] for r in res); flagged = [f for r in res for f in r[1]]
    groups = {}
    for i, t, s1, b1, s2, b2, fr in flagged: groups.setdefault((i, s1, b1, s2, b2), []).append((t, fr))
    rows = sorted(groups.items(), key=lambda kv: kv[1][0][0])
    def dur(v): return v[-1][0] - v[0][0] + STEP
    standing = [(k, v) for k, v in rows if dur(v) >= STANDING]; brief = [(k, v) for k, v in rows if dur(v) < STANDING]
    def line(k, v):
        i, s1, b1, s2, b2 = k
        return f"  scene {scenes.SC[i][1].__name__}  {v[0][0]:.2f}-{v[-1][0] + STEP:.2f} s  overlap {max(f for _, f in v):.0%}:  '{s1}' {b1}  x  '{s2}' {b2}"
    out = [f"Text overprint check: {len(scenes.SC)} scenes + HUD, sampled every {STEP:g} s ({len(jobs)} scene-times, {ncalls} text draws recorded).",
           f"Flag = two different text items both at alpha >= {A_MIN:g} whose ink boxes overlap by >= {FRAC:.0%} of the smaller box.",
           f"Standing overprints (lasting {STANDING:g} s or longer): {len(standing)}"] + [line(k, v) for k, v in standing]
    out += [f"Brief hand-overs (shorter than {STANDING:g} s: one text fading out while its replacement pops in): {len(brief)}"] + [line(k, v) for k, v in brief]
    out.append('RESULT: ' + ('FAIL' if standing else 'PASS'))
    print('\n'.join(out))
    if BUILD == HERE: open(os.path.join(HERE, '..', 'overlap_check.txt'), 'w').write('\n'.join(out) + '\n')
    sys.exit(1 if standing else 0)
