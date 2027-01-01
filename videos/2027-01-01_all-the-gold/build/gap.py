"""Opens a pause inside one narration line, at a spot where the voice is already silent, so the one low impact never lands on a word. Run once after tts.py and words.py."""
import json, numpy as np, soundfile as sf
KEY, NEXT, ADD = 'crash', 'a', .60                                                # before "a hundred and thirty million"
A = json.load(open('aud.json')); W = json.load(open('words.json')); a = [x for x in A if x['key'] == KEY][0]
if a.get('gap'): raise SystemExit('gap already there')
w, sr = sf.read(a['file'], dtype='float32'); ws = W[KEY]; i = max(k for k, q in enumerate(ws) if q[0].lower() == NEXT and q[1] > 2); t = ws[i][1]; n = int(.01 * sr)
c = [(float(np.sqrt(np.mean(w[j:j + n] ** 2))), j) for j in range(int((t - .2) * sr), int((t + .02) * sr), n)]; q = [j for e, j in c if e < .0035]; assert q, 'no silent spot'; cut = q[len(q) // 2] + n // 2
sf.write(a['file'], np.concatenate([w[:cut], np.zeros(int(ADD * sr), np.float32), w[cut:]]), sr, subtype='PCM_16'); ws[i:] = [[x, round(s + ADD, 3)] for x, s in ws[i:]]; a['dur'] += ADD; a['gap'] = [round(cut / sr, 3), ADD]
json.dump(A, open('aud.json', 'w'), indent=1); json.dump(W, open('words.json', 'w'), indent=1, ensure_ascii=False); print('gap of', ADD, 's at', round(cut / sr, 3), 's, level there', min(c)[0])
