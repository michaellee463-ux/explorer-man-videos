"""Mix: am_puck narration + quiet ambient music bed + ONE low impact on the big reveal. No whoosh/transition effects (standing rule)."""
import numpy as np, soundfile as sf
import scenes as R
SR = 24000; L = int(R.TOTAL * SR); v = np.zeros(L, np.float32)
for a, t0 in zip(R.AUD, R.T0):
    w, sr = sf.read(a['file'], dtype='float32'); assert sr == SR
    w = w / max(1e-6, np.sqrt(np.mean(w ** 2))) * 0.12
    i = int(t0 * SR); v[i:i + len(w)] += w[:max(0, L - i)]
v = v / np.abs(v).max() * 0.9
t = np.arange(L) / SR
# music bed: slow evolving pad (A minor -> F) with soft shimmer, loops cleanly (fades at both ends are short)
pad = np.zeros(L)
chords = [(110, 130.8, 164.8), (87.3, 130.8, 174.6)]
for j, ch in enumerate(chords):
    gate = 0.5 + 0.5 * np.sign(np.sin(2 * np.pi * t / 16 + j * np.pi)) ; gate = np.convolve(gate, np.ones(SR) / SR, 'same')
    for f in ch:
        pad += gate * (np.sin(2 * np.pi * f * t + 0.4 * np.sin(2 * np.pi * 0.11 * t)) + 0.3 * np.sin(2 * np.pi * 2 * f * t))
pad += 0.25 * np.sin(2 * np.pi * 659.3 * t) * (0.5 + 0.5 * np.sin(2 * np.pi * t / 3.7)) ** 4
pad = pad / np.abs(pad).max() * 0.05
# tiny duck under the setup pause so the reveal lands, then swell
env = np.ones(L); a, b = R.st('lasthour'), R.st('reveal')
env[int(a * SR):int(b * SR)] = np.linspace(1, 0.4, int(b * SR) - int(a * SR))
env[int(b * SR):] = np.minimum(1.4, 0.4 + np.arange(L - int(b * SR)) / SR * 1.0)
pad *= env
fx = np.zeros(L); n = int(1.4 * SR); i = int(b * SR); tt = np.arange(n) / SR
fx[i:i + n] += (np.sin(2 * np.pi * (42 * tt - 8 * tt ** 2)) * np.exp(-tt * 3.2) * 0.5)[:max(0, L - i)]
mix = v + pad + fx
sf.write('mix.wav', np.clip(mix / max(1, np.abs(mix).max() / 0.98), -1, 1).astype(np.float32), SR)
print('ok', R.TOTAL)
