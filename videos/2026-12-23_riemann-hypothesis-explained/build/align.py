"""Phrase timing inside each narration clip. Silent gaps (>= 100 ms) in the Kokoro audio are matched to punctuation in the text
(the assignment that best fits a steady speaking rate), so on-screen events land on the spoken phrase.
Writes align.json: for every line, anchors [(char_index, seconds_into_clip)]; scenes interpolate linearly in between."""
import json, os, re, itertools, numpy as np, soundfile as sf
import base as R
SR = 24000; out = {}; rep = []
OVERRIDE = {'primes': [('Two,', 4.91), ('eleven.', 6.90), ('Every other', 7.69), ("They're the atoms", 11.25)],
            'nov20': [('Levent Alp', 3.15), ('It said:', 8.92), ('I believe I have', 9.65)],
            'verify': [('Dozens of people', 4.06), ('Independent programs', 5.83), ('About a day later', 8.54), ('the proof is correct', 12.90)],
            'aug': [('It tested', 5.78), ('None of them', 8.07)],
            'mit': [('we know now', 2.65), ('But an argument', 5.70), ('By that standard', 8.57), ('And for some', 11.19)]}
for a, l in zip(R.AUD, R.LINES):
    w, sr = sf.read(os.path.join(R.HERE, a['file']), dtype='float32'); s = l['say']; n = len(s)
    idx = np.where(np.abs(w) > 0.012)[0]; a0, a1 = idx[0] / SR, (idx[-1] + 1) / SR
    d = np.diff(idx); gaps = [(idx[i] / SR, idx[i + 1] / SR) for i in np.where(d > 0.10 * SR)[0]]
    bounds = sorted(set(m.end() for m in re.finditer(r'(\.\.\.|[.?!:,;])\s+', s)))
    speech = (a1 - a0) - sum(g1 - g0 for g0, g1 in gaps)
    gpos = []; acc = 0.0
    for g0, g1 in gaps: gpos.append((g0 - a0) - acc); acc += g1 - g0                      # position of each gap on the speech-only clock
    bpos = [b / n * speech for b in bounds]
    best = None
    k = min(len(gaps), len(bounds))
    if k:
        for gi in itertools.combinations(range(len(gaps)), k):
            for bi in itertools.combinations(range(len(bounds)), k):
                cost = sum((gpos[g] - bpos[b]) ** 2 for g, b in zip(gi, bi))
                if best is None or cost < best[0]: best = (cost, gi, bi)
    anchors = [(0, a0)]
    if best:
        for g, b in zip(best[1], best[2]):
            if abs(gpos[g] - bpos[b]) < 0.7: anchors.append((bounds[b], gaps[g][1]))
    anchors.append((n, a1)); anchors = sorted(set(anchors))
    if a['key'] in OVERRIDE:                                                                # read off the gap list by hand where the automatic match was ambiguous
        anchors = [(0, a0)] + [(s.index(ph), tt) for ph, tt in OVERRIDE[a['key']]] + [(n, a1)]
    out[a['key']] = anchors
    rep.append(f"{a['key']:8s} gaps {len(gaps)} matched {len(anchors) - 2}: " + ' | '.join(f"{t:.2f}s→“{s[c:c + 22]}”" for c, t in anchors[1:-1]))
json.dump(out, open(os.path.join(R.HERE, 'align.json'), 'w')); print('\n'.join(rep))
