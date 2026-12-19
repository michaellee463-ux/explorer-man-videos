"""Python checks for every number and every simulated picture in the Short "The Three-Body Problem" (2026-12-19).
Run:  python3 compute.py > compute_output.txt     (needs the arrays written by build/simrun.py in /tmp/em3b/sim)
Units: G = 1, the classic "N-body units" of the Pythagorean problem (masses 3, 4, 5; lengths = the triangle's side units).
Nothing here is in kilometres or years: the video never claims real sizes or times (labelled on screen and in the description)."""
import sys, os, json, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'build'))
from sim import *
from gbs import gbs
from scipy.integrate import solve_ivp
import tl, simdata as SD
from tl import *
P = print
P('=== 1. Dates on screen ===')
P('2026 - 1687 (Newton, Principia) =', 2026 - 1687, 'years  -> "SOLVED FOR 300+ YEARS" holds')
P('2026 - 1710 (Johann Bernoulli\'s full proof that the orbits are conic sections) =', 2026 - 1710, 'years  -> still "300+"')
P('2026 - 1890 =', 2026 - 1890, '| 2026 - 1912 =', 2026 - 1912, '| figure-eight: found 1993, proven 2000')

P('\n=== 2. The start of the three-star run (Burrau\'s "Pythagorean problem") ===')
m = M_PY; r0 = np.array(R_PY, float)
d01, d02, d12 = (np.linalg.norm(r0[a] - r0[b]) for a, b in ((0, 1), (0, 2), (1, 2)))
P('masses', m, ' start positions', r0.tolist(), ' all at rest')
P(f'sides: |m3-m4| = {d01}, |m3-m5| = {d02}, |m4-m5| = {d12}   (a 3-4-5 right triangle; each mass sits opposite the side of its own length)')
P('centre of mass:', (m[:, None] * r0).sum(0) / m.sum(), ' total energy E0 =', energy(m, py_y0()), ' angular momentum =', angmom(m, py_y0()))

P('\n=== 3. Is the three-star run converged? (the run on screen is the 80-bit GBS run, tolerance 1e-17) ===')
t_chk = np.array([10.0, 20, 30, 40, 50, 56, 60, 66])
Y17, n17, _ = gbs(m, py_y0(), 66.0, tol=1e-17, t_out=t_chk); Y15, n15, _ = gbs(m, py_y0(), 66.0, tol=1e-15, t_out=t_chk)
Y17 = Y17.astype(float); Y15 = Y15.astype(float)
for k, t in enumerate(t_chk):
    P(f't = {t:4.0f}: |tol 1e-17 run - tol 1e-15 run| = {np.abs(Y17[k, :6] - Y15[k, :6]).max():.2e} length units;  energy drift (1e-17 run) = {abs(energy(m, Y17[k]) / energy(m, py_y0()) - 1):.1e}')
s64 = integrate(m, py_y0(), 66.0, rtol=1e-13, atol=1e-13, t_eval=t_chk)
for k, t in enumerate(t_chk):
    P(f't = {t:4.0f}: |ordinary 64-bit DOP853 (rtol 1e-13) - 80-bit GBS| = {np.abs(s64.y[:6, k] - Y17[k, :6]).max():.2e}')
P('-> two extended-precision runs agree to far better than a pixel (1 pixel is about 0.006 length units) for the whole clip;')
P('   an ordinary 64-bit run drifts away from them late in the run. That is why the video uses the 80-bit runs.')
py_t = SD.arr('py_t'); py_r = SD.arr('py_r'); py_v = SD.arr('py_v')
P('closest passes (each sampled minimum is re-integrated locally with dense output, because a star crosses a gap this small in less than one stored sample):')
rhs = rhs_factory(m); close = []
for (a, b, nm) in ((1, 2, 'm4-m5'), (0, 2, 'm3-m5'), (0, 1, 'm3-m4')):
    d = np.linalg.norm(py_r[:, a] - py_r[:, b], axis=1); k = np.where((d[1:-1] < d[:-2]) & (d[1:-1] <= d[2:]) & (d[1:-1] < 0.3) & (py_t[1:-1] < 62))[0] + 1
    for i in k:
        y0 = np.concatenate([py_r[i - 2].ravel(), py_v[i - 2].ravel()]); s = solve_ivp(rhs, (py_t[i - 2], py_t[i + 2]), y0, method='DOP853', rtol=1e-12, atol=1e-14, dense_output=True)
        tf = np.linspace(py_t[i - 2], py_t[i + 2], 40001); Yf = s.sol(tf); df = np.hypot(Yf[2 * a] - Yf[2 * b], Yf[2 * a + 1] - Yf[2 * b + 1]); j = int(np.argmin(df)); close.append((df[j], tf[j], nm))
