"""Mix: Kokoro am_puck narration (centre) + a quiet music bed made here at exactly 60 BPM, so every beat falls on a second of the clock + ONE low impact at zero.
No whoosh, swoosh, swish, riser or transition effects (standing rule). Output: mix.wav, 48 kHz stereo, exactly nframes / fps long, about -16 LUFS."""
import json, numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.signal import resample_poly, butter, sosfilt
from scipy.ndimage import maximum_filter1d, minimum_filter1d, uniform_filter1d
SR = 48000; TL = json.load(open('timeline.json')); DUR = TL['nframes'] / TL['fps']; N = int(round(DUR * SR)); LN = {l['key']: l for l in TL['lines']}; T0 = TL['T0']; Z = T0 + 60
rng = np.random.default_rng(31); v = np.zeros(N, np.float32); last = 0
for l in TL['lines']:
    w, sr = sf.read(l['file'], dtype='float32'); assert sr == 24000; w = resample_poly(w, 2, 1).astype(np.float32); act = w[np.abs(w) > 0.01]; w = w / np.sqrt(np.mean(act ** 2)) * 0.16
    i = int(round(l['t0'] * SR)); assert i >= last - int(.2 * SR), ('clips overlap', l['key']); assert i + len(w) <= N, ('runs past the end', l['key']); v[i:i + len(w)] += w; last = i + len(w)
def limit(x, ceil=0.89, win=int(0.004 * SR)):
    pk = np.abs(x).max(axis=0) if x.ndim == 2 else np.abs(x); g = np.minimum(1.0, ceil / np.maximum(maximum_filter1d(pk, 2 * win + 1), 1e-9)); return x * uniform_filter1d(minimum_filter1d(g, 2 * win + 1), 2 * win + 1)
v = sosfilt(butter(2, 70, 'hp', fs=SR, output='sos'), v).astype(np.float32); bed = np.zeros((2, N)); hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def add(sig, t0, pan):
    i = int(round(t0 * SR)); a = max(0, -i); i = max(0, i); n = min(len(sig) - a, N - i)
    if n > 0: bed[0, i:i + n] += sig[a:a + n] * np.cos(pan * np.pi / 2); bed[1, i:i + n] += sig[a:a + n] * np.sin(pan * np.pi / 2)
CH = [[38, 50, 57, 62, 65, 69], [34, 46, 53, 58, 62, 65], [41, 53, 57, 60, 65, 72], [36, 48, 55, 60, 64, 67]]          # Dm, Bb, F, C: one chord every 4 s
def pad(c, t0, L, g=1.0):
    n = int((L + 1.6) * SR); tt = np.arange(n) / SR; e = np.clip(tt / 1.1, 0, 1) ** 1.4 * np.clip((L + 1.6 - tt) / 1.7, 0, 1) ** 1.3
    for q, m in enumerate(c[1:]):
        for d, pan in ((-.06, .2), (.06, .8)): f = hz(m + d); add((np.sin(2 * np.pi * f * tt + q) + .34 * np.sin(4 * np.pi * f * tt + q) + .11 * np.sin(6 * np.pi * f * tt)) * e * .09 * g, t0, pan)
    add((np.sin(2 * np.pi * hz(c[0]) * tt) + .3 * np.sin(4 * np.pi * hz(c[0]) * tt)) * e * .26 * g, t0, .5)
