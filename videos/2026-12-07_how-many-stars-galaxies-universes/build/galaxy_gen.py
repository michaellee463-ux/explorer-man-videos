"""Star-particle models for the Blender shots (NumPy). Units: 1.0 = the disk radius (~50,000 light-years for the Milky Way).
Illustrations only: positions are drawn from simple density laws (exponential disk + logarithmic spiral arms + bar/bulge)."""
import numpy as np

def _noise1(g, x, n_oct=4, base=3.0):
    """smooth 1-D value noise in [0,1] built from random sinusoids (deterministic for a given generator state)"""
    out = np.zeros_like(x); amp = 1.0; tot = 0.0
    for o in range(n_oct):
        f = base * 2 ** o; ph = g.uniform(0, 2 * np.pi); out += amp * np.sin(f * x + ph); tot += amp; amp *= 0.6
    return 0.5 + 0.5 * out / tot

def spiral(n_disk=700_000, n_bulge=220_000, arms=4, major=(0, 2), pitch_deg=14.5, bar_len=0.17, bar_angle=np.radians(-28),
           hz=0.012, seed=1, hii=3500, arm_frac=0.70, arm_width=0.085, r_scale=0.30, bulge_r=0.055, twist=0.0, spurs=7):
    """-> pos (N,3), col (N,3 HDR), rad (N,), plus dust pos (M,3), dust rad (M,)"""
    g = np.random.default_rng(seed)
    r = g.exponential(r_scale, n_disk * 3); r = r[(r > 0.05)]
    r = r[g.random(len(r)) < 1.0 / (1.0 + np.exp((r - 0.93) / 0.045))][:n_disk]; n = len(r)      # soft outer edge
    k = 1.0 / np.tan(np.radians(pitch_deg))
    w = np.ones(arms); w[list(major)] = 2.0; w = w / w.sum()
    arm = g.choice(arms, n, p=w)
    on = g.random(n) < arm_frac
    r0 = 0.16; lr = np.log(np.maximum(r, 0.03) / r0)
    wob = np.zeros(n); dens = np.ones(n)
    for a_ in range(arms):                           # each arm wobbles and clumps a little differently
        m = arm == a_
        wob[m] = 0.22 * (_noise1(g, lr[m], 3, 2.2) - 0.5); dens[m] = 0.35 + 0.65 * _noise1(g, lr[m], 4, 4.0)
    th_arm = arm * 2 * np.pi / arms + k * lr + twist + wob
    sig = arm_width / np.maximum(r, 0.14)
    d = g.normal(0, 1, n) * np.where(g.random(n) < 0.5, 0.6, 1.25)
    keep_arm = g.random(n) < dens
    on = on & keep_arm
    th = np.where(on, th_arm + d * sig, g.uniform(0, 2 * np.pi, n))
    # short spurs between the arms (like the Orion Spur)
    ns = int(n * 0.06); si = g.choice(n, ns, replace=False); sp = g.integers(0, spurs, ns)
    sp_r0 = g.uniform(0.3, 0.8, spurs); sp_th0 = g.uniform(0, 2 * np.pi, spurs); sp_len = g.uniform(0.08, 0.2, spurs)
    rs = sp_r0[sp] + g.uniform(0, 1, ns) * sp_len[sp]
    r[si] = rs; th[si] = sp_th0[sp] + 1.9 * k * np.log(rs / sp_r0[sp]) * 0.5 + g.normal(0, 0.035, ns) / np.maximum(rs, 0.2); on[si] = True; d[si] = g.normal(0, 0.5, ns)
    x, y = r * np.cos(th), r * np.sin(th)
    z = g.laplace(0, hz, n) * (0.6 + 0.8 * r)
    young = on & (np.abs(d) < 0.75) & (g.random(n) < 0.6)
    col = np.where(young[:, None], np.array([0.30, 0.52, 1.0]) * g.uniform(0.9, 2.2, (n, 1)),
                   np.array([1.0, 0.74, 0.46]) * g.uniform(0.25, 0.8, (n, 1)))
    col *= (0.6 + 0.8 * np.exp(-r / 0.45))[:, None]
    rad = g.uniform(0.0010, 0.0019, n) * np.where(young, 1.2, 1.0)
    nb = n_bulge; bx = g.normal(0, bar_len * 0.55, nb); by = g.normal(0, bar_len * 0.2, nb); bz = g.normal(0, bulge_r * 0.55, nb)
    half = nb // 2
    bx[:half] = g.normal(0, bulge_r, half); by[:half] = g.normal(0, bulge_r * 0.85, half); bz[:half] = g.normal(0, bulge_r * 0.6, half)
    ca, sa = np.cos(bar_angle), np.sin(bar_angle)
    bxr, byr = bx * ca - by * sa, bx * sa + by * ca
    rb = np.sqrt(bx ** 2 + by ** 2 + bz ** 2)
    bcol = np.array([1.0, 0.70, 0.36]) * (g.uniform(0.5, 1.0, (nb, 1)) * (1.0 + 2.2 * np.exp(-rb / 0.035))[:, None])
    brad = g.uniform(0.0011, 0.002, nb)
    rh = g.uniform(0.18, 0.92, hii); ah = g.choice(arms, hii, p=w)
    thh = ah * 2 * np.pi / arms + k * np.log(rh / r0) + twist + g.normal(0, 0.02, hii) / np.maximum(rh, 0.15)
    hpos = np.stack([rh * np.cos(thh), rh * np.sin(thh), g.normal(0, hz * 0.4, hii)], 1)
    hcol = np.array([1.0, 0.22, 0.42]) * g.uniform(1.5, 3.5, (hii, 1)); hrad = g.uniform(0.0020, 0.0038, hii)
    pos = np.concatenate([np.stack([x, y, z], 1), np.stack([bxr, byr, bz], 1), hpos]).astype(np.float32)
    colr = np.concatenate([col, bcol, hcol]).astype(np.float32); radr = np.concatenate([rad, brad, hrad]).astype(np.float32)
    nd = int(n_disk * 0.22); rd = g.exponential(r_scale * 1.0, nd * 3); rd = rd[(rd > 0.1) & (rd < 0.95)][:nd]; nd = len(rd)
    ad = g.choice(arms, nd, p=w)
    thd = ad * 2 * np.pi / arms + k * np.log(rd / r0) + twist - (0.075 + np.abs(g.normal(0, 0.03, nd))) / np.maximum(rd, 0.14)
    dpos = np.stack([rd * np.cos(thd), rd * np.sin(thd), np.abs(g.normal(0, hz * 0.3, nd))], 1).astype(np.float32)
    drad = g.uniform(0.004, 0.009, nd).astype(np.float32)
    return pos, colr, radr, dpos, drad