for dmin, tmin, nm in sorted(close)[:6]: P(f'   {nm}: distance {dmin:.6f} length units ({dmin / 5:.1e} of the longest side) at t = {tmin:.4f}')
i60 = int(round(60 / 0.0005)); i70 = int(round(70 / 0.0005))
P('distance of the lightest star (m = 3) from the centre of mass: t=60:', round(float(np.linalg.norm(py_r[i60, 0])), 2), ' t=70:', round(float(np.linalg.norm(py_r[i70, 0])), 2), ' -> in the un-nudged run the lightest star is thrown out near t = 60 and the other two stay as a pair')

P('\n=== 4. Two stars: the exact formula (Kepler ellipse) against a numerical run ===')
tb = tb_info = json.load(open(f'{SIM}/tb.json')); a_, e_, Pk = tb['a'], tb['e'], tb['P']
P(f'masses 4 and 5, relative ellipse a = {a_}, e = {e_}; period from the formula 2*pi*sqrt(a^3/(m1+m2)) = {2 * math.pi * math.sqrt(a_ ** 3 / 9):.6f} (stored {Pk:.6f})')
tb_r = SD.arr('tb_r'); m2 = np.array([4.0, 5.0])
def rhs2(t, y):
    d = y[2:4] - y[0:2]; r3 = (d @ d) ** 1.5; return np.concatenate([y[4:8], m2[1] * d / r3, -m2[0] * d / r3])
v0 = (tb_r[1, 1:3] - tb_r[0, 1:3]) / 0.001; v1 = (tb_r[2, 1:3] - tb_r[0, 1:3]) / 0.002    # central difference at sample 1
y0 = np.concatenate([tb_r[1, 1], tb_r[1, 2], v1[0], v1[1]]); te = np.arange(1, 3 * int(Pk / 0.001), 500) * 0.001
s2 = solve_ivp(rhs2, (0.001, te[-1]), y0, method='DOP853', rtol=1e-12, atol=1e-12, t_eval=te)
ex = np.stack([tb_r[np.round(te / 0.001).astype(int), 1], tb_r[np.round(te / 0.001).astype(int), 2]], 1).reshape(len(te), 4)
P(f'max |numerical run - exact formula| over {te[-1] / Pk:.2f} periods = {np.abs(s2.y[:4].T - ex).max():.1e} length units (start velocity taken from the formula by finite difference)')
P('each star keeps to its own ellipse round the shared centre of mass: centre of mass stays at', (m2[0] * tb_r[::2000, 1] + m2[1] * tb_r[::2000, 2]).__abs__().max())

P('\n=== 5. The figure-eight (three equal masses on one curve) ===')
f8 = json.load(open(f'{SIM}/f8.json')); y8 = f8_y0()
P('start: x1 = (-0.97000436, 0.24308753) = -x2, x3 = 0; v3 = (0.93240737, 0.86473146) = -2 v1 = -2 v2 (Simo\'s numbers, from R. Montgomery\'s page)')
P(f'period found = {f8["P"]:.9f}; return error after one period = {f8["ret_err"]:.2e}; energy = {energy(M_F8, y8):.5f}; angular momentum = {angmom(M_F8, y8):.1e}')
f8r = SD.arr('f8_r'); n8 = int(round(f8['P'] / 0.001)); third = int(round(f8['P'] / 3 / 0.001))
P('star 2 is where star 1 was a third of a period earlier (all three chase each other on one curve): max |r2(t) - r1(t - P/3)| =', float(np.abs(f8r[third:n8, 1] - f8r[0:n8 - third, 0]).max()), ' (limited by the 0.001 sampling); other order:',
  float(np.abs(f8r[third:n8, 0] - f8r[0:n8 - third, 1]).max()))

P('\n=== 6. The 1,000 copies ===')
dr = SD.arr('ens_dr'); nd = np.linalg.norm(dr, axis=1)
P(f'copies: {len(dr)} (copy 0 is not nudged); every other copy: the lightest star\'s START is moved by a random offset inside a disc of radius 1e-6')
P(f'biggest nudge = {nd.max():.4e} length units = {nd.max() / 3:.2e} of the shortest side (3), {nd.max() / 5:.2e} of the longest side (5)  -> "LESS THAN 1 MILLIONTH OF THE TRIANGLE\'S SIZE" holds for every side')
P(f'smallest non-zero nudge = {nd[1:].min():.2e}; mean = {nd[1:].mean():.2e}')
st = json.load(open(os.path.join(HERE, 'build', 'ens_stats.json')))
P('biggest gap between any two copies of the same star (length units | fraction of the longest side):')
for t in (0, 10, 20, 30, 40, 44, 46, 48, 50, 52, 54, 56, 58, 60, 62, 64, 66):
    g = SD.ens_gap(float(t)); P(f'   sim t = {t:2d}: {g:.3e} | {g / 5:.3e}')
