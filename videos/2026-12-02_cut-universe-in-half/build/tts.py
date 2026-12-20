import json, sys, os, soundfile as sf, numpy as np
os.environ['KOKORO_DIR'] = '/root/kokoro'
sys.path.insert(0, '/home/claude/explorer-man-videos/tools')
from voice import say, phonemes
S = json.load(open('lines.json')); out = []; ph = []
only = set(int(x) for x in sys.argv[1:])
old = {o['i']: o for o in json.load(open('aud.json'))} if only and os.path.exists('aud.json') else {}
for i, s in enumerate(S):
    if only and i not in only and i in old: out.append(old[i]); continue
    p = phonemes(s['say']); ph.append(f"[{i}] {s['say']}\n    {p}")
    w, sr = say(s['say'], 'am_puck', speed=1.0)
    w = w[:len(w) - 1800]
    pk = float(np.abs(w).max()); w = w * (0.9 / pk if pk > 0.9 else 1.0); sf.write(f'aud_{i}.wav', w, sr)
    out.append(dict(i=i, file=f'aud_{i}.wav', dur=len(w) / sr, pause=s.get('pause', 0.35)))
json.dump(out, open('aud.json', 'w'))
if not only:
    open('../phonemes.txt', 'w').write('\n'.join(ph) + '\n')
    open('../narration.txt', 'w').write('\n'.join(s['say'] for s in S) + '\n')
print('speech', round(sum(o['dur'] for o in out), 1), 'total', round(sum(o['dur'] + o['pause'] for o in out), 1))
