"""Theatrical sound design, no voice (Michael, Dec 1 2026): cinematic drone that builds, a metallic blade 'shing' on every slow cut
(short ticks when the cuts race), a soft thud when a half drops away, a deep boom + bell at each milestone, a silence beat and a big
impact at the reveal. No whoosh/swoosh/riser effects (Michael's standing rule)."""
import numpy as np, soundfile as sf, math
import render as R
SR = 48000; L = int(R.TOTAL * SR); t = np.arange(L) / SR; rng = np.random.default_rng(1)
out = np.zeros(L)
def add(sig, at, gain=1.0):
    i = int(at * SR)
    if i >= L or i < 0: return
    n = min(len(sig), L - i); out[i:i + n] += sig[:n] * gain
def env(n, a, d):
    e = np.exp(-np.arange(n) / SR / d); k = int(a * SR); e[:k] *= np.linspace(0, 1, k) if k else 1; return e
def shing(gain=1.0):
    n = int(1.1 * SR); tt = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * tt + p) * w for f, w, p in ((1870, .5, 0), (2960, .8, 1), (4410, .6, 2), (6230, .4, .5), (8150, .25, 1.3)))
    s *= env(n, 0.002, 0.28)
    nz = rng.standard_normal(n) * env(n, 0.001, 0.035); nz = np.diff(np.concatenate([[0], nz]))  # bright scrape
    return (s * 0.35 + nz * 0.6) * gain
def tick(gain=1.0):
    n = int(0.03 * SR); tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * 3400 * tt) * np.exp(-tt / 0.006) + np.diff(np.concatenate([[0], rng.standard_normal(n)])) * np.exp(-tt / 0.003) * 0.3) * gain
def thud(gain=1.0):
    n = int(0.45 * SR); tt = np.arange(n) / SR
    return np.sin(2 * np.pi * (95 * tt - 40 * tt ** 2)) * env(n, 0.003, 0.12) * gain
def boom(gain=1.0, dur=2.2):
    n = int(dur * SR); tt = np.arange(n) / SR
    s = np.sin(2 * np.pi * (58 * tt - 9 * tt ** 2)) * env(n, 0.004, 0.65)
    s += 0.5 * np.sin(2 * np.pi * 29 * tt) * env(n, 0.02, 0.9)
    return s * gain
def bell(f0=523.25, gain=1.0):
    n = int(2.6 * SR); tt = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f0 * r * tt) * w * np.exp(-tt / (1.1 / r ** 0.5)) for r, w in ((1, 1), (2.0, .5), (3.01, .3), (4.2, .15)))
    return s * env(n, 0.004, 5) * gain
def crash(gain=1.0):
    n = int(3.5 * SR); tt = np.arange(n) / SR
    nz = rng.standard_normal(n); nz = np.convolve(nz, np.ones(6) / 6, 'same')
    return (nz * env(n, 0.002, 0.9) * 0.5 + boom(1.0, 3.5)[:n] * 1.2) * gain
# --- drone bed: two detuned low tones + fifth, brightness builds with the cut number; dips to silence before the reveal
cc = np.array([R.cut_at(x) for x in np.arange(0, R.TOTAL, 0.05)]); cc = np.interp(t, np.arange(0, R.TOTAL, 0.05), cc)
prog = np.clip(cc / 205, 0, 1)
base = 55.0
ph = 2 * np.pi * base * t
drone = (np.sin(ph) + np.sin(ph * 1.005 + 0.3) + 0.6 * np.sin(ph * 1.5) + (0.25 + 0.5 * prog) * np.sin(ph * 2.0 + 0.5 * np.sin(2 * np.pi * 0.1 * t))
         + (0.1 + 0.45 * prog) * np.sin(ph * 3.0)) / 3.4
drone *= 0.55 + 0.25 * np.sin(2 * np.pi * t / 9.0) ** 2
gate = np.ones(L); r0 = R.REVEAL_T
gate[(t > r0 - 1.6) & (t < r0)] = np.linspace(1, 0, ((t > r0 - 1.6) & (t < r0)).sum())  # silence beat before the answer
gate[t >= r0] = np.clip((t[t >= r0] - r0) / 1.5, 0, 1) * 0.8
fade = np.clip(t / 1.0, 0, 1) * np.clip((R.TOTAL - t) / 2.0, 0, 1)
out += drone * gate * fade * 0.16
# --- cut events: find each integer crossing of the cut curve
ts = np.arange(0, R.TOTAL, 0.002); cs = np.array([R.cut_at(x) for x in ts])
events = []
for k in range(1, 206):
    idx = np.argmax(cs >= k - 1 + 1e-6) if (cs >= k - 1 + 1e-6).any() else None  # cut k starts when c passes k-1
    if idx is None or (k > 1 and cs[idx] < k - 1): continue
    events.append((ts[idx], k))
# (cut 1 is found by the scan at t=0)
last = -9
for i, (te, k) in enumerate(events):
    nxt = events[i + 1][0] if i + 1 < len(events) else te + 2
    gap = nxt - te
    if gap > 0.45:
        add(shing(0.9 if te - last > 1 else 0.6), te + 0.02)
        if gap > 0.8: add(thud(0.5), te + gap * 0.55)
    else:
        add(tick(0.35), te)
    last = te
# --- milestone hits: when each milestone label first appears in the HUD
for m in R.MS:
    if m['key'] == 'universe': continue
    hit = next((x for x, c in zip(ts, cs) if abs(c - m['c']) < 2.2), None)
    if hit is None: continue
    if m['key'] == 'planck':
        add(crash(1.2), R.REVEAL_T); continue
    add(boom(0.55), hit); add(bell(392.0 if m['key'] in ('probe',) else 523.25, 0.18), hit + 0.05)
# hook: one big boom on frame 1
add(boom(0.7), 0.0)
import pyloudnorm as pyln
meter = pyln.Meter(SR); lufs = meter.integrated_loudness(out)
out = pyln.normalize.loudness(out, lufs, -16.0)
pk = np.abs(out).max(); out = out / max(1, pk / 0.89)
sf.write('mix.wav', out.astype(np.float32), SR)
print('mix ok', round(R.TOTAL, 1), 's  events', len(events), ' lufs in', round(lufs, 1))