def elliptical(n=120_000, a=0.35, q=0.7, seed=2):
    g = np.random.default_rng(seed)
    rr = g.exponential(a * 0.35, n); u = g.normal(0, 1, (n, 3)); u /= np.linalg.norm(u, axis=1)[:, None]
    pos = (u * rr[:, None]) * np.array([1, q, q * 0.9]); col = np.array([1.0, 0.82, 0.58]) * (g.uniform(0.5, 1.2, (n, 1)) * (1 + 3 * np.exp(-rr / 0.03))[:, None])
    return pos.astype(np.float32), col.astype(np.float32), g.uniform(0.0014, 0.0026, n).astype(np.float32)

def irregular(n=90_000, seed=3):
    g = np.random.default_rng(seed); c = g.normal(0, 0.22, (9, 3)) * np.array([1, 0.7, 0.15]); idx = g.integers(0, 9, n)
    pos = c[idx] + g.normal(0, 1, (n, 3)) * (g.uniform(0.04, 0.14, 9)[idx])[:, None] * np.array([1, 1, 0.4])
    young = g.random(n) < 0.6
    col = np.where(young[:, None], np.array([0.6, 0.75, 1.0]) * g.uniform(0.8, 2.4, (n, 1)), np.array([1.0, 0.85, 0.7]) * g.uniform(0.4, 1.0, (n, 1)))
    return pos.astype(np.float32), col.astype(np.float32), g.uniform(0.0014, 0.0026, n).astype(np.float32)

def cosmic_web(n_nodes=260, radius=1.0, seed=7, pts_per_fil=170, cluster_pts=120):
    """A 'cosmic web' cloud inside a sphere: clusters at nodes joined by filaments (illustration)."""
    g = np.random.default_rng(seed)
    u = g.normal(0, 1, (n_nodes, 3)); u /= np.linalg.norm(u, axis=1)[:, None]
    nodes = u * (g.random(n_nodes) ** (1 / 3))[:, None] * radius * 0.97
    d = np.linalg.norm(nodes[:, None] - nodes[None], axis=2) + np.eye(n_nodes) * 9
    P = []; C = []
    for i in range(n_nodes):
        for j in np.argsort(d[i])[:3]:
            if j < i and i in np.argsort(d[j])[:3]: continue
            t = g.random(pts_per_fil)[:, None]; seg = nodes[i] * (1 - t) + nodes[j] * t
            seg = seg + g.normal(0, 0.012 * radius, seg.shape) + np.sin(t * np.pi) * g.normal(0, 0.03 * radius, 3)
            P.append(seg); C.append(np.tile(np.array([0.55, 0.62, 1.0]) * g.uniform(0.5, 1.1), (len(seg), 1)))
        cl = nodes[i] + g.normal(0, 0.022 * radius, (cluster_pts, 3)); P.append(cl)
        C.append(np.tile(np.array([1.0, 0.85, 0.6]) * g.uniform(0.9, 1.9), (cluster_pts, 1)))
    P = np.concatenate(P); C = np.concatenate(C)
    keep = np.linalg.norm(P, axis=1) <= radius * 0.985
    P, C = P[keep], C[keep]
    return P.astype(np.float32), C.astype(np.float32), g.uniform(0.004, 0.008, len(P)).astype(np.float32) * radius
