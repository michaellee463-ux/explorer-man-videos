"""Final simulation arrays for the video (all in /tmp/em3b/sim/):
  python3 simrun.py ens    1,000 copies of the Pythagorean problem; copy 0 is exact, copies 1..999 have the lightest star's start
                           moved by a random offset inside a disc of radius DELTA = 1e-6 length units. 80-bit GBS, tol 1e-17.
                           -> ens_ref.npy (T,3,2) float64, ens_dev.npy (N,T,3,2) float32 = copy minus reference, ens_t.npy, ens_dr.npy
  python3 simrun.py single reference run (tol 1e-17) sampled every 0.0005 -> py_t.npy, py_r.npy (T,3,2), py_v.npy
  python3 simrun.py other  two-body ellipse + figure-eight -> tb_*.npy, f8_*.npy"""
import numpy as np, sys, os, time, json
from sim import *
from gbs import gbs, LD
OUT = '/tmp/em3b/sim'; os.makedirs(OUT, exist_ok=True)
N_COPIES = 1000; DELTA = 1e-6; T_ENS = 66.0; DT_ENS = 0.01; SEED = 20261219
T_OUT = np.round(np.arange(0, T_ENS + 1e-9, DT_ENS), 6)

def offsets():
    rng = np.random.default_rng(SEED); ang = rng.uniform(0, 2 * np.pi, N_COPIES); rad = DELTA * np.sqrt(rng.uniform(0, 1, N_COPIES))
    dr = np.stack([rad * np.cos(ang), rad * np.sin(ang)], 1); dr[0] = 0.0; return dr

_REF = None
def one(i):
    dr = np.zeros((3, 2)); dr[0] = offsets()[i]
    Y, ns, nr = gbs(M_PY, py_y0(dr), T_ENS, tol=1e-17, t_out=T_OUT)
    return i, Y[:, :6]

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'ens':
        from multiprocessing import Pool
        t0 = time.time(); _, ref = one(0); print('ref done', time.time() - t0, flush=True)
        np.save(f'{OUT}/ens_ref.npy', ref.astype(float).reshape(-1, 3, 2)); np.save(f'{OUT}/ens_t.npy', T_OUT); np.save(f'{OUT}/ens_dr.npy', offsets())
        dev = np.zeros((N_COPIES, len(T_OUT), 3, 2), np.float32)
        with Pool(4) as p:
            for k, (i, Y) in enumerate(p.imap_unordered(one, range(1, N_COPIES), chunksize=4)):
                dev[i] = (Y - ref).astype(float).reshape(-1, 3, 2)
                if k % 50 == 0: print(k, 'copies', round(time.time() - t0), 's', flush=True)
        np.save(f'{OUT}/ens_dev.npy', dev); print('ENS DONE', round(time.time() - t0), 's', flush=True)
    elif mode == 'single':
        t = np.round(np.arange(0, 72.0 + 1e-9, 0.0005), 7); t0 = time.time()
        Y, ns, nr = gbs(M_PY, py_y0(), 72.0, tol=1e-17, t_out=t); print('single', ns, nr, time.time() - t0)
        np.save(f'{OUT}/py_t.npy', t); np.save(f'{OUT}/py_r.npy', Y[:, :6].astype(float).reshape(-1, 3, 2)); np.save(f'{OUT}/py_v.npy', Y[:, 6:].astype(float).reshape(-1, 3, 2))
    elif mode == 'other':
        # two-body: masses 4 and 5, exact Kepler ellipse (Newton's closed-form solution), relative orbit a = 2.4, e = 0.55
        a, e, M = 2.4, 0.55, 9.0; P = 2 * np.pi * np.sqrt(a ** 3 / M); t = np.arange(0, 3 * P, 0.001)
        Mn = 2 * np.pi * t / P + np.pi; E = Mn.copy()                      # mean anomaly, starts at apoapsis
        for _ in range(60): E = E - (E - e * np.sin(E) - Mn) / (1 - e * np.cos(E))
        x = a * (np.cos(E) - e); y = a * np.sqrt(1 - e * e) * np.sin(E); rel = np.stack([x, y], 1)
        r = np.zeros((len(t), 3, 2)); r[:, 1] = -(5.0 / 9.0) * rel; r[:, 2] = (4.0 / 9.0) * rel; r[:, 0] = np.nan
        np.save(f'{OUT}/tb_t.npy', t); np.save(f'{OUT}/tb_r.npy', r); json.dump({'a': a, 'e': e, 'P': P}, open(f'{OUT}/tb.json', 'w')); print('two-body P', P)
        # figure-eight: 3 equal masses, DOP853 rtol 1e-13, three periods
        from scipy.optimize import minimize_scalar
        s8 = integrate(M_F8, f8_y0(), 20.0, rtol=1e-13, atol=1e-13, dense=True); y0 = f8_y0()
        res = minimize_scalar(lambda tt: np.linalg.norm(s8.sol(tt) - y0), bounds=(6.2, 6.45), method='bounded', options={'xatol': 1e-12})
        t8 = np.arange(0, 3 * res.x, 0.001); Y8 = s8.sol(t8)
        np.save(f'{OUT}/f8_t.npy', t8); np.save(f'{OUT}/f8_r.npy', Y8[:6].T.reshape(-1, 3, 2)); json.dump({'P': float(res.x), 'ret_err': float(res.fun)}, open(f'{OUT}/f8.json', 'w')); print('figure-eight P', res.x, res.fun)
