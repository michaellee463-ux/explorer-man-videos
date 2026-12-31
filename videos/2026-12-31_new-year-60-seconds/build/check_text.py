"""Checks every text drawn in the video (10 frames per second, from render.js audit): inside the frame, no overlapping texts, and on-screen time of every text of 4+ words.
A 4+ word text that is on screen for less than 3 s must be spoken at that moment (it is listed so it can be compared with the narration)."""
import json, re, collections, sys
A = json.load(open('../text_audit.json')); TL = json.load(open('timeline.json')); out = []; bad = 0
def say(s): out.append(s); print(s)
seen = collections.OrderedDict(); ov = collections.OrderedDict(); oob = {}
for fr in A:
    t = fr['t']; it = [i for i in fr['items'] if i['a'] >= .35]
    for i in it:
        b = i['b']
        if b[0] < 14 or b[2] > 1066 or b[1] < 90 or b[3] > 1700: oob.setdefault(i['s'], []).append((t, [round(v) for v in b]))
    for x in range(len(it)):
        for y in range(x + 1, len(it)):
            p, q = it[x]['b'], it[y]['b']
            if it[x]['group'] and it[x]['group'] == it[y]['group']: continue
            w = min(p[2], q[2]) - max(p[0], q[0]); h = min(p[3], q[3]) - max(p[1], q[1])
            if w > 2 and h > 2 and w * h > .02 * min((p[2] - p[0]) * (p[3] - p[1]), (q[2] - q[0]) * (q[3] - q[1])): ov.setdefault((it[x]['s'], it[y]['s']), []).append(t)
    for i in fr['items']:
        if i['a'] >= .6: seen.setdefault(i['s'], []).append(t)
say(f'frames checked: {len(A)}; different texts: {len(seen)}')
say('--- outside the safe frame'); [say(f'  {s!r}: {v[0]} ... {len(v)} frames') for s, v in oob.items()]; bad += len(oob)
say('--- overlapping texts'); [say(f'  {a!r} x {b!r}: {v[0]:.1f}-{v[-1]:.1f} s ({len(v)} frames)') for (a, b), v in ov.items()]; bad += len(ov)
norm = lambda s: re.sub(r'[^a-z0-9 ]', ' ', s.lower()).split(); words = [(norm(w)[0] if norm(w) else '', t) for l in TL['lines'] for w, t in l['words']]
say('--- texts of 4+ words shown for less than 3.0 s (longest stretch at 60 %+ opacity)')
for s, ts in seen.items():
    if len(s.split()) < 4: continue
    run = best = 1
    for a, b in zip(ts, ts[1:]): run = run + 1 if b - a < .15 else 1; best = max(best, run)
    d = best * .1
    if d < 3.0:
        sp = [w for w, t in words if ts[0] - 1.0 <= t <= ts[-1] + .5]; k = [w for w in norm(s) if len(w) > 2]; hit = sum(w in sp for w in k) / max(1, len(k)); say(f'  {d:.1f} s  {s!r}  at {ts[0]:.1f}; {hit:.0%} of its words are spoken then'); bad += hit < .6
say(f'problems: {bad}'); open('../text_check.txt', 'w').write('\n'.join(out) + '\n')
