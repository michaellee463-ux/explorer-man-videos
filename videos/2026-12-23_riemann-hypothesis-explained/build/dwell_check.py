"""On-screen dwell check (added in step C, after the independent fact-check found three notes that were on screen for under a second).

RULE: every UNSPOKEN SENTENCE must stay readable for at least 3.0 s without a break.
  * text item  = one string drawn by a scene (digits are replaced by '#', so a running counter is one item). Lines of one paragraph (same font, size,
                 anchor and x, stacked no more than 1.7 line heights apart, on screen together) are joined into one item, and its dwell is the time
                 during which ALL of its lines are readable. The always-on status strip (HUD) is reported separately.
  * readable   = drawn at alpha >= 0.6 after the scene's cross-dissolve weight is applied (the same "clearly visible" level as overlap_check.py).
  * sentence   = an item with at least 4 words (tokens that contain a letter). Shorter labels are listed for information only.
  * unspoken   = fewer than half of its content words (stop words removed) are said by the narrator between 1.5 s before the item becomes readable
                 and 0.5 s after it stops being readable (word times from align.json, the same alignment the scenes use for their pops).
  * dwell      = the longest unbroken readable run, measured on every frame (30 per second) of the same scene code that renders the video.
Also listed: the reading speed (words per second of dwell) of every unspoken sentence, and any narrated item that is readable for under 1.0 s.

  python3 dwell_check.py [build_dir]   -> ../dwell_check.txt (only when run on this folder), /tmp/em_work/qc/dwell_rows.json and a printed summary.
Run it on a copy of an older build folder (build_dir) to test older code. Exit code 1 if the rule is broken.
"""
import sys, os, re, json
HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else HERE
sys.path.insert(0, BUILD)
import numpy as np
import base as B
from PIL import ImageDraw
from multiprocessing import Pool

A_MIN, MIN_DWELL, MIN_WORDS, FLASH, LINE_GAP = 0.6, 3.0, 4, 1.0, 1.7
REC = []
_orig_text = B.text


def _text(im, xy, s, size, col=B.WHITE, font=B.BLACK, anchor='mm', stroke=None, alpha=1.0, stroke_col=B.INK):
    if alpha > 0.004 and s and im.size == (B.W, B.H):
        box = ImageDraw.Draw(im).textbbox(xy, s, font=B.F(font, int(size)), anchor=anchor)
        REC.append((s, float(alpha), int(size), float(xy[0]), float(xy[1]), anchor, os.path.basename(font), tuple(int(round(v)) for v in box)))
    return _orig_text(im, xy, s, size, col, font, anchor, stroke, alpha, stroke_col)


B.text = _text                                                              # patched before the scene modules do `from base import *`
import scenes                                                               # noqa: E402

STOP = set("a an the of to in on at by for with and or but is are was were be been it its this that these those as than then so if not no yes "
           "has have had do does did can will would you your he his they them their we our i me my from into out up one all there here what who how".split())
WORD = r"[^\W\d_]+(?:['\u2019][^\W\d_]+)?"


def norm(s): return re.sub(r'\d[\d,.]*', '#', s)
def words(s): return re.findall(WORD, s.lower())
def stem(w):
    w = w.replace('\u2019', "'").split("'")[0]
    for suf in ('ing', 'ed', 'es', 's'):
        if len(w) > len(suf) + 2 and w.endswith(suf): return w[:-len(suf)]
    return w


def weight(i, t):
    """Cross-dissolve weight of scene i at time t (scenes.frame_im: the incoming scene fades in over XF seconds on top of the outgoing one)."""
    s = scenes.SC[i][0]; w = 1.0
    if i > 0 and t < s + scenes.XF: w = B.ease((t - s) / scenes.XF)
    if i + 1 < len(scenes.SC):
        s2 = scenes.SC[i + 1][0]
        if t >= s2: w = min(w, 1 - B.ease((t - s2) / scenes.XF))
    return w


