"""Read-only access to the simulation arrays (see simrun.py) + helpers shared by the render, the compositor and the sound."""
import numpy as np, os, json
from tl import *
M_PY = np.array([3.0, 4.0, 5.0])
_c = {}
def arr(name, mmap=False):
    if name not in _c: _c[name] = np.load(f'{SIM}/{name}.npy', mmap_mode='r' if mmap else None)
    return _c[name]

def interp_rows(t_arr_dt, data, t):
    """linear interpolation in a uniformly sampled array (first axis = time, step t_arr_dt)"""
    x = t / t_arr_dt; i = int(np.floor(x)); i = max(0, min(i, len(data) - 2)); u = x - i
    return data[i] * (1 - u) + data[i + 1] * u

def py_pos(t): return interp_rows(0.0005, arr('py_r'), min(max(t, 0.0), 72.0))
def tb_pos(t): return interp_rows(0.001, arr('tb_r'), t)
def f8_wrap(t):
    P = f8_info()['P']; return P + ((t - P) % P)
def f8_pos(t): return interp_rows(0.001, arr('f8_r'), f8_wrap(t))

def window(dt, data, t0, t1, body):
    """samples of one body's path between simulation times t0 and t1 (inclusive, end points interpolated): (n,2) and times (n,)"""
    i0 = int(np.ceil(t0 / dt - 1e-9)); i1 = int(np.floor(t1 / dt + 1e-9))
    ts = np.arange(i0, i1 + 1) * dt; pts = np.asarray(data[i0:i1 + 1, body])
    if len(ts) == 0 or ts[0] > t0 + 1e-12: pts = np.vstack([interp_rows(dt, data, t0)[body][None], pts]); ts = np.concatenate([[t0], ts])
    if ts[-1] < t1 - 1e-12: pts = np.vstack([pts, interp_rows(dt, data, t1)[body][None]]); ts = np.concatenate([ts, [t1]])
    return pts, ts

def resample(pts, ts, n):
    """n points evenly spaced in arc length along the polyline (keeps both ends); returns points and their times"""
    if len(pts) < 2: return np.repeat(pts[:1], n, 0), np.repeat(ts[:1], n)
    seg = np.linalg.norm(np.diff(pts, axis=0), axis=1); s = np.concatenate([[0], np.cumsum(seg)])
    if s[-1] < 1e-9: return np.repeat(pts[-1:], n, 0), np.repeat(ts[-1:], n)
    q = np.linspace(0, s[-1], n)
    return np.stack([np.interp(q, s, pts[:, 0]), np.interp(q, s, pts[:, 1])], 1), np.interp(q, s, ts)

def trail(sc, body, t, n):
    """(n,2) points and (n,) ages (simulation time since the star was there) of a star's trail at simulation time t"""
    if sc == 'two':
        P = tb_info()['P']; t0 = max(0.0, t - 1.0 * P); pts, ts = window(0.001, arr('tb_r'), t0, t, body); mem = 1.0 * P
    elif sc == 'f8':
        P = f8_info()['P']; tw = f8_wrap(t); mem = P / 3.0; pts, ts = window(0.001, arr('f8_r'), tw - mem, tw, body); t = tw
    else:
        mem = TAU; t0 = max(0.0, t - mem); pts, ts = window(0.0005, arr('py_r'), t0, t, body)
    p, tt = resample(pts, ts, n); return p, t - tt, mem

def ens_state(t, idx=None):
    """positions of the copies at simulation time t: (N,3,2) float64 (reference + deviation)"""
    ref = arr('ens_ref'); dev = arr('ens_dev', mmap=True)
    x = min(max(t, 0.0), 66.0) / 0.01; i = int(np.floor(x)); i = min(i, len(ref) - 2); u = x - i
    r = ref[i] * (1 - u) + ref[i + 1] * u
    d = dev[:, i] if idx is None else dev[idx, i]; d2 = dev[:, i + 1] if idx is None else dev[idx, i + 1]
    return r[None] + (np.asarray(d, np.float64) * (1 - u) + np.asarray(d2, np.float64) * u)

def ens_gap(t):
    """biggest distance between any two copies of the same star (simulation length units) at time t; table made by ens_stats.py"""
    g = arr('ens_gap_pair'); x = min(max(t, 0.0), 66.0) / 0.02; i = min(int(np.floor(x)), len(g) - 2); u = x - i
    return float(np.exp(np.log(g[i]) * (1 - u) + np.log(g[i + 1]) * u))
