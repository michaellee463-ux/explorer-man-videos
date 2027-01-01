"""Mix: Kokoro am_puck narration (centre) + a quiet music bed made here + ONE low impact when the two stars meet, in the pause after "each other".
No whoosh, swoosh, swish, riser or transition effects (standing rule). Output: mix.wav, 48 kHz stereo, exactly nframes / fps long, about -16 LUFS."""
import json, numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.signal import resample_poly, butter, sosfilt
from scipy.ndimage import maximum_filter1d, minimum_filter1d, uniform_filter1d
SR = 48000; TL = json.load(open('timeline.json')); DUR = TL['nframes'] / TL['fps']; N = int(round(DUR * SR)); LN = {l['key']: l for l in TL['lines']}
CW = LN['crash']['words']; iA = [i for i, w in enumerate(CW) if w[0] == 'a'][0]; HIT = CW[iA][1] - .62
v = np.zeros(N, np.float32); last = 0
for l in TL['lines']:
    w, sr = sf.read(l['file'], dtype='float32'); assert sr == 24000; w = resample_poly(w, 2, 1).astype(np.float32); act = w[np.abs(w) > 0.01]; w = w / np.sqrt(np.mean(act ** 2)) * 0.16
    i = int(round(l['t0'] * SR)); assert i >= last - int(.2 * SR), ('clips overlap', l['key']); assert i + len(w) <= N, ('runs past the end', l['key']); v[i:i + len(w)] += w; last = i + len(w)
def limit(x, ceil=0.89, win=int(0.004 * SR)):
    pk = np.abs(x).max(axis=0) if x.ndim == 2 else np.abs(x); g = np.minimum(1.0, ceil / np.maximum(maximum_filter1d(pk, 2 * win + 1), 1e-9)); return x * uniform_filter1d(minimum_filter1d(g, 2 * win + 1), 2 * win + 1)
v = sosfilt(butter(2, 70, 'hp', fs=SR, output='sos'), v).astype(np.float32); bed = np.zeros((2, N)); hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def add(sig, t0, pan):
    i = int(round(t0 * SR)); a = max(0, -i); i = max(0, i); n = min(len(sig) - a, N - i)
    if n > 0: bed[0, i:i + n] += sig[a:a + n] * np.cos(pan * np.pi / 2); bed[1, i:i + n] += sig[a:a + n] * np.sin(pan * np.pi / 2)
def pad(c, t0, L, g=1.0):
    n = int((L + 1.5) * SR); tt = np.arange(n) / SR; e = np.clip(tt / .9, 0, 1) ** 1.4 * np.clip((L + 1.5 - tt) / 1.6, 0, 1) ** 1.3
    for q, m in enumerate(c[1:]):
        for d, pan in ((-.05, .22), (.05, .78)): f = hz(m + d); add((np.sin(2 * np.pi * f * tt + q) + .30 * np.sin(4 * np.pi * f * tt + q) + .09 * np.sin(6 * np.pi * f * tt)) * e * .09 * g, t0, pan)
    add((np.sin(2 * np.pi * hz(c[0]) * tt) + .3 * np.sin(4 * np.pi * hz(c[0]) * tt)) * e * .24 * g, t0, .5)
