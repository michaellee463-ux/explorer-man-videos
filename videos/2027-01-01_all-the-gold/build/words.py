"""Listen check + word timing. NVIDIA Parakeet TDT 0.6b v2 (int8, k2-fsa GitHub release) hears every narration clip; what it heard is
aligned with the script, so (1) any misread word shows up and (2) every script word gets a measured start time (s into its clip).
Writes words.json {key: [[word, start], ...]} and ../listen_check.txt."""
import json, re, sys, difflib, numpy as np, soundfile as sf, sherpa_onnx
from scipy.signal import resample_poly
D = '/tmp/asr/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/'
rec = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=D + 'encoder.int8.onnx', decoder=D + 'decoder.int8.onnx', joiner=D + 'joiner.int8.onnx', tokens=D + 'tokens.txt', num_threads=4, model_type='nemo_transducer')
aud = json.load(open('aud.json')); lines = {l['key']: l for l in json.load(open('lines.json'))}
only = set(sys.argv[1:]); old = json.load(open('words.json')) if only else {}
norm = lambda w: re.sub(r"[^a-z0-9]", '', w.lower())
ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(); TENS = 'x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
def say(n):
    if n < 20: return [ONES[n]]
    if n < 100: return [TENS[n // 10]] + ([ONES[n % 10]] if n % 10 else [])
    if n < 1000: return [ONES[n // 100], 'hundred'] + (say(n % 100) if n % 100 else [])
    if 1900 <= n < 2100 and n % 100: return say(n // 100) + say(n % 100)
    if n < 10 ** 6: return say(n // 1000) + ['thousand'] + (say(n % 1000) if n % 1000 else [])
    return [str(n)]
out = {}; rep = []; flagged = 0
for a in aud:
    k = a['key']
    if only and k not in only: out[k] = old[k]; continue
    w, sr = sf.read(a['file'], dtype='float32'); x = resample_poly(w, 2, 3).astype(np.float32); st = rec.create_stream(); st.accept_waveform(16000, np.concatenate([x, np.zeros(8000, np.float32)])); rec.decode_stream(st)
    toks, ts = st.result.tokens, st.result.timestamps; hyp = []
    for tk, t in zip(toks, ts):
        if tk.startswith(' ') or tk.startswith('\u2581') or not hyp: hyp.append([tk.strip(' \u2581'), t])
        else: hyp[-1][0] += tk
    H = []
    for wd, t in hyp:                                                    # spell digits the way they are said, sharing the word's start time
        parts = re.findall(r'\d[\d,]*|[A-Za-z\']+|%|\$', wd)
        for p in parts:
            if p[0].isdigit(): H += [(q, t) for q in say(int(p.replace(',', '')))]
            elif p == '%': H.append(('percent', t))
            else: H.append((norm(p), t))
    H = [h for h in H if h[0]]
    ws = lines[k]['say'].replace('...', ' ').replace('-', ' ').split(); sc = [norm(q) for q in ws]
    sm = difflib.SequenceMatcher(None, sc, [h[0] for h in H], autojunk=False); T = [None] * len(sc); bad = []
    for op, i0, i1, j0, j1 in sm.get_opcodes():
        if op == 'equal':
            for d in range(i1 - i0): T[i0 + d] = H[j0 + d][1]
        else:
            bad.append((' '.join(ws[i0:i1]), ' '.join(h[0] for h in H[j0:j1])))
            if op == 'replace':
                for d in range(i1 - i0): T[i0 + d] = H[min(j0 + int(d * (j1 - j0) / (i1 - i0)), j1 - 1)][1]
    # fill gaps by interpolation
    idx = [i for i, t in enumerate(T) if t is not None]
    T = list(np.interp(range(len(T)), idx, [T[i] for i in idx])) if idx else [0] * len(T)
    out[k] = [[q, round(float(t), 3)] for q, t in zip(ws, T)]
    rep.append(f"{k:8s} heard: {st.result.text.strip()}"); 
    if bad: flagged += 1; rep.append('         differences (script | heard): ' + '; '.join(f'"{x}" | "{y}"' for x, y in bad))
json.dump(out, open('words.json', 'w'), ensure_ascii=False)
open('../listen_check.txt', 'a' if only else 'w').write('\n'.join(rep) + f'\nlines with differences: {flagged} of {len(aud)}\n'); print('\n'.join(rep))
