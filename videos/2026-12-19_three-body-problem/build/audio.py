"""Sound design, no voice (Michael's brief): a quiet pad (music bed), soft bell tones placed by the simulation itself
(one bell each time two stars swing past each other; pitch = which pair, loudness = how close), the same bells for a sample of the
1,000 copies (they ring together while the copies agree and scatter into a shimmer when the futures split), and ONE low impact
on the reveal. There is NO whoosh, swoosh, swish, riser or transition effect: nothing here sweeps noise or glides upward in pitch.
  python3 audio.py  -> mix.wav (48 kHz stereo) + mix_info.json"""
import numpy as np, json, os, math, sys
from scipy.signal import fftconvolve, butter, sosfilt
import soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tl import *
import simdata as SD
SR = 48000; N = int(round(TOTAL * SR)); HERE = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(11)
NOTE = {'D3': 146.83, 'F3': 174.61, 'A3': 220.0, 'C4': 261.63, 'D4': 293.66, 'E4': 329.63, 'F4': 349.23, 'G4': 392.0, 'A4': 440.0, 'Bb3': 233.08, 'Bb2': 116.54,
        'C5': 523.25, 'D5': 587.33, 'E5': 659.26, 'F5': 698.46, 'G5': 783.99, 'A5': 880.0, 'D2': 73.42, 'F2': 87.31, 'C3': 130.81, 'G3': 196.0, 'A2': 110.0, 'C2': 65.41, 'G2': 98.0}
PAIR_NOTE = {(1, 2): 'D5', (0, 2): 'A4', (0, 1): 'F5'}          # (m4,m5) the heavy pair, (m3,m5), (m3,m4)
TAIL = 6 * SR                                                    # bell tails that run past the end are folded onto the start (seamless loop)
bells = np.zeros((N + TAIL, 2)); counts = {'bells_single': 0, 'bells_two_body': 0, 'bells_figure_eight': 0, 'bells_copies': 0, 'impacts': 0, 'whoosh_or_riser_or_transition_effects': 0}

def add_bell(tau, f, amp, decay=0.9, pan=0.0, bright=0.0):
    i0 = int(tau * SR)
    if i0 < 0 or i0 >= N: return
    n = min(int(decay * 5.5 * SR), N + TAIL - i0); t = np.arange(n) / SR
    env = (1 - np.exp(-t / 0.004)) * np.exp(-t / decay)
    w = (np.sin(2 * np.pi * f * t) + (0.34 + 0.3 * bright) * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t / (decay * 0.5)) + (0.16 + 0.18 * bright) * np.sin(2 * np.pi * 2.76 * f * t) * np.exp(-t / (decay * 0.25))
         + (0.07 + 0.08 * bright) * np.sin(2 * np.pi * 5.4 * f * t) * np.exp(-t / (decay * 0.12)))
    l = math.sqrt(0.5 * (1 - pan)); r = math.sqrt(0.5 * (1 + pan)); s = amp * env * w
    bells[i0:i0 + n, 0] += s * l; bells[i0:i0 + n, 1] += s * r

def minima(d, t, thr=0.9, win=0.12):
    """local minima of a pair distance below thr: list of (time, distance)"""
    k = np.where((d[1:-1] < d[:-2]) & (d[1:-1] <= d[2:]) & (d[1:-1] < thr))[0] + 1; out = []
    dt = t[1] - t[0]; w = max(1, int(win / dt))
    for i in k:
        if d[i] <= d[max(0, i - w):i + w + 1].min() + 1e-15: out.append((t[i], d[i]))
    return out

def amp_of(d): return float(np.clip(0.30 + 0.20 * math.log10(0.9 / max(d, 1e-4)), 0.22, 0.85))

# ---- single run (hook, from-rest scene, loop-out)
t = SD.arr('py_t'); r = SD.arr('py_r'); events = []
for (a, b) in ((0, 1), (0, 2), (1, 2)):
    d = np.linalg.norm(r[:, a] - r[:, b], axis=1)
    for (te, de) in minima(d, t): events.append((te, de, a, b))
def pan_y(te): p = SD.py_pos(te); return p
for (te, de, a, b) in events:
    mid = 0.5 * (SD.py_pos(te)[a] + SD.py_pos(te)[b]); pan = float(np.clip((mid[0] - 0.25) / 3.0, -0.8, 0.8)); f = NOTE[PAIR_NOTE[(a, b)]]     # +x is screen-right
    for (lo, hi, fn) in ((T_HOOK, T_HOOK + RATE * B_TWO, lambda x: (x - T_HOOK) / RATE), (T_HOOK - RATE * (TOTAL - B_OUT), T_HOOK, lambda x: TOTAL - (T_HOOK - x) / RATE),
                         (0.0, RATE * (B_F8 - B_REST - REST_HOLD), lambda x: B_REST + REST_HOLD + x / RATE)):
        if lo <= te < hi: add_bell(fn(te), f, 0.5 * amp_of(de), 1.0, pan, bright=amp_of(de)); counts['bells_single'] += 1
