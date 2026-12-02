"""No narration (Michael, Dec 1 23:21): each on-screen line gets a reading time instead of a voice clip -> aud.json (same format render.py reads)."""
import json
L = json.load(open('lines.json')); out = []
for i, l in enumerate(L):
    w = len(l['cap'].split())
    dur = l.get('dur') or max(2.4, min(5.5, 0.9 + w * 0.36))
    if l.get('kind') in ('hook',): dur = max(dur, 3.6)
    if l.get('kind') in ('reveal', 'tease'): dur = max(dur, 3.4)
    out.append(dict(i=i, file='', dur=round(dur, 2), pause=l.get('pause', 0.35)))
json.dump(out, open('aud.json', 'w'))
print('total', round(sum(o['dur'] + o['pause'] for o in out), 1), 's,', len(out), 'lines')
