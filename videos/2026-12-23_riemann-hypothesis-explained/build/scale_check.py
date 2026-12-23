"""Measures the 'to scale' drawings in the FINAL mp4 and prints them next to the values they should have (saved as ../scale_check.txt)."""
import os, subprocess, numpy as np
from PIL import Image
import base as B
import scenes_b as S
MP4 = os.path.join(B.HERE, '..', 'riemann-hypothesis-explained.mp4')
def grab(t):
    p = '/tmp/em_work/qc/sc.png'; subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{t:.3f}', '-i', MP4, '-frames:v', '1', p]); return np.asarray(Image.open(p).convert('RGB')).astype(float)
out = []
# 1. line-count bars (shrink scene): gold bar = 15,531,759 code lines, cyan sliver = 76,149 code lines
f = grab(B.nx('shrink') - 1.0)
row = f[297]; gold = np.where((row[:, 0] > 200) & (row[:, 1] > 150) & (row[:, 2] < 150))[0]; gw = gold.max() - gold.min() + 1
bgc = f[486:504, 224:234].mean((0, 1)); band = f[486:504, 200:234]                       # sliver: cyan added on top of the background, integrated over its columns (sub-pixel width); rows above the 'this sliver' arrow
cy = np.array(S.CYAN, float); frac = ((band - bgc) @ (cy - bgc)) / ((cy - bgc) @ (cy - bgc)); cw = float(np.clip(frac, 0, 1).mean(0).sum())
want = S.BW * S.COMPACT_CODE / S.LINES_CODE
fr = np.asarray(__import__('scenes').frame_im(B.nx('shrink') - 1.0).convert('RGB')).astype(float)           # the same frame before video compression
bg2 = fr[486:504, 224:234].mean((0, 1)); fr2 = ((fr[486:504, 200:234] - bg2) @ (cy - bg2)) / ((cy - bg2) @ (cy - bg2)); cw0 = float(np.clip(fr2, 0, 1).mean(0).sum())
out += ["Line-count bars (measured in the final video):",
        f"  original bar: {gw} px wide (drawn {S.BW}) = {S.LINES_CODE:,} lines of code",
        f"  compact sliver: drawn {cw0:.2f} px wide in the rendered frame (should be {want:.2f} px = {S.COMPACT_CODE:,} lines of code; it is drawn in 1/8-pixel steps) -> ratio {gw / cw0:.0f}x, true {S.LINES_CODE / S.COMPACT_CODE:.1f}x",
        f"  the same sliver measured in the final mp4 (after H.264 compression): {cw:.2f} px of cyan"]
# 2. six-week timeline (claude1 scene): Oct 6 at 330 px, Nov 16 (day 41) and Nov 20 (day 45) to scale
f = grab(B.nx('claude1') - 0.6); row = f[690]; g = np.where((row[:, 0] > 200) & (row[:, 1] > 150) & (row[:, 2] < 150) & (np.arange(B.W) > 300) & (np.arange(B.W) < 1620))[0]
out += ["Six-week timeline (Oct 6 -> Nov 20, 2026 = 45 days on 1,260 px, i.e. 28 px per day):",
        f"  gold span measured {g.min()} to {g.max()} px = {(g.max() - g.min() + 1) / 28:.1f} days (should be 41: Oct 6 -> Nov 16); the white end ticks, 6 px wide and centred on 330 and 1478 px, cover the last 3 px at each end: tick centre to tick centre = 1,148 px = 41.0 days"]
# 3. charts: where the code puts the data
out += ["Prime staircase chart (gauss scene): x = 230 + n / N * 1460 px, y = 890 - count / (1.08 * max) * 600 px; both curves use the same mapping (linear axes).",
        "Riemann-formula chart (waves scene): x = 170 + (x - 2) / 98 * 1580 px, y = 900 - value / 26.5 * 650 px (linear axes, x from 2 to 100).",
        "Error chart (plain scene): x logarithmic from 10 to 1,000,000; y linear, 0 to 570 (the bound reaches 549.7 at one million; the real error there is 129.5).",
        "Zeros-checked bars (check scene): logarithmic lengths, labelled as such on screen."]
open(os.path.join(B.HERE, '..', 'scale_check.txt'), 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
