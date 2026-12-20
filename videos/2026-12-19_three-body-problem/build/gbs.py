"""Independent high-precision integrator: Gragg-Bulirsch-Stoer extrapolation in 80-bit extended precision (np.longdouble, eps ~1e-19).
Used for the reference trajectory of the Pythagorean problem (float64 runs lose accuracy after t ~ 45 because chaos amplifies round-off)."""
import numpy as np
LD = np.longdouble
NSEQ = [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]

def acc(m, r):
    a = np.zeros_like(r); n = len(m)
    for i in range(n):
        for j in range(i + 1, n):
            d = r[j] - r[i]; d2 = d[0] * d[0] + d[1] * d[1]; inv = 1 / (d2 * np.sqrt(d2))
            a[i] += m[j] * inv * d; a[j] -= m[i] * inv * d
    return a

def f(m, y):
    n = len(m); r = y[:2 * n].reshape(n, 2); out = np.empty_like(y); out[:2 * n] = y[2 * n:]; out[2 * n:] = acc(m, r).ravel(); return out

def midpoint(m, y, H, n):
    h = H / n; z0 = y; z1 = y + h * f(m, y)
    for _ in range(n - 1):
        z0, z1 = z1, z0 + 2 * h * f(m, z1)
    return (z0 + z1 + h * f(m, z1)) / 2

def gbs(m, y0, t_end, tol=1e-17, h0=1e-3, t_out=None, hmax=0.05):
    """Integrate to t_end; return y at each time in t_out (each output time is hit exactly by a step)."""
    m = np.asarray(m, LD); y = np.asarray(y0, LD).copy(); t = LD(0); h = LD(h0); tol = LD(tol)
    outs = []; k_out = 0; t_out = [] if t_out is None else [LD(x) for x in t_out]
    nsteps = 0; nrej = 0
    while k_out < len(t_out) and t_out[k_out] <= 0: outs.append(y.copy()); k_out += 1
    while t < t_end:
        target = t_out[k_out] if k_out < len(t_out) else LD(t_end)
        H = min(h, target - t, LD(hmax)); hit = (H == target - t); natural = (H == h) or (H == LD(hmax))
        nrej_here = 0
        while True:
            T = []; ok = False
            for k, n in enumerate(NSEQ):
                row = [midpoint(m, y, H, n)]
                for j in range(1, k + 1):
                    fac = (LD(NSEQ[k]) / NSEQ[k - j]) ** 2
                    row.append(row[j - 1] + (row[j - 1] - T[k - 1][j - 1]) / (fac - 1))
                T.append(row)
                if k >= 3:
                    err = np.max(np.abs(row[k] - row[k - 1]) / (1 + np.abs(row[k])))
                    if err < tol: ok = True; break
            if ok: break
            H = H / 2; hit = False; nrej += 1; nrej_here += 1
        y = T[k][k]; t = t + H; nsteps += 1
        if hit and k_out < len(t_out):
            outs.append(y.copy()); k_out += 1; t = target
        # step control: aim to converge at column 6-7. A step that was only cut short to land on an output time does not shrink h.
        if natural or H < h * LD(0.999) and k >= 8 or nrej_here:
            if k <= 5: h = H * LD(1.5)
            elif k >= 8: h = H * LD(0.7)
            else: h = H
    return np.array(outs), nsteps, nrej
