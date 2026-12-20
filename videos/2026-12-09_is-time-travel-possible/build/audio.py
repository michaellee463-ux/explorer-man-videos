"""Mix: am_puck narration + a quiet ambient music bed + ONE low impact on the big reveal (2.5 million years).
No whoosh, swoosh, swish, riser or transition effects of any kind (standing rule). Output: mix.wav, 48 kHz mono, exactly NFRAMES / FPS long."""
import json, os, numpy as np, soundfile as sf
from scipy.signal import resample_poly, butter, lfilter
from scipy.ndimage import maximum_filter1d, minimum_filter1d, uniform_filter1d
import base as R
SR = 24000; DUR = R.NFRAMES / R.FPS; N = int(round(DUR * SR)); v = np.zeros(N, np.float32)
ends = []
for a, t0 in zip(R.AUD, R.T0):
    w, sr = sf.read(os.path.join(R.HERE, a['file']), dtype='float32'); assert sr == SR
    act = w[np.abs(w) > 0.01]; w = w / max(1e-6, float(np.sqrt(np.mean(act ** 2)))) * 0.16          # same loudness for every line (RMS of the audible part)
    i = int(round(t0 * SR)); assert i + len(w) <= N, ('clip would run past the end', a['key'])        # nothing is ever cut off
    assert not ends or i >= ends[-1], ('clips overlap', a['key'])
    v[i:i + len(w)] += w; ends.append(i + len(w))
v = v / np.abs(v).max() * 0.92
def limit(x, gain_db, ceil=0.93, win=int(0.005 * SR)):
    x = x * 10 ** (gain_db / 20)
    g = np.minimum(1.0, ceil / np.maximum(maximum_filter1d(np.abs(x), 2 * win + 1), 1e-9))
    g = uniform_filter1d(minimum_filter1d(g, 2 * win + 1), 2 * win + 1)
    return x * g
v = limit(v, float(os.environ.get('VOICE_GAIN_DB', '4.5')))
t = np.arange(N) / SR
def loopf(f): return round(f * DUR) / DUR
# music bed: slow D minor -> B flat drone with a soft shimmer; about 25 dB under the voice.
pad = np.zeros(N)
chords = [(73.42, 110.0, 146.83, 174.61), (58.27, 116.54, 146.83, 174.61), (65.41, 98.0, 130.81, 196.0), (55.0, 110.0, 164.81, 220.0)]
cyc = 48.0
for j, ch in enumerate(chords):
    gate = np.clip(0.5 + 0.9 * np.cos(2 * np.pi * (t / cyc - j / len(chords))), 0, 1) ** 1.5
    for q, f in enumerate(ch):
        lfo = 0.35 * np.sin(2 * np.pi * (0.09 + 0.02 * q) * t + q)
        pad += gate * (np.sin(2 * np.pi * f * t + lfo) + 0.28 * np.sin(2 * np.pi * 2 * f * t) + 0.10 * np.sin(2 * np.pi * 3 * f * t)) / (1 + 0.35 * q)
shim = np.sin(2 * np.pi * 587.33 * t) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.27 * t)) ** 4 + 0.6 * np.sin(2 * np.pi * 880.0 * t) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.19 * t + 1.3)) ** 6
pad += 0.14 * shim
pad = pad / np.abs(pad).max() * 0.050
# level changes only (no effects): dips just before the reveal, lifts after it, lower under the verdict, gentle fade at both ends
env = np.ones(N)
def seg(t0, t1, v0, v1):
    i0, i1 = int(t0 * SR), int(t1 * SR); env[i0:i1] = np.linspace(v0, v1, i1 - i0); env[i1:] = v1
imp = R.st('reveal') + 0.72
seg(0.0, 1.2, 0.35, 1.0); seg(imp - 1.4, imp, 1.0, 0.45); seg(imp, imp + 1.2, 0.45, 1.35); seg(R.st('bh'), R.st('bh') + 3, 1.35, 1.0)
seg(R.st('v1') - 0.5, R.st('v1') + 1.5, 1.0, 0.6); seg(R.st('share'), R.st('share') + 1.5, 0.6, 1.0); seg(DUR - 1.3, DUR - 0.02, 1.0, 0.0)
pad *= env
# the one impact: a low boom as '2.5 million years' lands (no whoosh, no riser)
fx = np.zeros(N); n = int(1.6 * SR); i = int(imp * SR); tt = np.arange(n) / SR
boom = np.sin(2 * np.pi * (46 * tt - 7 * tt ** 2)) * np.exp(-tt * 3.0) * 0.50 + np.sin(2 * np.pi * (92 * tt - 16 * tt ** 2)) * np.exp(-tt * 5.5) * 0.20
b_, a_ = butter(2, 300 / (SR / 2)); thump = lfilter(b_, a_, np.random.default_rng(3).standard_normal(n)) * np.exp(-tt * 38) * 0.9
fx[i:i + n] += (boom + thump)[:max(0, N - i)]
mix = limit(v + pad + fx, 0.0, ceil=0.86)
out = resample_poly(mix, 2, 1).astype(np.float32); out = out[:int(round(DUR * 48000))]
sf.write(os.path.join(R.HERE, 'mix.wav'), np.clip(out, -1, 1), 48000)
json.dump(dict(duration=DUR, impact_at=imp, sound_effects=['one low impact at the 2.5-million-year reveal'], whoosh_or_transition_effects=0,
               voice='Kokoro am_puck', voice_peak=float(np.abs(v).max()), bed_peak=float(np.abs(pad).max()), impact_peak=float(np.abs(fx).max()),
               bed_to_voice_rms_db=float(20 * np.log10(np.sqrt(np.mean(pad ** 2)) / np.sqrt(np.mean(v[np.abs(v) > 0.01] ** 2))))), open(os.path.join(R.HERE, 'mix_info.json'), 'w'), indent=1)
print('ok', DUR, 'voice peak', np.abs(v).max(), 'bed peak', np.abs(pad).max(), 'fx peak', np.abs(fx).max(), 'mix peak', np.abs(mix).max())