def bell(m, t0, a, pan, dec=3.2): n = int(1.7 * SR); u = np.arange(n) / SR; f = hz(m); add((np.sin(2 * np.pi * f * u + .9 * np.exp(-u * 8) * np.sin(6 * np.pi * f * u)) + .25 * np.sin(2 * np.pi * 2.0 * f * u) * np.exp(-u * 5)) * np.exp(-u * dec) * np.clip(u / .006, 0, 1) * a, t0, pan)
def pulse(t0, a): n = int(.45 * SR); u = np.arange(n) / SR; add(np.sin(2 * np.pi * (50 * u + 3.0 * (1 - np.exp(-u * 24)))) * np.exp(-u * 9) * a, t0, .5)     # soft low drum, part of the music
# 84 BPM, four beats a chord. Before the crash: A minor, F, C, G. After it: F, C, G, A minor with the melody an octave up. Ends on the chord it starts with, so the loop is smooth
B = 60 / 84; CH = [[33, 52, 57, 60, 64, 71], [29, 48, 57, 60, 65, 69], [36, 52, 55, 60, 64, 67], [31, 50, 55, 59, 62, 67]]; PAT = [2, 4, 3, 5, 4, 3, 2, 4]
def part(t0, t1, order, lift, den):
    k = 0; t = t0
    while t < t1 - .05:
        c = CH[order[k % 4]]; L = min(4 * B, t1 - t); pad(c, t, L, .9)
        for e in range(8):
            s = t + e * B / 2
            if s < t1 - .05: bell(c[PAT[e]] + 12 + lift, s, (.13 if e % 2 == 0 else .085) * den, .3 + .4 * ((e * 3) % 5) / 4)
            if e % 2 == 0 and s < t1 - .05: pulse(s, .13 * den)
        t += 4 * B; k += 1
part(-.0, HIT - .35, [0, 1, 2, 3], 0, 1.0); part(HIT + .9, DUR, [1, 2, 3, 0], 0, 1.15)
bed = sosfilt(butter(2, 5200, 'lp', fs=SR, output='sos'), bed); bed /= np.abs(bed).max(); env = np.ones(N)
def seg(t0, t1, a, b): i0, i1 = int(t0 * SR), int(t1 * SR); env[i0:i1] = np.linspace(a, b, i1 - i0); env[i1:] = b
seg(0, .6, .55, 1.0); seg(HIT - 1.3, HIT - .15, 1.0, .12); seg(HIT + .7, HIT + 1.8, .12, 1.1); seg(DUR - .8, DUR - .02, 1.1, .5); bed *= env
fx = np.zeros(N); n = int(1.6 * SR); i = int(HIT * SR); tt = np.arange(n) / SR; boom = np.sin(2 * np.pi * (48 * tt - 7 * tt ** 2)) * np.exp(-tt * 4.2) * .60 + np.sin(2 * np.pi * (108 * tt - 18 * tt ** 2)) * np.exp(-tt * 7) * .24; thump = sosfilt(butter(2, 300, 'lp', fs=SR, output='sos'), np.random.default_rng(3).standard_normal(n)) * np.exp(-tt * 34) * .8; fx[i:i + n] += (boom + thump)[:N - i] * .55
meter = pyln.Meter(SR); lv = meter.integrated_loudness(v); v = limit(v * 10 ** ((-19.2 - lv) / 20), .87); vr = np.sqrt(np.mean(v[np.abs(v) > .01] ** 2)); br = np.sqrt(np.mean(bed ** 2)); bed = bed * (vr * 10 ** (-21.5 / 20) / br)
mix = limit(np.stack([v + bed[0] + fx, v + bed[1] + fx]), .87); lu = meter.integrated_loudness(mix.T); mix *= 10 ** ((-16.0 - lu) / 20); mix = limit(mix, .87); lu = meter.integrated_loudness(mix.T); sf.write('mix.wav', mix.T.astype(np.float32), SR, subtype='PCM_24')
pw = [w for w in CW if w[1] < HIT][-1]; gapv = np.abs(v[int((HIT - .06) * SR):int((CW[iA][1] - .03) * SR)]).max()
info = dict(duration=DUR, impact_at=round(HIT, 3), word_before=pw, word_after=CW[iA], voice_peak_from_60ms_before_impact_to_next_word=round(float(gapv), 4), sound_effects=['one low impact when the stars meet'], whoosh_or_transition_effects=0, voice='Kokoro am_puck', integrated_lufs=round(float(lu), 2), peak=round(float(np.abs(mix).max()), 3), bed_under_voice_db=round(float(20 * np.log10(np.sqrt(np.mean(bed ** 2)) / vr)), 1)); json.dump(info, open('mix_info.json', 'w'), indent=1); print(info)
