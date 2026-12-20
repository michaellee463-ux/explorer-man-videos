"""Narration: Kokoro am_puck (model files from the kokoro-onnx GitHub release, in /root/kokoro). Speed comes from the SPEED env var; this video was made with SPEED=1.03.
No tail trim: only true leading/trailing silence is removed, with a margin, so no word is ever clipped.
'pause' in lines.json is the silence wanted between the last audible sample of a line and the first audible sample of the next
(base.py places the clips; clips never overlap and are never shortened). Writes aud_<i>.wav, aud.json, ../phonemes.txt, ../narration.txt and raw_tail.json (for the cut-off check)."""
import json, sys, os, soundfile as sf, numpy as np
os.environ['KOKORO_DIR'] = '/root/kokoro'
sys.path.insert(0, '/home/claude/explorer-man-videos/tools')
import voice
from voice import phonemes
SPEED = float(os.environ.get('SPEED', '1.0'))
S = json.load(open('lines.json')); out = []; ph = []; tails = []
for i, s in enumerate(S):
    p = phonemes(s['say']); ph.append(f"{s['say']}\n    {p}")
    # raw model output (before voice.say's own trim) so we can prove nothing audible was removed
    raw, sr = voice.K.create(p, voice='am_puck', speed=SPEED, lang='en-us', is_phonemes=True, sentence_pause=0.32, clause_pause=0.12)
    raw = np.asarray(raw, np.float32)
    nz = np.where(np.abs(raw) > 0.004)[0]; m = int(0.12 * sr)
    a, b = max(0, nz[0] - m // 2), min(len(raw), nz[-1] + m)
    w = raw[a:b].copy()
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
print(open('../phonemes.txt').read())
sp = sum(o['dur'] for o in out); tot = sum(o['dur'] - o['tail_q'] - o['head_q'] + o['pause'] for o in out)
print('clips', round(sp, 2), 'audible speech + silences', round(tot, 2), 'speed', SPEED)
for o in out: print(f"{o['key']:11s} {o['dur']:.2f}  quiet head {o['head_q']:.2f} tail {o['tail_q']:.2f}")
