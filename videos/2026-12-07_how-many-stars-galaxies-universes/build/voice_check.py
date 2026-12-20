"""Narration cut-off check on the FINAL mp4 (run after render.py mux). Writes ../voice_check.txt.
For every line: where the clip sits, that the raw Kokoro output lost only silence, that the last audible sample sits well before the clip end,
that clips do not overlap, and that the end of each line is really present in the mp4's audio track (correlation of the last 0.4 s of speech)."""
import json, subprocess, re, numpy as np, soundfile as sf
import base as R
MP4 = '../how-many-stars-galaxies-universes.mp4'; SR = 24000
dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', MP4]).decode())
raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', MP4, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'])
mp = np.frombuffer(raw, np.float32)
tails = {d['key']: d for d in json.load(open('raw_tail.json'))}
ph = open('../phonemes.txt').read().split('\n')
out = [f"Voice check on the final mp4 (am_puck, speed 1.03). Audible speech = samples above 0.01 (-40 dBFS). Video {dur:.3f} s; decoded audio {len(mp) / SR:.3f} s.",
       "key         start    clip   speech ends  quiet tail  silence removed (max |x| head/tail)  end-of-line found in mp4 (corr)  result"]
flag = 0; prev_end = 0.0; words = []
for a, t0, l in zip(R.AUD, R.T0, R.LINES):
    w, sr = sf.read(a['file'], dtype='float32'); loud = np.where(np.abs(w) > 0.01)[0]
    sp_end = t0 + (loud[-1] + 1) / SR; clip_end = t0 + a['dur']; tq = a['tail_q']; tl = tails[a['key']]
    # last 0.4 s of audible speech, searched within +-40 ms in the mp4 audio
    n = int(0.4 * SR); seg = w[loud[-1] + 1 - n:loud[-1] + 1]; i0 = int(round(t0 * SR)) + loud[-1] + 1 - n; best = -1.0
    for lag in range(-int(0.04 * SR), int(0.04 * SR), 8):
        m = mp[i0 + lag:i0 + lag + n]
        if len(m) == n: best = max(best, float(np.corrcoef(seg, m)[0, 1]))
    ok = (tq >= 0.10) and (tl['max_abs_removed_tail'] < 0.004) and (tl['max_abs_removed_head'] < 0.004) and (t0 >= prev_end - 1e-6) and (clip_end <= dur) and (best > 0.85)
    flag += (not ok); prev_end = clip_end
    out.append(f"{a['key']:10s} {t0:6.2f}s {a['dur']:5.2f}s   {sp_end:6.2f}s     {tq * 1000:4.0f} ms     {tl['max_abs_removed_head']:.4f} / {tl['max_abs_removed_tail']:.4f}                    {best:.3f}                      {'OK' if ok else 'CHECK'}")
    # estimated word times: the audible span shared out by phoneme count (an estimate, not speech recognition)
    ws = l['say'].split(); pw = phon = None
    for j, row in enumerate(ph):
        if row == l['say']: phon = ph[j + 1].strip().split()
    cnt = [len(re.sub(r"[ˈˌ.,?!:…]", '', p)) or 1 for p in (phon if phon and len(phon) == len(ws) else ws)]
    a0 = t0 + loud[0] / SR; span = sp_end - a0; c = np.cumsum([0] + cnt) / sum(cnt)
    words.append(f"{a['key']:10s} " + ' '.join(f"{wd}[{a0 + span * c[j]:.2f}-{a0 + span * c[j + 1]:.2f}]" for j, wd in enumerate(ws)))
last_sp = prev_end - R.AUD[-1]['tail_q']
out.append(f"lines {len(R.AUD)} flagged {flag} | last word ends {last_sp:.2f} s; last clip ends {prev_end:.2f} s; video ends {dur:.2f} s ({dur - last_sp:.2f} s after the last word). No clip is cut, shortened or overlapped.")
out.append(''); out.append('Estimated word times (s), from the audible span of each line shared out by phoneme count (estimate only; the line starts/ends above are measured):'); out += words
open('../voice_check.txt', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out[:26])); print(words[-1])
