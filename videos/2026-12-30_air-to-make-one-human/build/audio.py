"""Mix: Kokoro am_puck narration (centre) + a quiet stereo music bed made here (warm pads, soft plucks, low bass) + ONE low impact on the big reveal
(the 42 m cube of air, right after "...you need this."). No whoosh, swoosh, swish, riser or transition effects of any kind (standing rule).
Output: mix.wav, 48 kHz stereo, exactly nframes / fps long, about -16 LUFS."""
import json, numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.signal import resample_poly, butter, sosfilt, lfilter
from scipy.ndimage import maximum_filter1d, minimum_filter1d, uniform_filter1d
SR = 48000; TL = json.load(open('timeline.json')); DUR = TL['nframes'] / TL['fps']; N = int(round(DUR * SR)); LN = {l['key']: l for l in TL['lines']}; st = lambda k: LN[k]['start']; en = lambda k: LN[k]['end']
rng = np.random.default_rng(12); v = np.zeros(N, np.float32); last = 0
for l in TL['lines']:
    w, sr = sf.read(l['file'], dtype='float32'); assert sr == 24000; w = resample_poly(w, 2, 1).astype(np.float32); act = w[np.abs(w) > 0.01]; w = w / np.sqrt(np.mean(act ** 2)) * 0.16      # same loudness for every line
    i = int(round(l['t0'] * SR)); assert i >= last, ('clips overlap', l['key']); assert i + len(w) <= N, ('runs past the end', l['key']); v[i:i + len(w)] += w; last = i + len(w)      # nothing is ever cut off
def limit(x, ceil=0.89, win=int(0.004 * SR)):
    pk = np.abs(x).max(axis=0) if x.ndim == 2 else np.abs(x); g = np.minimum(1.0, ceil / np.maximum(maximum_filter1d(pk, 2 * win + 1), 1e-9)); return x * uniform_filter1d(minimum_filter1d(g, 2 * win + 1), 2 * win + 1)
hp = butter(2, 70, 'hp', fs=SR, output='sos'); v = sosfilt(hp, v).astype(np.float32)
# ---- music bed: 72 BPM, one chord every two bars
t = np.arange(N) / SR; bed = np.zeros((2, N)); beat = 60 / 72; bar = 4 * beat; CH = [[45, 52, 57, 60, 64, 71], [41, 48, 57, 60, 64, 67], [48, 55, 59, 64, 67, 74], [43, 50, 59, 62, 66, 69]]; hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def add(sig, t0, pan):
    i = int(t0 * SR); n = min(len(sig), N - i)
    if n > 0: bed[0, i:i + n] += sig[:n] * np.cos(pan * np.pi / 2); bed[1, i:i + n] += sig[:n] * np.sin(pan * np.pi / 2)
L = 2 * bar; k = 0; T0 = 0.0
while T0 < DUR:
    c = CH[k % 4]; n = int((L + 2.4) * SR); tt = np.arange(n) / SR; e = np.clip(tt / 2.2, 0, 1) ** 1.5 * np.clip((L + 2.4 - tt) / 2.6, 0, 1) ** 1.3
    for q, m in enumerate(c[1:]):
        for d, pan in ((-0.07, .2), (0.07, .8)):
            f = hz(m + d); s = np.sin(2 * np.pi * f * tt + q) + .32 * np.sin(4 * np.pi * f * tt + 1.3 * q) + .10 * np.sin(6 * np.pi * f * tt); add(s * e * .10 / (1 + .25 * q), T0, pan)
    add((np.sin(2 * np.pi * hz(c[0]) * tt) + .25 * np.sin(4 * np.pi * hz(c[0]) * tt)) * e * .30, T0, .5)
    for j in range(16):                                              # soft plucks, eighth notes
        if rng.random() < .22: continue
        m = c[[1, 3, 4, 5, 3, 2, 4, 5, 1, 4, 3, 5, 2, 3, 5, 4][j]] + 12; m2 = int(1.6 * SR); u = np.arange(m2) / SR; f = hz(m); p = (np.sin(2 * np.pi * f * u + 1.1 * np.exp(-u * 9) * np.sin(4 * np.pi * f * u))) * np.exp(-u * 3.4) * np.clip(u / .006, 0, 1); a = .085 * (1.15 if j % 4 == 0 else .8) * (.8 + .4 * rng.random()); pan = .3 + .4 * ((j * 5) % 8) / 7; add(p * a, T0 + j * beat / 2, pan); add(p * a * .30, T0 + j * beat / 2 + beat * .75, 1 - pan)
    T0 += L; k += 1
