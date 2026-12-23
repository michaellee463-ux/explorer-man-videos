"""Dwell of every unspoken sentence, MEASURED IN THE FINAL MP4 (run after dwell_check.py and render.py mux). Writes ../dwell_mp4.txt.
dwell_check.py works from the scene code; this script checks the same thing on the pixels that viewers get. For each unspoken sentence it takes the
text's box, renders the scene once with the text fully up (the reference pattern), decodes the mp4 frames around the time the text is on screen, and
projects every frame's box onto that pattern (after removing the box mean): the result is about 0 when the text is absent and about 1 when it is fully
drawn. 'Readable' = 0.6 or more, the same level as in dwell_check.py. The dwell is the longest unbroken run of readable frames.
  python3 dwell_mp4.py      (needs /tmp/em_work/qc/dwell_rows.json from dwell_check.py)"""
import json, os, subprocess, sys
import numpy as np
import base as B
import scenes
MP4 = os.path.join(B.HERE, '..', 'riemann-hypothesis-explained.mp4')
rows = json.load(open('/tmp/em_work/qc/dwell_rows.json'))['rows']
sent = [r for r in rows if r['t0'] is not None and r['scene'] != 'HUD' and r['nw'] >= 4 and r['spoken'] < 0.5]
PRE, POST, A_MIN = 1.5, 1.2, 0.6


def gray(im): return np.asarray(im.convert('L')).astype(np.float32)
def mmss(t): return f"{int(t // 60)}:{t % 60:04.1f}"


out_rows = []
for r in sent:
    x0, y0, x1, y1 = r['box']; x0 = max(0, x0 - 3); y0 = max(0, y0 - 3); x1 = min(B.W, x1 + 3); y1 = min(B.H, y1 + 3); w = (x1 - x0) // 2 * 2; h = (y1 - y0) // 2 * 2
    tm = (r['t0'] + r['t1']) / 2; ref = gray(scenes.frame_im(tm))[y0:y0 + h, x0:x0 + w]; ref = ref - ref.mean(); den = float((ref * ref).sum())
    f0 = max(0, int(round((r['t0'] - PRE) * B.FPS))); f1 = min(B.NFRAMES, int(round((r['t1'] + POST) * B.FPS))); n = f1 - f0
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-ss', f'{f0 / B.FPS:.4f}', '-i', MP4, '-frames:v', str(n), '-vf', f'crop={w}:{h}:{x0}:{y0},format=gray', '-f', 'rawvideo', '-'])
    fr = np.frombuffer(raw, np.uint8).astype(np.float32).reshape(-1, h, w); amp = np.array([float(((f - f.mean()) * ref).sum()) / den for f in fr])
    on = amp >= A_MIN; best = (0, 0); k = 0
    while k < len(on):
        if on[k]:
            j = k
            while j + 1 < len(on) and on[j + 1]: j += 1
            if j - k + 1 > best[1] - best[0]: best = (k, j + 1)
            k = j + 1
        else: k += 1
    m0 = (f0 + best[0]) / B.FPS; m1 = (f0 + best[1]) / B.FPS
    out_rows.append((r, m0, m1, float(amp.max())))
dev = [abs((m1 - m0) - r['dwell']) for r, m0, m1, _ in out_rows]
short = [x for x in out_rows if x[2] - x[1] < 3.0 - 1e-6]
out = [f"Dwell measured in the final mp4 for the {len(out_rows)} unspoken sentences found by dwell_check.py (text box projected on its reference pattern; readable = {A_MIN:g} or more).",
       f"Shortest measured dwell: {min(m1 - m0 for _, m0, m1, _ in out_rows):.2f} s. Measured dwell under 3 s: {len(short)}. Largest difference from the scene-code figure: {max(dev):.2f} s (mean {np.mean(dev):.2f} s).",
       'RESULT: ' + ('PASS' if not short else 'CHECK'), '',
       'measured in mp4      dwell   (scene code)  peak  scene    text']
for r, m0, m1, pk in sorted(out_rows, key=lambda x: x[2] - x[1]):
    out.append(f"  {mmss(m0)}-{mmss(m1)}  {m1 - m0:5.2f} s  ({r['dwell']:5.2f} s)   {pk:4.2f}  {r['scene'][3:]:8s} '{r['ex']}'")
open(os.path.join(B.HERE, '..', 'dwell_mp4.txt'), 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
