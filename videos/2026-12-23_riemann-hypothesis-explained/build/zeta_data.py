"""Real data for the pictures (nothing here is drawn by hand):
  zeros.npy        imaginary parts of the first 200 non-trivial zeros (mpmath.zetazero)
  zgrid.npz        |zeta(sigma + i t)| on a grid, by Euler-Maclaurin summation in NumPy, checked against mpmath
  explicit.npz     Riemann's explicit formula for the prime-counting function with the first K pairs of zeros
Run: python3 zeta_data.py   (writes to /tmp/em_work/data and a small summary to ../zeta_data_check.txt)"""
import os, sys, math, json
import numpy as np
import mpmath as mp
from multiprocessing import Pool
OUT = '/tmp/em_work/data'; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
log = []

# ---------------------------------------------------------------- zeros
def zero(n):
    mp.mp.dps = 20; return float(mp.zetazero(n).imag)

# ---------------------------------------------------------------- |zeta| on a grid (Euler-Maclaurin)
B2K = [1 / 6, -1 / 30, 1 / 42, -1 / 30, 5 / 66, -691 / 2730, 7 / 6, -3617 / 510, 43867 / 798, -174611 / 330]
def zeta_em(s, N=80, M=10):
    """Euler-Maclaurin: zeta(s) = sum_{n<N} n^-s + N^(1-s)/(s-1) + N^-s/2 + sum_k B_2k/(2k)! s(s+1)..(s+2k-2) N^(-s-2k+1)."""
    s = np.asarray(s, np.complex128); z = np.zeros_like(s)
    for n in range(1, N): z += np.exp(-s * math.log(n))
    lnN = math.log(N); z += np.exp((1 - s) * lnN) / (s - 1) + 0.5 * np.exp(-s * lnN)
    term = s.copy(); fact = 2.0                      # s(s+1)...(s+2k-2) and (2k)!
    for k in range(1, M + 1):
        z += B2K[k - 1] / fact * term * np.exp((-s - 2 * k + 1) * lnN)
        term = term * (s + 2 * k - 1) * (s + 2 * k); fact *= (2 * k + 1) * (2 * k + 2)
    return z

# ---------------------------------------------------------------- explicit formula
MU = {1: 1, 2: -1, 3: -1, 5: -1, 6: 1, 7: -1, 10: 1, 11: -1, 13: -1, 14: 1, 15: 1, 17: -1, 19: -1, 21: 1, 22: 1, 23: -1}
def R_real(x):
    mp.mp.dps = 20; lx = mp.log(x)
    return float(sum(MU[n] / n * mp.li(mp.e ** (lx / n)) for n in MU if x ** (1.0 / n) > 1.0001))
def R_zero_row(args):
    """-2 Re R(x^rho) for one zero rho = 1/2 + i g, over all x."""
    g, xs = args; mp.mp.dps = 20; rho = mp.mpc(0.5, g); out = []
    for x in xs:
        lx = mp.log(x); tot = mp.mpc(0)
        for n in MU:
            if n > 7: break
            tot += MU[n] / n * mp.ei(rho * lx / n)
        out.append(float(-2 * tot.real))
    return out

if __name__ == '__main__':
    with Pool(4) as pool:
        zeros = np.array(pool.map(zero, range(1, 201)))
    np.save(f'{OUT}/zeros.npy', zeros)
    log.append('first 12 zeros (imaginary parts): ' + ', '.join(f'{z:.6f}' for z in zeros[:12]))
    log.append(f'zero 100: {zeros[99]:.6f}   zero 200: {zeros[199]:.6f}')

    sig = np.linspace(-4.0, 5.0, 361); t = np.linspace(-1.0, 60.0, 2441)
    S, T = np.meshgrid(sig, t, indexing='xy'); Z = zeta_em(S + 1j * T)
    np.savez_compressed(f'{OUT}/zgrid.npz', sig=sig, t=t, absz=np.abs(Z).astype(np.float32), re=Z.real.astype(np.float32), im=Z.imag.astype(np.float32))
    rng = np.random.default_rng(1); worst = 0.0
    for _ in range(300):
        s = complex(rng.uniform(-4, 5), rng.uniform(-1, 60))
        if abs(s - 1) < 0.05: continue
        mp.mp.dps = 25; ref = complex(mp.zeta(s)); got = complex(zeta_em(np.array([s]))[0]); worst = max(worst, abs(got - ref) / max(1e-9, abs(ref), 1e-3))
    log.append(f'|zeta| grid {Z.shape}: Euler-Maclaurin vs mpmath.zeta at 300 random points, worst relative difference {worst:.2e}')
    log.append('|zeta| at the first 6 zeros (grid formula): ' + ', '.join(f'{abs(zeta_em(np.array([0.5 + 1j * z]))[0]):.1e}' for z in zeros[:6]))
    log.append('zeros on the grid line sigma = 1/2 below t = 60: ' + str(int((zeros < 60).sum())))

    xs = np.linspace(2.0, 100.0, 1961); K = 200
    with Pool(4) as pool:
        base = np.array(pool.map(R_real, xs))
        rows = np.array(pool.map(R_zero_row, [(float(g), [float(x) for x in xs]) for g in zeros[:K]]))
    corr = -1 / np.log(xs) + np.arctan(np.pi / np.log(xs)) / np.pi                 # the small trivial-zero term
    primes = [p for p in range(2, 101) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
    stair = np.array([sum(1 for p in primes if p <= x) for x in xs], float)
    np.savez_compressed(f'{OUT}/explicit.npz', xs=xs, base=base, rows=rows.astype(np.float32), corr=corr, stair=stair, zeros=zeros[:K])
    mid = np.array([abs(x - round(x)) > 0.3 or round(x) not in primes for x in xs])     # away from the jumps
    for k in (0, 1, 3, 10, 30, 100, 200):
        approx = base + corr + rows[:k].sum(0)
        log.append(f'explicit formula with {k:3d} pairs of zeros: mean |error| vs the true prime staircase (away from jumps) = {np.abs(approx - stair)[mid].mean():.3f}')
    log.append(f'R(100) = {base[-1]:.3f}  (true pi(100) = 25);  R(50) = {base[np.argmin(abs(xs - 50))]:.3f} (true 15)')
    open(os.path.join(HERE, '..', 'zeta_data_check.txt'), 'w').write('\n'.join(log) + '\n'); print('\n'.join(log))
