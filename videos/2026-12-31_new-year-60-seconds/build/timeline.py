"""Places the narration on the real 60-second clock. T0 = the moment the ball starts to move. Lines hook..sun2 are spread evenly so sun2 ends 2.4 s before THREE;
THREE / TWO / ONE / HAPPY NEW YEAR start exactly at 57 / 58 / 59 / 60 s on the clock (measured from the first audible sample)."""
import json
T0, FPS, START, END = 2.40, 30, 0.03, 0.75
A = json.load(open('aud.json')); Lx = json.load(open('lines.json')); W = json.load(open('words.json')); K = [a['key'] for a in A]; i3 = K.index('c3'); pin = dict(c3=57, c2=58, c1=59, zero=60)
def place(extra):
    p = []; t = START
    for i in range(i3):
        a = A[i]; p.append(t)
        if i + 1 < i3: t = t + a['dur'] - a['tail_q'] + a['pause'] + (extra if i > 0 else 0) - A[i + 1]['head_q']
    a = A[i3 - 1]; return p, p[-1] + a['dur'] - a['tail_q']
goal = T0 + 57 - 1.9; lo, hi = -.3, 2.
for _ in range(50):
    m = (lo + hi) / 2; lo, hi = (m, hi) if place(m)[1] < goal else (lo, m)
P, e = place(lo); print('extra pause per gap', round(lo, 3)); assert -.12 < lo < .45
for a in A[i3:]:
    if a['key'] in pin: P.append(T0 + pin[a['key']] - a['head_q'])
    else: P.append(P[-1] + A[len(P) - 1]['dur'] - A[len(P) - 1]['tail_q'] + .55 - a['head_q'])
total = P[-1] + A[-1]['dur'] + END; nf = round(total * FPS); L = []
for a, l, t0 in zip(A, Lx, P): L.append(dict(key=l['key'], say=l['say'], file=a['file'], t0=round(t0, 4), start=round(t0 + a['head_q'], 4), end=round(t0 + a['dur'] - a['tail_q'], 4), dur=a['dur'], words=[[w, round(t0 + s, 3)] for w, s in W[a['key']]]))
for x, y in zip(L, L[1:]): assert x['t0'] + x['dur'] <= y['t0'] + 1e-3 or x['end'] < y['start'] - .1, (x['key'], y['key'])
json.dump(dict(total=nf / FPS, nframes=nf, fps=FPS, T0=T0, lines=L), open('timeline.json', 'w'), indent=1, ensure_ascii=False)
print(f'total {nf / FPS:.2f} s, {nf} frames'); [print(f"{l['key']:8s} {l['start']:6.2f} - {l['end']:6.2f}   clock {T0 + 60 - l['start']:5.1f}") for l in L]
