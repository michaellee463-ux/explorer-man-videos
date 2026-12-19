"""Numbers measured on the 1,000-copy run (used on screen and in facts.md): the gap over time and how each copy ends."""
import numpy as np, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tl import *
import simdata as SD
ref = SD.arr('ens_ref'); dev = SD.arr('ens_dev', mmap=True); dr = SD.arr('ens_dr'); m = SD.M_PY
out = {}
# biggest gap between ANY two copies (same star), every 0.02 time units -> table used by the on-screen meter
from scipy.spatial.distance import pdist
if 'table' in sys.argv or not os.path.exists(f'{SIM}/ens_gap_pair.npy'):          # slow (about half a million pairs per star per step): `python3 ens_stats.py table` forces it
    tg_ = np.round(np.arange(0, 66.0 + 1e-9, 0.02), 6); gp = np.zeros(len(tg_))
    for a_, t_ in enumerate(tg_):
        i_ = int(round(t_ / 0.01)); R_ = ref[i_][None] + np.asarray(dev[:, i_], np.float64)
        gp[a_] = max(pdist(np.asarray(dev[:, i_, k_], np.float64) if t_ < 30 else R_[:, k_]).max() for k_ in range(3))
    np.save(f'{SIM}/ens_gap_pair.npy', gp); print('pairwise gap table saved', gp[0], gp[-1])
else: print('pairwise gap table: kept the saved one (run with "table" to recompute)')
print('nudges: max |dr| =', np.abs(np.linalg.norm(dr, axis=1)).max(), ' copies:', len(dr), ' un-nudged copy index 0:', dr[0])
out['max_nudge'] = float(np.linalg.norm(dr, axis=1).max()); out['gap'] = {}
for t in (0, 5, 10, 15, 16, 20, 25, 30, 35, 40, 42, 44, 46, 48, 50, 52, 54, 56, 58, 60, 62, 64, 66):
    g = SD.ens_gap(float(t)); out['gap'][str(t)] = g; print(f't={t:>2}: biggest gap {g:.3e} length units = {g/5:.3e} of the longest side (5); 1 part in {5/g:,.0f}')
def pieces(i):
    """per star k at grid step i (time 0.01 * i): base = the star is unbound from the other two's centre of mass, moving away and more than
    3 units out, and the other two are bound to each other; plus its distance, the pair's width right now and the pair's semi-major axis."""
    R = ref[i][None] + np.asarray(dev[:, i], np.float64); R0 = ref[i - 1][None] + np.asarray(dev[:, i - 1], np.float64)
    V = (R - R0) / 0.01; res = []
    for k in range(3):
        i_, j = [x for x in range(3) if x != k]; mb = m[i_] + m[j]
        cb = (m[i_] * R[:, i_] + m[j] * R[:, j]) / mb; vb = (m[i_] * V[:, i_] + m[j] * V[:, j]) / mb
        d = R[:, k] - cb; v = V[:, k] - vb; dist = np.linalg.norm(d, axis=1); mu = m[k] * mb / (m[k] + mb)
        Ek = 0.5 * mu * (v ** 2).sum(1) - m[k] * mb / dist; vr = (d * v).sum(1) / dist
        sep = np.linalg.norm(R[:, i_] - R[:, j], axis=1); vrel = V[:, i_] - V[:, j]; Eb = 0.5 * (m[i_] * m[j] / mb) * (vrel ** 2).sum(1) - m[i_] * m[j] / sep
        res.append(((Ek > 0) & (vr > 0) & (dist > 3.0) & (Eb < 0), dist, sep, -m[i_] * m[j] / (2 * np.minimum(Eb, -1e-12))))
    return res
def thrown(i, test='width'):
    """which star (0, 1, 2) each copy has thrown out at grid step i, -1 = none yet. Main test ('width'): base (see pieces) and the star is at
    least 4x farther away than the remaining pair is wide. Cross-checks: 'axis' = 4x the pair's semi-major axis instead; 'none' = base only."""
    ej = None
    for k, (base, dist, sep, abin) in enumerate(pieces(i)):
        ok = base & (dist > 4 * sep) if test == 'width' else base & (dist > 4 * abin) if test == 'axis' else base
        if ej is None: ej = np.full(len(ok), -1)
        ej[ok & (ej < 0)] = k
    return ej
for t_end in (58.0, 60.0, 62.0, 64.0, 66.0):
    ej = thrown(int(round(t_end / 0.01)))
    cnt = {int(k): int((ej == k).sum()) for k in (-1, 0, 1, 2)}
    print(f't={t_end}: thrown out (unbound, moving away): lightest m=3: {cnt[0]}, m=4: {cnt[1]}, m=5: {cnt[2]}, none yet: {cnt[-1]}')
    out[f'ejected_{t_end}'] = cnt
# the on-screen note must be true on EVERY frame it is shown: count on each frame of the "THROWN OUT" card, with the main test and two cross-checks, and quote a floor
cd = [c for c in CARDS if c.get('fine') == '__EJECT__'][0]; fr = [f for f in range(NF) if cd['t0'] <= f / FPS < cd['t1']]
gi = [max(1, int(np.floor(ens_simt(f / FPS) / 0.01 + 1e-9))) for f in fr]; i_end = int(round(66.0 / 0.01)); lows = []
out['ejected_card'] = {'frames': [fr[0], fr[-1]], 'sim_t': [round(ens_simt(fr[0] / FPS), 3), round(ens_simt(fr[-1] / FPS), 3)]}
for test, lab in (('width', 'main test (4x the width of the pair right now)'), ('axis', "cross-check (4x the pair's semi-major axis)"), ('none', 'cross-check (no distance-ratio condition)')):
    n_fr = [int((thrown(i, test) >= 0).sum()) for i in gi]; n_end = int((thrown(i_end, test) >= 0).sum()); lows.append(min(n_fr))
    out['ejected_card'][test] = {'min': min(n_fr), 'max': max(n_fr), 'end_of_run': n_end}
    print(f'while the card is up (frames {fr[0]}-{fr[-1]}, sim t {ens_simt(fr[0] / FPS):.2f}-{ens_simt(fr[-1] / FPS):.2f}), {lab}: between {min(n_fr)} and {max(n_fr)} copies have thrown a star out; at the end of the run (t = 66): {n_end}')
n_floor = min(lows) // 50 * 50
out['fine'] = f'so far in this run: {n_floor:,}+ of the 1,000 copies have thrown a star out'
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ens_stats.json'), 'w'), indent=1); print(out['fine'])
# when is the gap first bigger than the triangle's shortest side / whole triangle
ts = np.arange(0, 66.01, 0.05); gs = np.array([SD.ens_gap(float(t)) for t in ts])
for thr, lab in ((5e-3, '1 thousandth of the longest side'), (0.05, '1 hundredth'), (0.5, '1 tenth'), (5.0, 'the whole longest side')):
    k = np.argmax(gs > thr); print(f'gap first exceeds {lab} at sim t = {ts[k]:.2f}' if gs[k] > thr else f'gap never exceeds {lab}')
