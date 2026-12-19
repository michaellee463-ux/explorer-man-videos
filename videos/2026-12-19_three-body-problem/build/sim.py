"""Three-body simulations for the Short (pure Newtonian gravity, point masses, no softening, G = 1 "N-body units").
Everything shown in the video comes from the arrays this file writes to /tmp/em3b/sim/.
  python3 sim.py explore     -> prints diagnostics for the Pythagorean (Burrau) problem
Functions are imported by simrun.py (final arrays) and compute.py (checks)."""
import numpy as np, sys, os, json, time
from scipy.integrate import solve_ivp

def rhs_factory(m):
    m = np.asarray(m, float); n = len(m)
    def rhs(t, y):
        r = y[:2 * n].reshape(n, 2); v = y[2 * n:]
        a = np.zeros((n, 2))
        for i in range(n):
            for j in range(i + 1, n):
                d = r[j] - r[i]; d2 = d[0] * d[0] + d[1] * d[1]; inv = 1.0 / (d2 * np.sqrt(d2))
                a[i] += m[j] * inv * d; a[j] -= m[i] * inv * d
        return np.concatenate([v, a.ravel()])
    return rhs

def energy(m, y):
    m = np.asarray(m, float); n = len(m); r = y[:2 * n].reshape(n, 2); v = y[2 * n:].reshape(n, 2)
    K = 0.5 * np.sum(m * np.sum(v * v, 1)); U = 0.0
    for i in range(n):
        for j in range(i + 1, n): U -= m[i] * m[j] / np.linalg.norm(r[i] - r[j])
    return K + U

def angmom(m, y):
    m = np.asarray(m, float); n = len(m); r = y[:2 * n].reshape(n, 2); v = y[2 * n:].reshape(n, 2)
    return float(np.sum(m * (r[:, 0] * v[:, 1] - r[:, 1] * v[:, 0])))

def integrate(m, y0, t_end, rtol=1e-13, atol=1e-13, t_eval=None, dense=False, method='DOP853'):
    return solve_ivp(rhs_factory(m), (0.0, t_end), np.asarray(y0, float), method=method, rtol=rtol, atol=atol, t_eval=t_eval, dense_output=dense)

# ---- Pythagorean (Burrau) problem: masses 3, 4, 5 at rest at the corners of a 3-4-5 right triangle,
#      each mass opposite the side of the same length (Szebehely & Peters 1967), centre of mass at the origin.
M_PY = np.array([3.0, 4.0, 5.0])
R_PY = np.array([[1.0, 3.0], [-2.0, -1.0], [1.0, -1.0]])
def py_y0(dr=None):
    r = R_PY.copy()
    if dr is not None: r = r + dr
    return np.concatenate([r.ravel(), np.zeros(6)])

# ---- Figure-eight (Moore 1993; Chenciner & Montgomery 2000), initial conditions from R. Montgomery's page (after C. Simo)
M_F8 = np.array([1.0, 1.0, 1.0])
def f8_y0():
    x1 = np.array([-0.97000436, 0.24308753]); v3 = np.array([0.93240737, 0.86473146])
    r = np.array([x1, -x1, [0.0, 0.0]]); v = np.array([-v3 / 2, -v3 / 2, v3])
    return np.concatenate([r.ravel(), v.ravel()])

if __name__ == '__main__' and sys.argv[1] == 'explore':
    T = 80.0
    # side lengths check: |r1-r2| etc.
    d = lambda a, b: np.linalg.norm(R_PY[a] - R_PY[b])
    print('sides: d23 (opposite m1=3) =', d(1, 2), ' d13 (opposite m2=4) =', d(0, 2), ' d12 (opposite m3=5) =', d(0, 1))
    print('centre of mass:', (M_PY[:, None] * R_PY).sum(0) / M_PY.sum())
    te = np.linspace(0, T, 80001)
    sols = {}
    for tol in (1e-10, 1e-12, 1e-13, 3e-14):
        t0 = time.time(); s = integrate(M_PY, py_y0(), T, rtol=tol, atol=tol, t_eval=te); sols[tol] = s
        E0 = energy(M_PY, s.y[:, 0]); E1 = energy(M_PY, s.y[:, -1])
        print(f'tol {tol:g}: nfev {s.nfev}, {time.time()-t0:.1f}s, E0 {E0:.12f}, dE/E {abs((E1-E0)/E0):.2e}, L {angmom(M_PY, s.y[:, -1]):.2e}')
    ref = sols[3e-14]
    for tol in (1e-10, 1e-12, 1e-13):
        diff = np.abs(sols[tol].y[:6] - ref.y[:6]).max(0)
        for tt in (10, 20, 30, 40, 50, 60, 70, 80):
            k = np.searchsorted(te, tt); print(f'  tol {tol:g} vs 3e-14: max pos diff up to t={tt}: {diff[:k+1].max():.2e}')
    r = ref.y[:6].T.reshape(-1, 3, 2)
    pairs = [(0, 1), (0, 2), (1, 2)]
    for (a, b) in pairs:
        dd = np.linalg.norm(r[:, a] - r[:, b], axis=1); k = dd.argmin()
        print(f'pair m{int(M_PY[a])}-m{int(M_PY[b])}: min distance {dd.min():.5f} at t={te[k]:.3f}')
        # local minima below 0.5
        loc = [i for i in range(1, len(dd) - 1) if dd[i] < dd[i - 1] and dd[i] <= dd[i + 1] and dd[i] < 0.6]
        print('   close passes (t, d):', [(round(te[i], 2), round(dd[i], 4)) for i in loc][:60])
    R = np.linalg.norm(r, axis=2)
    for tt in (0, 10, 20, 30, 40, 50, 55, 60, 65, 70, 80):
        k = np.searchsorted(te, tt); print(f't={tt}: |r| of m3,m4,m5 = {R[k].round(3)}')
    np.save('/tmp/em3b/py_ref.npy', ref.y); np.save('/tmp/em3b/py_te.npy', te)
