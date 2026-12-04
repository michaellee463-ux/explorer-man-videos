"""Check, on the finished file, that every sword cut is on the same frame as its sound.
Video: the cut line must be absent on frame F-1 and present on frame F (F = contact frame from the timeline).
Audio: the hit's onset in the muxed soundtrack must sit at F/30 s.   Usage: python3 sync_check.py VIDEO.mp4"""
import json, os, subprocess, sys
import numpy as np, soundfile as sf
from geom import W, H, FPS, P, CX, TY0
HERE = os.path.dirname(os.path.abspath(__file__)); video = sys.argv[1]
cuts = json.load(open(os.path.join(HERE, 'cuts.json'))); cuts = [c for c in cuts if c['F'] > 0]
# ---------------- video: read frames F-1 and F for every cut in one pass
want = sorted(set([c['F'] - 1 for c in cuts] + [c['F'] for c in cuts]))
x0, x1, y0, y1 = CX - 4, CX + 4, TY0 + 8, TY0 + 8 + 158                    # a strip on the centre line, top of the piece (even sizes: 4:2:0 video)
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', video, '-vf', f'crop={x1 - x0}:{y1 - y0}:{x0}:{y0}', '-fps_mode', 'passthrough', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'],
                     stdout=subprocess.PIPE, check=True).stdout
n = (x1 - x0) * (y1 - y0); k = len(raw) // n; arr = np.frombuffer(raw[:k * n], np.uint8).reshape(k, n)
lum = {f: float(arr[f].mean()) for f in want if f < k}
print('frames decoded', k)
ok = 0; bad = []
for c in cuts:
    d = lum[c['F']] - lum[c['F'] - 1]
    if d > 25: ok += 1
    else: bad.append((c['F'], c['kind'], round(lum[c['F'] - 1], 1), round(lum[c['F']], 1)))
print(f'VIDEO: cut line first appears on the contact frame for {ok} of {len(cuts)} cuts'); print('  exceptions:', bad[:12])
# ---------------- audio: onset of each hit in the muxed track
wav = os.path.join(HERE, 'check', 'muxed.wav'); os.makedirs(os.path.dirname(wav), exist_ok=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', video, '-ac', '1', '-ar', '48000', wav], check=True)
x, sr = sf.read(wav); hp = np.abs(np.diff(x, n=2, prepend=[0, 0])); win = int(0.0015 * sr); env = np.convolve(hp, np.ones(win) / win, 'same')
offs = []
for c in cuts:
    i = int(round(c['F'] / FPS * sr)); a = max(0, i - int(0.020 * sr)); b = i + int(0.020 * sr); seg = env[a:b]
    pre = env[max(0, i - int(0.012 * sr)):max(1, i - int(0.003 * sr))].mean(); peak = seg.max()
    thr = pre + 0.30 * (peak - pre); j = int(np.argmax(seg > thr)); offs.append((a + j - i) / sr * 1000)
offs = np.array(offs)
print(f'AUDIO: onset minus contact time over {len(offs)} cuts: median {np.median(offs):+.2f} ms, mean {offs.mean():+.2f} ms, min {offs.min():+.2f}, max {offs.max():+.2f}; within ±8 ms: {(np.abs(offs) <= 8).sum()}; one frame = 33.3 ms')
