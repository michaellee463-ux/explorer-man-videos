"""Sound design for 'Cutting the OMNIVERSE in Half' : sound effects only, no voice (Michael's brief).
Every sword cut gets a blade hit that starts on the exact contact frame from timeline.py (frame / 30 s), so picture and
sound cannot drift: slow cuts ring (shing + thump, then a soft thud as the half drops), fast cuts tick. Deep boom + bell at
each stop, a beat of silence before the answer, one big hit on the reveal. No whoosh / swoosh / riser effects (standing rule).
Writes mix.wav (48 kHz stereo, -16 LUFS) and cuts.json (the contact time of every cut, for the sync check)."""
import json, math, os
import numpy as np, soundfile as sf
from timeline import TL as T, FPS
HERE = os.path.dirname(os.path.abspath(__file__))
SR = 48000; N = int(T.total / FPS * SR) + SR // 2
out = np.zeros((N, 2), np.float32); rng = np.random.default_rng(7)


def add(sig, t, gain=1.0, pan=0.0):
    """Mix a mono one-shot in at time t (seconds); pan -1 (left) .. +1 (right), equal power."""
    i = int(round(t * SR))
    if i >= N or i < 0: return
    n = min(len(sig), N - i); th = (pan + 1) * math.pi / 4
    out[i:i + n, 0] += sig[:n] * (gain * math.cos(th) * 1.4142); out[i:i + n, 1] += sig[:n] * (gain * math.sin(th) * 1.4142)
def env(n, a, d):
    e = np.exp(-np.arange(n) / SR / d); k = max(1, int(a * SR)); e[:k] *= np.linspace(0, 1, k); return e
def hp(x, k=1):
    for _ in range(k): x = np.diff(np.concatenate([[0], x]))
    return x
def shing(pitch=1.0, dur=1.1, decay=0.30, bright=1.0):
    """Blade ring: inharmonic metal partials with a tiny upward chirp, plus the bright scrape of the edge biting."""
    n = int(dur * SR); t = np.arange(n) / SR
    s = np.zeros(n)
    for f, w, p in ((1870, .50, 0), (2960, .80, 1), (4410, .62, 2), (6230, .42, .5), (8150, .26, 1.3), (10300, .14, .2)):
        f *= pitch; ph = 2 * np.pi * f * (t + 0.004 * (1 - np.exp(-t / 0.02)))
        s += np.sin(ph + p) * w * np.exp(-t / (decay * (1870 * pitch / f) ** 0.35))
    s *= env(n, 0.0015, 10)
    bite = hp(rng.standard_normal(n), 2) * env(n, 0.0008, 0.022) * 0.9         # 20 ms scrape, not a whoosh
    return (s * 0.34 + bite * 0.15 * bright).astype(np.float32)
def thump(f0=72, f1=40, decay=0.16, dur=0.5):
    n = int(dur * SR); t = np.arange(n) / SR; f = f1 + (f0 - f1) * np.exp(-t / 0.05)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.002, decay)).astype(np.float32)
def tick(pitch=1.0):
    n = int(0.05 * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * 3400 * pitch * t) * np.exp(-t / 0.007) + 0.5 * np.sin(2 * np.pi * 5600 * pitch * t) * np.exp(-t / 0.004)
    return (s + hp(rng.standard_normal(n)) * np.exp(-t / 0.0025) * 0.16).astype(np.float32)
def thud(gain=1.0):
    n = int(0.45 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * (95 * t - 42 * t ** 2)) * env(n, 0.003, 0.12) * gain).astype(np.float32)
def boom(dur=2.4):
    n = int(dur * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * (58 * t - 9 * t ** 2 * np.exp(-t))) * env(n, 0.004, 0.65) + 0.5 * np.sin(2 * np.pi * 29 * t) * env(n, 0.02, 0.9)
    return s.astype(np.float32)
def bell(f0=523.25, dur=2.8):
    n = int(dur * SR); t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f0 * r * t) * w * np.exp(-t / (1.1 / r ** 0.5)) for r, w in ((1, 1), (2.0, .5), (3.01, .3), (4.2, .15)))
    return (s * env(n, 0.004, 5)).astype(np.float32)
def crash():
    n = int(4.0 * SR); t = np.arange(n) / SR
    nz = np.convolve(rng.standard_normal(n), np.ones(6) / 6, 'same') * env(n, 0.002, 0.9) * 0.5
    b = boom(4.0)
    return (nz + b[:n] * 1.2).astype(np.float32)


# ---------------------------------------------------------------- the bed: a low drone that brightens as the piece shrinks
t = np.arange(N) / SR
land = T.marks['landing'] / FPS; rev = T.marks['reveal'] / FPS; sil = T.marks['silence'] / FPS; end = T.total / FPS
meas = [c for c in T.cuts if c['b'][0] == 'meas']; mt = np.array([c['F'] / FPS for c in meas])
prog = np.interp(t, mt, np.arange(1, len(mt) + 1) / 205.0, left=0.0, right=1.0)
def drone(base, det, bright):
    ph = 2 * np.pi * base * t
    d = (np.sin(ph) + np.sin(ph * (1 + det) + 0.3) + 0.6 * np.sin(ph * 1.5) + (0.25 + 0.5 * bright) * np.sin(ph * 2.0 + 0.5 * np.sin(2 * np.pi * 0.1 * t))
         + (0.1 + 0.45 * bright) * np.sin(ph * 3.0)) / 3.4
    return d * (0.55 + 0.25 * np.sin(2 * np.pi * t / 9.0) ** 2)