ts = np.arange(0, 66.001, 0.02); gs = np.array([SD.ens_gap(float(t)) for t in ts]) / 5
xs = np.array([k[0] for k in ENS_KEYS]); ys = np.array([k[1] for k in ENS_KEYS])
def vid(t): return float(np.interp(t, ys[1:], xs[1:]))
for thr, lab in ((1e-3, '1 thousandth'), (1e-2, '1 hundredth'), (1e-1, '1 tenth'), (1.0, 'the whole longest side')):
    k = int(np.argmax(gs > thr)); P(f'gap first passes {lab} of the triangle at sim t = {ts[k]:.2f}  = video {vid(ts[k]):.2f} s')
P('cards against these numbers:')
for (a, b, lab) in ((T_FF, 47.5, 'THEY MOVE AS ONE'), (47.5, 52.0, 'THE TINY GAPS KEEP GROWING'), (52.0, 56.2, '1,000 DIFFERENT FUTURES'), (56.2, 59.6, 'A TINY NUDGE CHANGES EVERYTHING'), (59.6, 62.5, 'ONE STAR GETS THROWN OUT')):
    P(f'   {a:4.1f}-{b:4.1f} s  "{lab}": sim t {tl.simt(a):5.1f} -> {tl.simt(b - 1e-6):5.1f}; gap {SD.ens_gap(tl.simt(a)) / 5:.1e} -> {SD.ens_gap(tl.simt(b - 1e-6)) / 5:.1e} of the triangle')
P('growth of the gap from the start to the end of the clip: x', f'{SD.ens_gap(66.0) / SD.ens_gap(0.0):,.0f}')
for k in ('58.0', '60.0', '62.0', '64.0', '66.0'):
    c = st['ejected_' + k]; P(f'sim t = {k}: copies that have thrown a star out (that star is unbound, moving away, and at least 4x farther than the remaining pair is wide): '
                               f'{c["0"] + c["1"] + c["2"]} of 1000  (lightest m=3: {c["0"]}, m=4: {c["1"]}, heaviest m=5: {c["2"]})')
ec = st['ejected_card']; n_note = int(st['fine'].split(':')[1].split('+')[0].replace(',', ''))
for key, lab in (('width', 'same test'), ('axis', "cross-check: 4x the pair's semi-major axis instead of its width right now"), ('none', 'cross-check: no distance-ratio condition')):
    P(f'while the "THROWN OUT" card is on screen (frames {ec["frames"][0]}-{ec["frames"][1]}, sim t {ec["sim_t"][0]:.2f}-{ec["sim_t"][1]:.2f}), counted on every frame, {lab}: '
      f'between {ec[key]["min"]} and {ec[key]["max"]} of 1000; at the end of the run (sim t = 66): {ec[key]["end_of_run"]}')
ok_note = all(ec[k]['min'] >= n_note for k in ('width', 'axis', 'none')); assert ok_note
P('on-screen note:', st['fine'], f'-> true on every frame it is shown, by all three tests: {ok_note}')
P('description says "about 200 of the 1,000 copies" at the end of the clip: the three tests give', [ec[k]['end_of_run'] for k in ('width', 'axis', 'none')])

P('\n=== 7. Picture checks ===')
q, _ = project(41.0, np.array([[1.0, 3.0, 0.0], [1.0 + 1e-3, 3.0, 0.0], [1.0, 3.0 + 1e-3, 0.0]]))
jx = np.linalg.norm(q[1] - q[0]) / 1e-3; jy = np.linalg.norm(q[2] - q[0]) / 1e-3
P(f'inset "ZOOM x1,000,000": at the orange star the camera shows {jx:.1f} px per unit along x and {jy:.1f} px per unit along y;')
P(f'   the 1e-6 nudge disc is drawn {1e-6 * jx * 1e6:.1f} px by {1e-6 * jy * 1e6:.1f} px (half-axes) = exactly 1,000,000 x its real size on screen ({1e-6 * jx:.6f} px)')
P('speed of the single runs: 1 video second =', RATE, 'time units; figure-eight:', F8_RATE, '; 1,000 copies: sim t per video s by segment:', [(a[0], b[0], round((b[1] - a[1]) / (b[0] - a[0]), 2)) for a, b in zip(ENS_KEYS[:-1], ENS_KEYS[1:])])
P('loop: last frame shows sim t =', round(tl.simt((NF - 1) / FPS), 4), ', frame 0 shows sim t =', tl.simt(0.0), '(one frame apart, same camera)')
P('video length:', NF, 'frames at', FPS, 'fps =', NF / FPS, 's')

P('\n=== 8. Reading time of every card ===')
for c in CARDS:
    words = len((c.get('kicker', '') + ' ' + ' '.join(l[0] for l in c['lines']) + ' ' + c.get('sub', '') + ' ' + c.get('pill', '')).split()); d = c['t1'] - c['t0']
    P(f"{c['t0']:5.1f}-{c['t1']:5.1f} s  {d:3.1f} s  {words:2d} words  {words / d:3.1f} words/s  | {c.get('kicker', '')} / {' '.join(l[0] for l in c['lines'])}" + (f" / {c['sub']}" if c.get('sub') else '') + (f" / [{c['pill']}]" if c.get('pill') else ''))