# ---- two stars: one consonant pair of notes at each closest approach (regular = order)
P2 = tb_info()['P']; rate2 = 1.75 * P2 / (B_REST - B_TWO)
for k in range(3):
    tau = B_TWO + (0.5 + k) * P2 / rate2
    if tau < B_REST - 0.05: add_bell(tau, NOTE['D5'], 0.30, 1.2, 0.0); add_bell(tau, NOTE['A4'], 0.24, 1.2, 0.0); counts['bells_two_body'] += 2
# ---- figure-eight: a star crosses the centre every third of a period: a steady three-note pattern
P8 = f8_info()['P']; seq = ['D5', 'A4', 'F5']
for k in range(40):
    tau = B_F8 + (k * P8 / 3.0) / F8_RATE
    if tau < B_ENS - 0.3: add_bell(tau, NOTE[seq[k % 3]], 0.26, 0.8, [-0.5, 0.0, 0.5][k % 3]); counts['bells_figure_eight'] += 1
# ---- the copies: same bells for 60 of the 1,000 copies
ref = SD.arr('ens_ref'); dev = SD.arr('ens_dev', mmap=True); te_ = SD.arr('ens_t'); sub = np.arange(0, 1000, 17)[:60]; NS_ = len(sub)
xs = np.array([k[0] for k in ENS_KEYS]); ys = np.array([k[1] for k in ENS_KEYS])
def ens_tau(ts): return float(np.interp(ts, ys[1:], xs[1:]))
for c in sub:
    rc = ref + np.asarray(dev[c], np.float64)
    for (a, b) in ((0, 1), (0, 2), (1, 2)):
        d = np.linalg.norm(rc[:, a] - rc[:, b], axis=1)
        for (tev, de) in minima(d, te_):
            if tev <= 0.02 or tev >= 65.9: continue
            tau = ens_tau(tev); rate = ens_rate(tau); i = int(round(tev / 0.01)); mid = 0.5 * (rc[i, a] + rc[i, b]); fit = cam(tau)['fit']
            pan = float(np.clip((mid[0] - cam(tau)['tg'][0]) / fit, -0.85, 0.85)); f = NOTE[PAIR_NOTE[(a, b)]]
            # while the copies agree their bells coincide (amplitudes add): 1/NS each. Once they disagree the bells scatter (powers add): 1/sqrt(NS) each
            wdec = float(np.clip((math.log10(SD.ens_gap(tev) / 5.0) + 2.5) / 2.0, 0, 1)); norm = (1 + (math.sqrt(NS_) - 1) * wdec) / NS_
            add_bell(tau, f, (0.62 if rate < 3 else 0.36) * amp_of(de) * norm, 0.9 if rate < 3 else 0.30, pan, bright=amp_of(de)); counts['bells_copies'] += 1

# ---- pad: four slow chords, cross-faded, cyclic so the last chord leads back into the first (loop)
CH = [['D2', 'A2', 'D3', 'F3', 'A3', 'E4'], ['Bb2', 'F3', 'Bb3', 'D4', 'A4'], ['F2', 'C3', 'F3', 'A3', 'C4', 'G4'], ['C2', 'G2', 'C3', 'E4', 'G4', 'D5']]
SEG = TOTAL / 8.0; tt = np.arange(N) / SR; pad = np.zeros((N, 2))
for k in range(8):
    ch = CH[k % 4]; c0 = k * SEG; x = np.zeros((N, 2))
    # envelope: equal-power cross-fade over 2.4 s at both ends, wrapping around the loop point
    dist = ((tt - c0 + TOTAL / 2) % TOTAL) - TOTAL / 2                      # time since this chord's start, wrapped to [-T/2, T/2)
    env = np.clip((dist + 1.2) / 2.4, 0, 1) * np.clip((SEG + 1.2 - dist) / 2.4, 0, 1); env = np.sin(env * np.pi / 2) ** 2
    for j, nm in enumerate(ch):
        f = NOTE[nm]; g = 0.9 if j == 0 else 0.5 / (1 + 0.25 * j)
        for det, pn in ((-0.0017, -0.6), (0.0, 0.0), (0.0019, 0.6)):
            ph = rng.uniform(0, 2 * np.pi); trem = 1 + 0.08 * np.sin(2 * np.pi * (0.07 + 0.02 * j) * tt + ph)
            w = np.sin(2 * np.pi * f * (1 + det) * tt + ph) + (0.34 if f > 120 else 0.5) * np.sin(2 * np.pi * 2 * f * (1 + det) * tt + 2 * ph) + (0.10 if f > 250 else 0.0) * np.sin(2 * np.pi * 3 * f * (1 + det) * tt + 3 * ph)
            x[:, 0] += g * w * trem * math.sqrt(0.5 * (1 - pn)); x[:, 1] += g * w * trem * math.sqrt(0.5 * (1 + pn))
    pad += x * env[:, None]
