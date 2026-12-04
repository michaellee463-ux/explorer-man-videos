"""Build the pack an independent checker gets: every word on screen (check/script_for_check.md) and one still per caption
taken from the FINISHED video file (check/final/NN_m-ss_fFRAME.jpg), so the check is of what viewers will really see.
Usage: python3 check_pack.py ../cut-omniverse-in-half.mp4"""
import os, subprocess, sys, shutil
from timeline import TL as T, FPS, U, NT, WT, LY
import render as R
HERE = os.path.dirname(os.path.abspath(__file__)); video = sys.argv[1]
CK = os.path.join(HERE, 'check'); FIN = os.path.join(CK, 'final')
def ts(f, tenth=True):
    s = f / FPS; return f'{int(s // 60)}:{s % 60:04.1f}' if tenth else f'{int(s // 60)}:{int(s % 60):02d}'
L = ['# On-screen text, in order (no narration: sound effects and text only)', '',
     'Format: time · caption (bottom of screen). *asterisks* = gold highlight; ^{..} = superscript, so 10^{10^{122}} is ten to the power (ten to the power 122).', '',
     '## Frame 1 (0:00–0:04) headline',
     'CUT THE OMNIVERSE IN HALF · again. and again. and again. · HOW MANY CUTS UNTIL THE SMALLEST LENGTH PHYSICS CAN DESCRIBE?', '', '## Captions']
caps = sorted(T.caps)
for a0, a1, t in caps: L.append(f'- {ts(a0)}–{ts(a1)} · {t}')
L += ['', '## Read-out panels (right side of the screen)']
for f, h in T.huds:
    m = h.get('mode')
    if m == 'hook': continue
    if m == 'theory':
        L.append(f"- {ts(f)} · THEORY panel · tag: {h.get('tag')} · title: {h['title']} · value: {h.get('value')} {h.get('unit') or ''} · notes: {' | '.join(h.get('sub', []))} · cuts made: {h.get('cuts')}")
    elif m == 'guth':
        L.append(f"- {ts(f)} · THEORY panel (live) · tag: {h.get('tag')} · title: OUR WHOLE UNIVERSE (at least) · WIDTH OF THE PIECE counts down from {R.fmt_len(WT)}, halving with each of {NT} cuts, to {R.fmt_len(U)} · notes: inflation theory (Alan Guth’s worked example): at least 10^23 × larger than what we can see | its true size is unknown · CUTS MADE n / 77")
    elif m == 'meas':
        L.append(f"- {ts(f)} · MEASURED panel: CUT n / ? (the total 205 is hidden until the reveal), WIDTH OF THE PIECE = 93 billion light-years ÷ 2^n, a label for the object at each stop, progress bar 0–205" + (' · REVEAL: / 205 shown' if h.get('reveal') else ''))
    elif m == 'summary':
        L.append(f"- {ts(f)} · SUMMARY panel: OMNIVERSE → WHAT WE CAN SEE: > 10^(10^122) cuts · using one of the biggest sizes ever calculated | WHAT WE CAN SEE → PLANCK LENGTH: 205 cuts · every one of them shown, drawn to scale")
L += ['', '## Stops in the measured zone (label and sub-line in the read-out; the picture inside the piece is drawn to scale)']
for o in R.OBJ:
    n = o['hero']; w = U / 2 ** n
    L.append(f"- cut {n}: piece width shown = {R.fmt_len(w)} · label: {o['label']} · sub-line: {o['sub']} · object size used = {o['size']:.4g} m = {100 * o['size'] / w:.1f}% of the piece")
L += ['', '## Words drawn inside the piece',
      '- theory, Tegmark stop: EVERYTHING WE CAN SEE ··· AN EXACT COPY · about 10^(10^115) meters apart · dots not to scale',
      '- last theory cuts: a ring labelled EVERYTHING WE CAN SEE around the observable universe (0.8% of the piece at theory cut 70, doubling each cut to 100% at cut 77)',
      '- cuts 0–22: a YOU ARE HERE marker', '- cut 14: MILKY WAY ··· ANDROMEDA · 2.5 million light-years · both galaxies drawn to scale',
      '- cut 33: SUN ··· PROXIMA CENTAURI · 4.2 light-years · star dots not to scale',
      '- cut 46: orbits of the eight planets (SATURN, JUPITER, URANUS, NEPTUNE, SUN labelled) · orbits to scale · planet dots not to scale',
      '- cut 60: EARTH ··· MOON · 384,400 km · sizes and distance to scale', '- cut 121: dashed ring labelled 0.1 nm on the hydrogen atom',
      '- cuts 141–203: a large faint question mark', '', '## Chapter pills shown in the video']
for f, t in T.chapters: L.append(f'{ts(f, False)} {t}')
os.makedirs(CK, exist_ok=True); open(os.path.join(CK, 'script_for_check.md'), 'w').write('\n'.join(L) + '\n')
# ---------------- stills: frame 0, the middle of every caption, and the last second
frames = sorted(set([0, 60] + [(a0 + a1) // 2 for a0, a1, _ in caps] + [T.total - 20]))
shutil.rmtree(FIN, ignore_errors=True); os.makedirs(FIN)
sel = '+'.join(f'eq(n\\,{f})' for f in frames)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', video, '-vf', f"select='{sel}'", '-fps_mode', 'passthrough', '-q:v', '3', os.path.join(FIN, 'tmp_%03d.jpg')], check=True)
for i, f in enumerate(frames):
    s = int(f / FPS); os.rename(os.path.join(FIN, f'tmp_{i + 1:03d}.jpg'), os.path.join(FIN, f'{i:02d}_{s // 60}-{s % 60:02d}_f{f}.jpg'))
print('wrote script_for_check.md and', len(frames), 'stills from', video)
