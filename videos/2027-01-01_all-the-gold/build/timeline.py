"""Places the narration: each line starts 'pause' seconds after the last audible sample of the line before. The last line runs straight into frame 0 (loop)."""
import json
FPS, START, END = 30, 0.10, 0.22
A = json.load(open('aud.json')); Lx = json.load(open('lines.json')); W = json.load(open('words.json')); t = START; L = []
for a, l in zip(A, Lx):
    t0 = t - a['head_q']; e = t0 + a['dur'] - a['tail_q']
    L.append(dict(key=l['key'], say=l['say'], file=a['file'], t0=round(t0, 4), start=round(t, 4), end=round(e, 4), dur=a['dur'], words=[[w, round(t0 + s, 3)] for w, s in W[a['key']]])); t = e + l['pause']
nf = round((L[-1]['end'] + END) * FPS)
json.dump(dict(total=nf / FPS, nframes=nf, fps=FPS, lines=L), open('timeline.json', 'w'), indent=1, ensure_ascii=False)
print(f'total {nf / FPS:.2f} s, {nf} frames'); [print(f"{l['key']:8s} {l['start']:6.2f} - {l['end']:6.2f}") for l in L]
