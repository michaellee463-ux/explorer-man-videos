"""Places the narration clips (pause = silence wanted between the last audible sample of one line and the first of the next) -> timeline.json for the scenes and the mixer."""
import json, os
START, END, FPS = 0.03, float(os.environ.get('TAIL', '1.2')), 30
A = json.load(open('aud.json')); Lx = json.load(open('lines.json')); W = json.load(open('words.json')); T0 = []; t = START
for i, a in enumerate(A):
    T0.append(t)
    if i + 1 < len(A): t = max(t + a['dur'] + 0.02, t + a['dur'] - a['tail_q'] + a['pause'] - A[i + 1]['head_q'])
    else: t = t + a['dur']
if os.environ.get('KEEP') and os.path.exists(os.environ['KEEP']):   # after a re-voice: keep every line where it was, so finished frames of the other lines stay valid
    O = {l['key']: l['t0'] for l in json.load(open(os.environ['KEEP']))['lines']}; T0 = [O[a['key']] for a in A]; t = T0[-1] + A[-1]['dur']
    for i in range(len(A) - 1):
        gap = T0[i + 1] + A[i + 1]['head_q'] - (T0[i] + A[i]['dur'] - A[i]['tail_q']); assert T0[i] + A[i]['dur'] <= T0[i + 1] + 1e-6 and .25 <= gap <= 1.15, (A[i]['key'], round(gap, 3))
total = t + END; nf = int(round(total * FPS)); L = []
for a, l, t0 in zip(A, Lx, T0):
    L.append(dict(key=l['key'], say=l['say'], file=a['file'], t0=round(t0, 4), start=round(t0 + a['head_q'], 4), end=round(t0 + a['dur'] - a['tail_q'], 4), dur=a['dur'], ch=l.get('ch'), words=[[w, round(t0 + s, 3)] for w, s in W[a['key']]]))
json.dump(dict(total=nf / FPS, nframes=nf, fps=FPS, lines=L), open('timeline.json', 'w'), indent=1, ensure_ascii=False)
if __name__ == '__main__':
    print(f'total {nf / FPS:.2f} s = {int(nf / FPS // 60)}:{nf / FPS % 60:05.2f}, {nf} frames')
    for l in L: print(f"{l['key']:8s} {l['start']:7.2f} - {l['end']:7.2f}   {('CH ' + l['ch']) if l['ch'] else ''}")