x = np.clip((t - (land - 1.5)) / 3.0, 0, 1)                       # theory zone: a darker, stranger chord; measured zone: the open fifth
for ch, det in ((0, 0.005), (1, -0.004)):
    th = drone(46.25, det * 1.6, 0.25) + 0.22 * np.sin(2 * np.pi * 46.25 * 1.414 * 2 * t + ch) * (0.6 + 0.4 * np.sin(2 * np.pi * t / 7.3))
    me = drone(55.0, det, prog)
    out[:, ch] += ((th * (1 - x) + me * x) * 0.19).astype(np.float32)
gate = np.ones(N, np.float32)
m = (t > sil - 0.4) & (t < rev); gate[m] = np.linspace(1, 0, m.sum()) ** 2          # the beat of silence before the answer
gate[t >= rev] = np.clip((t[t >= rev] - rev) / 2.0, 0, 1) * 0.85
gate *= np.clip(t / 0.6, 0, 1) * np.clip((end - t) / 2.5, 0, 1)
out *= gate[:, None]

# ---------------------------------------------------------------- every cut, on its contact frame
cuts = sorted(T.cuts, key=lambda c: c['F']); log = []
for i, c in enumerate(cuts):
    tc = c['F'] / FPS; z, idx = c['b']; kind = c['kind']
    p = (idx / 205.0) if z == 'meas' else -0.35                       # smaller pieces ring higher; the theory zone rings lower
    pitch = 2 ** ((p - 0.5) * 6 / 12.0) * (1 + rng.uniform(-0.012, 0.012))
    pan_drop = 0.55 if c['keep'] == 0 else -0.55                        # the discarded half falls away on this side
    if kind in ('slow', 'slow2', 'hook'):
        add(shing(pitch, 1.3, 0.34), tc, 0.72); add(thump(), tc, 0.40)
        add(thud(), tc + (c['sl'] + 5) / FPS, 0.42, pan_drop)
    elif kind == 'med':
        add(shing(pitch, 0.7, 0.16, 0.8), tc, 0.55); add(thump(64, 42, 0.09, 0.3), tc, 0.40)
        add(thud(), tc + (c['sl'] + 3) / FPS, 0.16, pan_drop)
    elif kind == 'fast':
        add(shing(pitch * 1.06, 0.28, 0.06, 0.7), tc, 0.36); add(tick(pitch), tc, 0.20)
    else:
        add(tick(pitch), tc, 0.34, 0.25 * (1 if i % 2 else -1))
    log.append(dict(F=c['F'], t=round(tc, 5), kind=kind, zone=z, idx=idx))
# ---------------------------------------------------------------- scripted hits
for f, name, kw in T.sfx:
    ts = f / FPS
    if name == 'hook':
        add(boom(), ts, 0.60); add(shing(0.82, 1.8, 0.55), ts, 0.70); add(thump(), ts, 0.5)
    elif name == 'boom': add(boom(), ts, kw.get('gain', 0.55) * 0.8)
    elif name == 'bell':
        add(bell(kw.get('f0', 523.25)), ts + 0.05, kw.get('gain', 0.17), -0.2); add(bell(kw.get('f0', 523.25) * 1.5), ts + 0.05, kw.get('gain', 0.17) * 0.35, 0.3)
    elif name == 'crash':
        add(crash(), ts, 0.80)
        for k, f0 in enumerate((261.63, 392.0, 523.25, 659.25)): add(bell(f0, 4.5), ts + 0.03, 0.16, (-0.5, 0.5, -0.2, 0.2)[k])

import pyloudnorm as pyln
from scipy.ndimage import maximum_filter1d, minimum_filter1d, uniform_filter1d
meter = pyln.Meter(SR); o = out.astype(np.float64); lufs = meter.integrated_loudness(o); pk0 = 0.0
def limit(x, thr=0.76):                              # -2.4 dBFS, so the AAC copy stays under about -1 dB true peak
    """Look-ahead peak limiter (15 ms hold, 20 ms smoothing): ducks the biggest hits cleanly under the ceiling."""
    pkv = np.abs(x).max(axis=1); e = maximum_filter1d(pkv, int(0.015 * SR))
    g = np.minimum(1.0, thr / np.maximum(e, 1e-9)); g = minimum_filter1d(g, int(0.015 * SR)); g = uniform_filter1d(g, int(0.020 * SR))
    return x * g[:, None]
for _ in range(3):                                   # normalise to -16 LUFS, limit, repeat until both hold
    o = pyln.normalize.loudness(o, meter.integrated_loudness(o), -16.0); pk0 = max(pk0, float(np.abs(o).max())); o = limit(o)
pk = float(np.abs(o).max())
sf.write(os.path.join(HERE, 'mix.wav'), o.astype(np.float32), SR)
json.dump(log, open(os.path.join(HERE, 'cuts.json'), 'w'))
print('mix ok', round(N / SR, 2), 's  cuts', len(log), ' lufs in', round(lufs, 1), ' biggest peak before limiting', round(pk0, 2), ' final peak', round(pk, 3), ' final lufs', round(meter.integrated_loudness(o), 2))
