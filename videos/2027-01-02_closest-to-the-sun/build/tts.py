"""Narration: Kokoro am_puck (model files from the kokoro-onnx GitHub release, in /root/kokoro). Speed from the SPEED env var (this video: 1.02).
No word is ever clipped: only the model's leading/trailing noise floor is removed, 180 ms after the last audible sample (see below).
'pause' in lines.json is the silence wanted between the last audible sample of a line and the first audible sample of the next
(base.py places the clips; clips never overlap and are never shortened). Writes aud_<i>.wav, aud.json, ../phonemes.txt, ../narration.txt and raw_tail.json (for the cut-off check)."""
import json, sys, os, soundfile as sf, numpy as np
os.environ['KOKORO_DIR'] = '/root/kokoro'
sys.path.insert(0, '/home/user/explorer-man-videos/tools')
import voice
from voice import phonemes
SPEED = float(os.environ.get('SPEED', "1.02"))
S = json.load(open('lines.json')); out = []; ph = []; tails = []
only = set(sys.argv[1:])
old = {o['key']: o for o in json.load(open('aud.json'))} if (only and os.path.exists('aud.json')) else {}
oldt = {o['key']: o for o in json.load(open('raw_tail.json'))} if (only and os.path.exists('raw_tail.json')) else {}
for o in old.values(): os.replace(o['file'], 'keep_' + o['key'] + '.wav'); o['file'] = 'keep_' + o['key'] + '.wav'      # park the old clips first, so a shifted index never overwrites one
for i, s in enumerate(S):
    p = phonemes(s['say']); ph.append(f"{s['say']}\n    {p}")
    if only and s['key'] not in only and s['key'] in old:
        o = dict(old[s['key']]); o['i'] = i; o['pause'] = s['pause']
        if o['file'] != f'aud_{i}.wav': os.replace(o['file'], f'aud_{i}.wav'); o['file'] = f'aud_{i}.wav'
        out.append(o); tails.append(oldt[s['key']]); continue
    # raw model output (before any trim) so we can prove nothing audible was removed
    raw, sr = voice.K.create(p, voice='am_puck', speed=SPEED, lang='en-us', is_phonemes=True, trim=False, sentence_pause=0.32, clause_pause=0.12)
    raw = np.asarray(raw, np.float32)
    # Kokoro (trim=False) leaves up to ~0.8 s of model noise floor (|x| about 0.003-0.006, under -44 dBFS) after the last word.
    # Keep everything from 60 ms before the first audible sample (|x| > 0.01) to 180 ms after the last one; what is removed is only that floor.
    nz = np.where(np.abs(raw) > 0.01)[0]
    a, b = max(0, nz[0] - int(0.06 * sr)), min(len(raw), nz[-1] + int(0.18 * sr))
    w = raw[a:b].copy(); f = int(0.012 * sr); w[-f:] *= np.linspace(1, 0, f); w[:f // 2] *= np.linspace(0, 1, f // 2)   # 12 ms fade on the floor only (no click)
    cut_head = float(np.abs(raw[:a]).max()) if a > 0 else 0.0
    cut_tail = float(np.abs(raw[b:]).max()) if b < len(raw) else 0.0
    pk = float(np.abs(w).max()); w = w * (0.9 / pk if pk > 0.9 else 1.0)
    sf.write(f'aud_{i}.wav', w, sr)
    loud = np.where(np.abs(w) > 0.01)[0]        # audible speech: samples above -40 dBFS
    out.append(dict(i=i, key=s['key'], file=f'aud_{i}.wav', dur=len(w) / sr, pause=s['pause'], head_q=loud[0] / sr, tail_q=(len(w) - 1 - loud[-1]) / sr))
    tails.append(dict(key=s['key'], raw_len=len(raw) / sr, kept=[a / sr, b / sr], max_abs_removed_head=cut_head, max_abs_removed_tail=cut_tail))
json.dump(out, open('aud.json', 'w'), indent=1); json.dump(tails, open('raw_tail.json', 'w'), indent=1)
open('../phonemes.txt', 'w').write('\n'.join(ph) + '\n')
open('../narration.txt', 'w').write('\n'.join(s['say'] for s in S) + '\n')
sp = sum(o['dur'] for o in out); tot = sum(o['dur'] - o['tail_q'] - o['head_q'] + o['pause'] for o in out)
print('clips', round(sp, 2), 'audible speech + silences', round(tot, 2), 'speed', SPEED)
for o in out: print(f"{o['key']:11s} {o['dur']:.2f}  quiet head {o['head_q']:.2f} tail {o['tail_q']:.2f}")
