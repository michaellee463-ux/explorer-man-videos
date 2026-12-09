"""Measures the 'to scale' drawings in the FINAL mp4 and prints them next to the values they should have (saved as ../scale_check.txt)."""
import os, subprocess, math, numpy as np
from PIL import Image
import base as B
import scenes_a as A
MP4 = os.path.join(B.HERE, '..', 'is-time-travel-possible.mp4')
def grab(t):
    p = '/tmp/em_work/qc/sc.png'; subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{t:.3f}', '-i', MP4, '-frames:v', '1', p]); return np.asarray(Image.open(p).convert('RGB')).astype(int)
out = []
# 1. GPS diagram: Earth radius, ISS ring, GPS ring measured along 72 rays from the centre of the diagram
f = grab(B.st('gps') + 2.4); cx, cy = 505, 612; gold = []; cyan = []; earth = []
for k in range(72):
    th = 2 * math.pi * k / 72; prof = np.array([f[int(round(cy - r * math.sin(th))), int(round(cx + r * math.cos(th)))] for r in range(0, 420)])
    g = [r for r in range(300, 420) if prof[r][0] > 190 and prof[r][1] > 150 and prof[r][2] < 150 and prof[r][0] - prof[r][2] > 70]
    c = [r for r in range(86, 100) if prof[r][2] > 170 and prof[r][1] > 150 and prof[r][0] < 150]
    if g: gold.append(np.mean(g))
    if c: cyan.append(np.mean(c))
    lum = prof[:, :].sum(1); inner = lum[40:70].mean()
    if inner > 150:                                                           # lit side only: where brightness falls to half of the disc's value
        e = [r for r in range(70, 100) if lum[r] < inner * 0.5]
        if e: earth.append(e[0] - 0.5)
Re = float(np.median(earth)); out += ["GPS diagram (measured in the final video, pixels from the diagram centre):",
        f"  Earth radius {Re:.1f} px (drawn 85) · ISS ring {np.median(cyan):.1f} px = {np.median(cyan) / 85:.3f} Earth radii (should be 1.064) · GPS ring {np.median(gold):.1f} px = {np.median(gold) / 85:.3f} Earth radii (should be 4.17)"]
# 2. ladder: where each rung and tick is drawn (pixels) against log10(seconds)
out += ["Time-jump ladder (logarithmic; y = 950 - (log10(seconds) + 8.5) / 22.8 * 710 px, i.e. 31.14 px per factor of ten):"]
for key, sec, title, val, yl in A.LAD: out.append(f"  rung {title:38s} {sec:10.3g} s  log10 {math.log10(sec):6.2f}  y = {A.ly(sec):6.1f} px")
for sec, lab in A.LTICKS: out.append(f"  tick {lab:38s} {sec:10.3g} s  log10 {math.log10(sec):6.2f}  y = {A.ly(sec):6.1f} px")
f = grab(B.st('fverdict') + 3.0); col = f[:, 1342]; ys = [y for y in range(230, 960) if col[y][0] > 220 and col[y][1] > 170 and col[y][2] < 140]
runs = []; 
for y in ys:
    if runs and y - runs[-1][-1] <= 2: runs[-1].append(y)
    else: runs.append([y])
out.append("  gold rung markers found on the axis in the final video at y = " + ", ".join(f"{np.mean(r):.0f}" for r in runs if len(r) >= 8) + " px (should match the rung rows above)")
# 3. time-stretch curve
out += ["Time-stretch curve (x = 200 + 740 v px, y = 890 - (gamma - 1) / 9 * 560 px):"] + [f"  v = {v:5.3f}  gamma = {1 / math.sqrt(1 - v * v):6.3f}" for v in (0.5, 0.9, 0.99, 0.995)]
open(os.path.join(B.HERE, '..', 'scale_check.txt'), 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