def sample(job):
    i, f = job; t = f / B.FPS; REC.clear(); im = scenes.SC[i][1](t); n_scene = len(REC); scenes.hud(im, t); w = weight(i, t); out = {}
    for j, (s, a, size, x, y, anchor, font, box) in enumerate(REC):
        hud = j >= n_scene; key = ('HUD' if hud else scenes.SC[i][1].__name__, norm(s)); a_eff = a if hud else a * w
        if key not in out or a_eff > out[key][0]: out[key] = (a_eff, size, s, x, y, anchor, font, box)
    return f, out


def spoken_words():
    al = json.load(open(os.path.join(BUILD, 'align.json'))); out = []
    for l, t0 in zip(B.LINES, B.T0):
        an = al[l['key']]
        for m in re.finditer(WORD, l['say']):
            out.append((t0 + float(np.interp(m.start(), [c for c, _ in an], [x for _, x in an])), stem(m.group(0).lower())))
    return out


def longest_run(frames):
    fr = sorted(frames)
    if not fr: return None
    runs = []; a0 = p = fr[0]
    for f in fr[1:]:
        if f != p + 1: runs.append((a0, p)); a0 = f
        p = f
    runs.append((a0, p)); return max(runs, key=lambda r: r[1] - r[0])


def mmss(t): return f"{int(t // 60)}:{t % 60:04.1f}"