pad /= np.abs(pad).max()
duck = 1.0 - 0.45 * np.clip(1 - np.abs(tt - (REVEAL_T - 0.35)) / 0.35, 0, 1)        # a short dip (a held breath) before the reveal, not a riser
pad *= duck[:, None]

# ---- the one impact (reveal): a low drum-like hit: a sine that FALLS in pitch (66 -> 36 Hz), two low tones, and a 60 ms low thump
imp = np.zeros(N); i0 = int(REVEAL_T * SR); n = int(3.2 * SR); ti = np.arange(n) / SR
fz = 36 + 30 * np.exp(-ti / 0.16); ph = 2 * np.pi * np.cumsum(fz) / SR
att = (1 - np.exp(-ti / 0.004))
body = np.tanh(2.0 * np.sin(ph)) / np.tanh(2.0) * att * np.exp(-ti / 0.75) + 0.5 * np.sin(0.5 * ph) * np.exp(-ti / 1.1)
body += att * (0.45 * np.sin(2 * np.pi * 98.0 * ti) * np.exp(-ti / 0.38) + 0.32 * np.sin(2 * np.pi * 146.83 * ti) * np.exp(-ti / 0.55))     # so small phone speakers still hear the hit
th = rng.normal(size=n) * np.exp(-ti / 0.018); th = sosfilt(butter(4, 380, 'lowpass', fs=SR, output='sos'), th)
imp[i0:i0 + n] = body + 0.5 * th / (np.abs(th).max() + 1e-9); counts['impacts'] = 1

# ---- space: a soft reverb on the bells (decaying filtered-noise impulse response)
ir_n = int(2.6 * SR); ti = np.arange(ir_n) / SR; ir = rng.normal(size=(ir_n, 2)) * np.exp(-ti / 0.55)[:, None]; ir = sosfilt(butter(2, [300, 5200], 'bandpass', fs=SR, output='sos'), ir, axis=0)
ir /= np.sqrt((ir ** 2).sum(0))[None]
wet = np.stack([fftconvolve(bells[:, c], ir[:, c])[:N + TAIL] for c in range(2)], 1)
bells[:TAIL] += bells[N:]; wet[:TAIL] += wet[N:]; bells = bells[:N]; wet = wet[:N]          # fold the tails onto the start
mix = 0.26 * pad + 0.95 * bells + 0.36 * wet + 0.50 * imp[:, None]
peak = np.abs(mix).max(); mix = np.tanh(mix / peak * 1.6) / np.tanh(1.6) * 0.89
fade = int(0.003 * SR); mix[:fade] *= np.linspace(0, 1, fade)[:, None]; mix[-fade:] *= np.linspace(1, 0, fade)[:, None]
sf.write(os.path.join(HERE, 'mix_raw.wav'), mix, SR, subtype='PCM_24')
# ---- loudness: one fixed gain for the whole mix (no compression), aimed at -16 LUFS with the true peak kept under -1.5 dBTP
import subprocess, re
def measure(path):
    o = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    tail = o[o.rindex('Summary:'):]; return float(re.search(r'I:\s+(-?[\d.]+) LUFS', tail).group(1)), float(re.search(r'Peak:\s+(-?[\d.]+) dBFS', tail).group(1)), float(re.search(r'LRA:\s+(-?[\d.]+) LU', tail).group(1))
I0, P0, L0 = measure(os.path.join(HERE, 'mix_raw.wav')); gain_db = min(-16.0 - I0, -1.5 - P0)
sf.write(os.path.join(HERE, 'mix.wav'), mix * 10 ** (gain_db / 20), SR, subtype='PCM_24')
I1, P1, L1 = measure(os.path.join(HERE, 'mix.wav')); os.remove(os.path.join(HERE, 'mix_raw.wav'))
json.dump({'sample_rate': SR, 'seconds': N / SR, 'layers': ['pad (4 slow chords, cyclic)', 'bells placed by the simulation at close passes', 'reverb on the bells', 'one low impact at the reveal'],
           'counts': counts, 'impact_time_s': REVEAL_T, 'single_run_close_passes': len(events), 'gain_db': round(gain_db, 2),
           'integrated_lufs': I1, 'true_peak_dbtp': P1, 'loudness_range_lu': L1}, open(os.path.join(HERE, 'mix_info.json'), 'w'), indent=1)
print(counts, 'peak before limiter', round(float(peak), 3), '| final', I1, 'LUFS', P1, 'dBTP', 'LRA', L1)