bed = sosfilt(butter(2, 5200, 'lp', fs=SR, output='sos'), bed); bed = bed / np.abs(bed).max()
env = np.ones(N)
def seg(t0, t1, v0, v1): i0, i1 = int(t0 * SR), int(t1 * SR); env[i0:i1] = np.linspace(v0, v1, i1 - i0); env[i1:] = v1
IMP = en('cube') + 0.06; STOP = en('stop') + .02
seg(0, 1.0, .5, 1.0); seg(IMP - 1.3, IMP, 1.0, .35); seg(IMP, IMP + 1.5, .35, 1.25); seg(st('breath') - .5, st('breath') + 1, 1.25, 1.0)
seg(STOP, STOP + .12, 1.0, .04); seg(st('miss') + 2.0, st('miss') + 5.0, .04, .55); seg(st('alch') - .3, st('alch') + 1.2, .55, 1.0)      # "...the machine stops": the music stops with it
seg(st('cell') + 6, st('plant'), 1.0, .6); seg(st('plant') + 1.6, st('plant') + 3.4, .6, 1.2); seg(st('back'), st('back') + 2, 1.2, 1.0); seg(DUR - 1.4, DUR - .02, 1.0, 0.0)
bed *= env
fx = np.zeros(N); n = int(1.9 * SR); i = int(IMP * SR); tt = np.arange(n) / SR
boom = np.sin(2 * np.pi * (44 * tt - 6 * tt ** 2)) * np.exp(-tt * 2.6) * .55 + np.sin(2 * np.pi * (88 * tt - 14 * tt ** 2)) * np.exp(-tt * 5) * .22; thump = sosfilt(butter(2, 280, 'lp', fs=SR, output='sos'), np.random.default_rng(3).standard_normal(n)) * np.exp(-tt * 36) * .9; fx[i:i + n] += (boom + thump)[:max(0, N - i)]
meter = pyln.Meter(SR); lv = meter.integrated_loudness(v); g = 10 ** ((-19.2 - lv) / 20)      # the voice sits in both channels, which adds 3 LU; v = limit(v * g, .87)
vr = np.sqrt(np.mean(v[np.abs(v) > .01] ** 2)); br = np.sqrt(np.mean(bed ** 2)); bed = bed * (vr * 10 ** (-24.5 / 20) / br); mix = limit(np.stack([v + bed[0] + fx, v + bed[1] + fx]), .87); lu = meter.integrated_loudness(mix.T); mix *= 10 ** ((-16.0 - lu) / 20); lu = meter.integrated_loudness(mix.T)
sf.write('mix.wav', mix.T.astype(np.float32), SR, subtype='PCM_24')
info = dict(duration=DUR, impact_at=IMP, sound_effects=['one low impact right after "...you need this."'], whoosh_or_transition_effects=0, voice='Kokoro am_puck', integrated_lufs=round(float(lu), 2), peak=round(float(np.abs(mix).max()), 3), bed_under_voice_db=round(float(20 * np.log10(np.sqrt(np.mean(bed ** 2)) / vr)), 1), gap_after_reveal_s=round(st('cube2') - en('cube'), 2)); json.dump(info, open('mix_info.json', 'w'), indent=1); print(info)