def pluck(m, t0, a, pan, dec=3.6): n = int(1.5 * SR); u = np.arange(n) / SR; f = hz(m); add(np.sin(2 * np.pi * f * u + 1.2 * np.exp(-u * 9) * np.sin(4 * np.pi * f * u)) * np.exp(-u * dec) * np.clip(u / .005, 0, 1) * a, t0, pan)
def pulse(t0, a): n = int(.45 * SR); u = np.arange(n) / SR; add(np.sin(2 * np.pi * (52 * u + 3.2 * (1 - np.exp(-u * 26)))) * np.exp(-u * 9) * a, t0, .5)     # soft low drum, part of the music
for b in range(-1, 15): pad(CH[b % 4], T0 + 4 * b, 4, .85 + .02 * max(b, 0))
for s in range(-2, 60):                                                                      # one soft note on every second, eighth notes join as the clock runs down
    k = s / 60; c = CH[(s // 4) % 4]; pluck(c[[5, 3, 4, 3][s % 4]] + 12, T0 + s, .13 + .05 * k, .4); pulse(T0 + s, .10 + .22 * max(0, k) ** 1.5)
    if s >= 12 and s < 57: pluck(c[[2, 4, 5, 4][s % 4]] + 12, T0 + s + .5, .06 + .06 * k, .66)
    if s >= 30 and s < 57: pluck(c[[4, 5, 3, 5][s % 4]] + 24, T0 + s + .25, .028 + .03 * k, .25); pluck(c[[3, 5, 4, 5][s % 4]] + 24, T0 + s + .75, .028 + .03 * k, .78)
D = [38, 50, 57, 62, 66, 69]; pad(D, Z, DUR - Z, 1.5)                                         # zero: the bed turns to D major with bells
for j, m in enumerate([74, 78, 81, 86, 81, 78, 83, 86, 90, 86, 81, 78]): pluck(m, Z + j * .5, .17 * (1 - j * .03), .3 + .4 * (j % 3) / 2, 2.4)
bed = sosfilt(butter(2, 5600, 'lp', fs=SR, output='sos'), bed); bed /= np.abs(bed).max(); env = np.ones(N)
def seg(t0, t1, a, b): i0, i1 = int(t0 * SR), int(t1 * SR); env[i0:i1] = np.linspace(a, b, i1 - i0); env[i1:] = b
seg(0, .5, .6, 1.0); seg(T0 + 40, T0 + 54, 1.0, 1.25); seg(T0 + 55.2, T0 + 56.6, 1.25, 1.5); seg(Z - .02, Z + .1, 1.5, 1.7); seg(Z + 1.0, Z + 1.6, 1.7, 1.05); seg(DUR - .7, DUR - .02, 1.05, .15); bed *= env
fx = np.zeros(N); n = int(2.0 * SR); i = int(Z * SR); tt = np.arange(n) / SR; boom = np.sin(2 * np.pi * (46 * tt - 6 * tt ** 2)) * np.exp(-tt * 2.6) * .55 + np.sin(2 * np.pi * (112 * tt - 16 * tt ** 2)) * np.exp(-tt * 5) * .26; thump = sosfilt(butter(2, 320, 'lp', fs=SR, output='sos'), np.random.default_rng(3).standard_normal(n)) * np.exp(-tt * 36) * .8; fx[i:i + n] += (boom + thump)[:N - i] * .52
meter = pyln.Meter(SR); lv = meter.integrated_loudness(v); v = limit(v * 10 ** ((-19.2 - lv) / 20), .87); vr = np.sqrt(np.mean(v[np.abs(v) > .01] ** 2)); br = np.sqrt(np.mean(bed ** 2)); bed = bed * (vr * 10 ** (-21.5 / 20) / br)
mix = limit(np.stack([v + bed[0] + fx, v + bed[1] + fx]), .87); lu = meter.integrated_loudness(mix.T); mix *= 10 ** ((-16.0 - lu) / 20); mix = limit(mix, .87); lu = meter.integrated_loudness(mix.T); sf.write('mix.wav', mix.T.astype(np.float32), SR, subtype='PCM_24')
info = dict(duration=DUR, impact_at=Z, sound_effects=['one low impact at zero'], whoosh_or_transition_effects=0, voice='Kokoro am_puck', integrated_lufs=round(float(lu), 2), peak=round(float(np.abs(mix).max()), 3), bed_under_voice_db=round(float(20 * np.log10(np.sqrt(np.mean(bed ** 2)) / vr)), 1)); json.dump(info, open('mix_info.json', 'w'), indent=1); print(info)