if __name__ == '__main__':
    jobs = []
    for i, (s, fn) in enumerate(scenes.SC):
        e = (scenes.SC[i + 1][0] + scenes.XF) if i + 1 < len(scenes.SC) else B.NFRAMES / B.FPS
        jobs += [(i, f) for f in range(max(0, int(np.floor(s * B.FPS))), min(B.NFRAMES, int(np.ceil(e * B.FPS)) + 1)) if s <= f / B.FPS < e or (i == 0 and f == 0)]
    with Pool(4) as pool: res = pool.map(sample, jobs, chunksize=32)
    tl = {}                                                                  # (scene, item) -> readable frames + the geometry of its first readable draw
    for f, out in sorted(res, key=lambda r: r[0]):
        for key, (a, size, s, x, y, anchor, font, box) in out.items():
            d = tl.setdefault(key, {'fr': set(), 'geo': None, 'ex': s, 'seen': f})
            if a >= A_MIN:
                d['fr'].add(f)
                if d['geo'] is None: d['geo'] = (size, x, y, anchor, font, box); d['ex'] = s
    # join the lines of one paragraph
    items = []
    for sc in dict.fromkeys(k[0] for k in tl):
        ls = sorted([(k, d) for k, d in tl.items() if k[0] == sc and d['geo']], key=lambda kd: (kd[1]['geo'][2], kd[1]['geo'][1])); used = set()
        for n, (k, d) in enumerate(ls):
            if n in used: continue
            block = [(k, d)]; used.add(n); grown = True
            while grown:
                grown = False; size, x, y, anchor, font, _ = block[-1][1]['geo']
                for m, (k2, d2) in enumerate(ls):
                    if m in used or sc == 'HUD' or not words(d2['ex']) or not words(block[-1][1]['ex']): continue
                    s2, x2, y2, an2, f2, _ = d2['geo']
                    if an2 == anchor and f2 == font and abs(s2 - size) <= 1 and abs(x2 - x) <= 2 and 0 < y2 - y <= LINE_GAP * size and (d2['fr'] & block[0][1]['fr']):
                        block.append((k2, d2)); used.add(m); grown = True; break
            fr = set.intersection(*[d_['fr'] for _, d_ in block]); boxes = [d_['geo'][5] for _, d_ in block]
            items.append(dict(scene=sc, ex=' / '.join(d_['ex'] for _, d_ in block), lines=len(block), fr=fr, size=block[0][1]['geo'][0],
                              box=[min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes)]))
        items += [dict(scene=sc, ex=d['ex'], lines=1, fr=set(), size=0, box=None) for k, d in tl.items() if k[0] == sc and not d['geo']]
    SW = spoken_words(); rows = []
    for it in items:
        run = longest_run(it['fr'])
        if run is None: rows.append(dict(scene=it['scene'], ex=it['ex'], lines=it['lines'], t0=None, t1=None, dwell=0.0, nw=len(words(it['ex'])), spoken=None, box=None, size=0)); continue
        t0 = run[0] / B.FPS; t1 = (run[1] + 1) / B.FPS; ws = words(it['ex'].replace(' / ', ' ')); cw = [stem(w) for w in ws if w not in STOP] or [stem(w) for w in ws]
        said = {w for tt, w in SW if t0 - 1.5 <= tt <= t1 + 0.5}; frac = (sum(1 for w in cw if w in said) / len(cw)) if cw else 1.0
        rows.append(dict(scene=it['scene'], ex=it['ex'], lines=it['lines'], t0=t0, t1=t1, dwell=t1 - t0, nw=len(ws), spoken=frac, box=it['box'], size=it['size']))
    rows.sort(key=lambda r: (r['t0'] if r['t0'] is not None else 1e9, r['ex']))
    vis = [r for r in rows if r['t0'] is not None and r['scene'] != 'HUD']; hud = [r for r in rows if r['t0'] is not None and r['scene'] == 'HUD' and r['nw'] >= 2]
    sent = [r for r in vis if r['nw'] >= MIN_WORDS and r['spoken'] < 0.5]
    bad = [r for r in sent if r['dwell'] < MIN_DWELL - 1e-6]
    flash = [r for r in vis if r['dwell'] < FLASH and r not in bad and r['nw'] >= 1 and re.search(r'[^\W\d_]{2}', r['ex']) and '#' not in norm(r['ex'])]
    short = [r for r in vis if 2 <= r['nw'] < MIN_WORDS and r['spoken'] < 0.5 and r['dwell'] < MIN_DWELL and r not in flash]
    def line(r): return f"  {mmss(r['t0'])}-{mmss(r['t1'])}  {r['dwell']:5.2f} s  {r['nw']:2d} words  {r['nw'] / r['dwell']:4.1f} w/s  spoken {r['spoken']:4.0%}  {r['scene'][3:]:8s} '{r['ex']}'"
    out = [f"On-screen dwell check: {len(scenes.SC)} scenes, every frame ({len(jobs)} scene-frames; {len(tl)} different strings, {len(vis)} text items after joining paragraph lines).",
           f"Rule: an unspoken sentence ({MIN_WORDS}+ words, under half of its content words narrated while it is up) must be readable (alpha >= {A_MIN:g}) for {MIN_DWELL:g} s or longer.",
           f"Unspoken sentences found: {len(sent)}; shortest dwell {min(r['dwell'] for r in sent):.2f} s; fastest reading speed {max(r['nw'] / r['dwell'] for r in sent):.1f} words per second.",
           f"VIOLATIONS (unspoken sentence readable for under {MIN_DWELL:g} s): {len(bad)}"] + [line(r) for r in bad]
    out += ['RESULT: ' + ('FAIL' if bad else 'PASS'), '',
            f"For information, narrated text readable for under {FLASH:g} s (it is said aloud as it appears; counters excluded): {len(flash)}"] + [line(r) for r in flash]
    out += [f"For information, short unspoken labels (2 or 3 words) readable for under {MIN_DWELL:g} s: {len(short)}"] + [line(r) for r in short]
    out += [f"Status strip (HUD): {len(hud)} items of 2+ words, shortest dwell {min(r['dwell'] for r in hud):.1f} s."] if hud else []
    out += ['', 'All unspoken sentences, shortest dwell first (lines of one paragraph are joined with " / "):'] + [line(r) for r in sorted(sent, key=lambda r: r['dwell'])]
    out += ['', 'Narrated sentences (4+ words, half or more of the content words are spoken while they are up), shortest dwell first:']
    out += [line(r) for r in sorted([r for r in vis if r['nw'] >= MIN_WORDS and r['spoken'] >= 0.5], key=lambda r: r['dwell'])]
    print('\n'.join(out))
    if BUILD == HERE: open(os.path.join(HERE, '..', 'dwell_check.txt'), 'w').write('\n'.join(out) + '\n')
    os.makedirs('/tmp/em_work/qc', exist_ok=True)
    json.dump(dict(build=BUILD, rows=rows), open('/tmp/em_work/qc/dwell_rows' + ('' if BUILD == HERE else '_other') + '.json', 'w'), ensure_ascii=False, indent=0)
    sys.exit(1 if bad else 0)
