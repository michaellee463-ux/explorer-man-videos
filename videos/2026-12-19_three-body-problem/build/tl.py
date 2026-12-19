"""Timeline shared by the Blender render (bl_render.py), the compositor (comp.py) and the sound (audio.py).
Video time tau (seconds) -> scene, simulation time, camera. All simulation data comes from /tmp/em3b/sim (see simrun.py)."""
import numpy as np, json, os, math
FPS = 30; W, H = 1080, 1920
TOTAL = 66.5; NF = int(round(TOTAL * FPS))
SIM = '/tmp/em3b/sim'
RATE = 1.25                    # simulation time units per video second in the single-run scenes
T_HOOK = 28.0                  # simulation time at frame 0 (and at the last frame: the loop point)
TAU = 7.0                      # trail memory (simulation time units) in the single-run scenes
# scene boundaries (video seconds)
B_HOOK, B_TWO, B_REST, B_F8, B_ENS, B_OUT = 0.0, 3.4, 8.0, 27.5, 37.0, 62.5
REST_HOLD = 0.7                # the three stars stay at rest for this long before the run starts
T_NUDGE, T_FF = 39.4, 43.4      # the nudge card starts / fast-forward starts
ENS_KEYS = [(37.0, 0.0), (T_FF, 0.0), (47.5, 40.0), (52.0, 56.0), (62.5, 66.0)]   # (video s, sim t) piecewise linear
F8_RATE = 1.75; TB_RATE = None

def scene(tau):
    if tau < B_TWO: return 'hook'
    if tau < B_REST: return 'two'
    if tau < B_F8: return 'rest'
    if tau < B_ENS: return 'f8'
    if tau < B_OUT: return 'ens'
    return 'out'

def ens_simt(tau):
    xs = [k[0] for k in ENS_KEYS]; ys = [k[1] for k in ENS_KEYS]; return float(np.interp(tau, xs, ys))
def ens_rate(tau):
    for (a, ta), (b, tb) in zip(ENS_KEYS[:-1], ENS_KEYS[1:]):
        if a <= tau < b: return (tb - ta) / (b - a)
    return (ENS_KEYS[-1][1] - ENS_KEYS[-2][1]) / (ENS_KEYS[-1][0] - ENS_KEYS[-2][0])

_tb = None
def tb_info():
    global _tb
    if _tb is None: _tb = json.load(open(f'{SIM}/tb.json'))
    return _tb
_f8 = None
def f8_info():
    global _f8
    if _f8 is None: _f8 = json.load(open(f'{SIM}/f8.json'))
    return _f8

def simt(tau):
    """simulation time shown at video time tau (per scene)"""
    sc = scene(tau)
    if sc == 'hook': return T_HOOK + RATE * tau
    if sc == 'out': return T_HOOK - RATE * (TOTAL - tau)
    if sc == 'rest': return max(0.0, RATE * (tau - B_REST - REST_HOLD))
    if sc == 'two': return 1.75 * tb_info()['P'] / (B_REST - B_TWO) * (tau - B_TWO)           # 1.75 orbits in the scene
    if sc == 'f8': return f8_info()['P'] + F8_RATE * (tau - B_F8)                              # one period of pre-roll
    return ens_simt(tau)

def ease(x): x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)
def ramp(t, a, b): return min(max((t - a) / (b - a), 0.0), 1.0)
def eramp(t, a, b): return ease(ramp(t, a, b))
def lerp(a, b, u): return a + (b - a) * u

# camera: perspective, lens 50 mm on a 36 mm tall sensor (vertical fit). Half-width seen at distance D is 0.2025 * D.
HW = 18.0 / 50.0 * W / H
def cam(tau):
    """camera for video time tau: azimuth / elevation (deg) of the camera round the look-at target on the orbit plane, fit = half-width
    seen at the target, scale = fit / 3.5. Azimuth -90: the camera stands on the -y side, +x runs to the right, +y away from the viewer."""
    sc = scene(tau)
    if sc in ('hook', 'out'):
        tt = tau if sc == 'hook' else tau - TOTAL
        fit = 3.3; az = -90 + 2.6 * tt; el = 43; tg = (0.25, 0.78)
    elif sc == 'two':
        fit = 2.3; az = -90 + 4.0 * (tau - 5.7); el = 46; tg = (0.21, 0.0)
    elif sc == 'rest':
        fit = 3.3; az = -90 + 0.95 * (tau - 17.75); el = 45; tg = (0.22, 0.78)
    elif sc == 'f8':
        fit = 1.32; az = -90 + 3.0 * (tau - 32.25); el = 56; tg = (0.0, 0.0)
    else:
        u = eramp(tau, 45.0, 49.0); v = eramp(tau, 54.5, 62.5) ** 1.3
        fit = lerp(lerp(3.3, 4.3, u), 9.5, v); tg = (lerp(0.22, 0.0, u), lerp(lerp(0.78, -0.75, u), 0.0, v))
        az = -90 + 0.95 * (tau - 49.75); el = lerp(45, 52, eramp(tau, 53.0, 62.5))
    return dict(az=az, el=el, D=fit / HW, fit=fit, scale=fit / 3.5, tg=tg)

# ---------------------------------------------------------------- on-screen cards
GOLD = (255, 205, 90); WHITE = (255, 255, 255); CYAN = (110, 220, 255); ORANGE = (255, 140, 70); GREY = (200, 208, 226)
CARDS = [
 dict(t0=0.0, t1=3.4, kicker='THE THREE-BODY PROBLEM', lines=[('2 STARS: SOLVED.', WHITE), ('3 STARS: CHAOS.', GOLD)], pill='WAIT FOR THE 1,000 COPIES', pill_t=1.2, nopop=True),
 dict(t0=3.4, t1=8.0, kicker='TWO STARS?', lines=[('SOLVED', WHITE), ('FOR 300+ YEARS', GOLD)], sub="Newton's Principia, 1687: two ellipses, forever", sub_t=1.7, fine='drawn from the exact formula (Kepler ellipses) · masses 4 and 5'),
 dict(t0=8.0, t1=11.4, kicker='NOW', lines=[('ADD ONE', WHITE), ('MORE STAR', GOLD)], sub='3 stars, released from rest', sub_t=0.8),
 dict(t0=11.4, t1=15.2, kicker='JUST GRAVITY:', lines=[('EACH STAR PULLS', WHITE), ('ON THE OTHER TWO', WHITE)]),
 dict(t0=15.2, t1=19.0, kicker='THE THREE-BODY PROBLEM:', lines=[('PREDICT WHERE', WHITE), ('THEY GO', GOLD)]),
 dict(t0=19.0, t1=23.4, kicker='PROVEN BY 1890:', lines=[('NO GENERAL', WHITE), ('FORMULA', GOLD)], fine='no closed-form solution that fits every start · Bruns 1887, Poincaré 1890'),
 dict(t0=23.4, t1=27.5, kicker='1912: AN EXACT INFINITE SERIES…', lines=[('TOO SLOW', WHITE), ('TO EVER USE', GOLD)], fine="Sundman's series: exact for nearly every start, but it converges far too slowly"),
 dict(t0=27.5, t1=30.9, kicker='SOME SPECIAL STARTS GIVE', lines=[('PERFECT', WHITE), ('LOOPS', GOLD)], fine='the figure-eight · found 1993 (Moore) · proven 2000 (Chenciner & Montgomery)'),
 dict(t0=30.9, t1=34.2, kicker='ANNOUNCED DEC 2026:', lines=[('10,059', GOLD), ('NEW ONES', WHITE)], sub='repeating orbits, in 3D', fine='Li & Liao · Science China Physics, Mechanics & Astronomy · preprint Aug 2025'),
 dict(t0=34.2, t1=37.0, kicker='BUT MOST STARTS?', lines=[('CHAOS.', GOLD)], sub='watch 1,000 copies →', sub_t=0.9),
 dict(t0=37.0, t1=39.4, kicker='SAME 3 STARS', lines=[('1,000', GOLD), ('COPIES', WHITE)], sub='all stacked together'),
 dict(t0=39.4, t1=43.4, kicker='EACH COPY: ONE STAR NUDGED BY LESS THAN', lines=[('1 MILLIONTH', GOLD), ("OF THE TRIANGLE'S SIZE", WHITE)]),
 dict(t0=43.4, t1=47.5, kicker='FAST-FORWARD', lines=[('THEY MOVE', WHITE), ('AS ONE…', WHITE)]),
 dict(t0=47.5, t1=52.0, kicker='BUT THE TINY GAPS', lines=[('KEEP', WHITE), ('GROWING', GOLD)]),
 dict(t0=52.0, t1=56.2, kicker='SAME STARS. SAME LAWS.', lines=[('1,000', GOLD), ('DIFFERENT FUTURES', WHITE)], reveal=True),
 dict(t0=56.2, t1=59.6, kicker="THAT'S CHAOS:", lines=[('A TINY NUDGE', WHITE), ('CHANGES EVERYTHING', GOLD)]),
 dict(t0=59.6, t1=62.5, kicker='THE USUAL ENDING:', lines=[('ONE STAR GETS', WHITE), ('THROWN OUT', GOLD)], fine='__EJECT__'),
 dict(t0=62.5, t1=66.5, kicker='ORDER OR CHAOS?', lines=[('COMMENT', WHITE), ('ONE WORD', GOLD)], sub='send this to a sci-fi fan', sub_t=1.5, arrow=True),
]
REVEAL_T = 52.0
FORCE_WIN = (11.4, 15.2)       # force lines between the stars are drawn during this card
def card_at(tau):
    for c in CARDS:
        if c['t0'] <= tau < c['t1']: return c
    return CARDS[-1]

if __name__ == '__main__':
    for c in CARDS:
        words = len((c.get('kicker', '') + ' ' + ' '.join(l[0] for l in c['lines']) + ' ' + c.get('sub', '') + ' ' + c.get('pill', '')).split())
        d = c['t1'] - c['t0']; print(f"{c['t0']:5.1f}-{c['t1']:5.1f}  {d:4.1f}s  {words:2d} words  {words/d:4.1f} w/s  | {c.get('kicker','')} / {' '.join(l[0] for l in c['lines'])} / {c.get('sub','')}")
    for tau in (0, 3.39, 3.4, 7.99, 8.0, 8.7, 27.49, 27.5, 36.99, 37, 43, 47.5, 52, 62.49, 62.5, 66.49): print(tau, scene(tau), round(simt(tau), 3), cam(tau))

# ---------------------------------------------------------------- the camera as plain maths (same as the Blender camera; checked against it in qc)
CAM_SHIFT = 0.065              # lens shift: the look-at target sits at y = H/2 + CAM_SHIFT*H
def cam_basis(tau):
    c = cam(tau); az, el = math.radians(c['az']), math.radians(c['el']); tg = np.array([c['tg'][0], c['tg'][1], 0.0])
    C = tg + c['D'] * np.array([math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)])
    f = (tg - C) / np.linalg.norm(tg - C); r = np.cross(f, [0, 0, 1.0]); r /= np.linalg.norm(r); u = np.cross(r, f)
    return C, f, r, u
def project(tau, pts):
    """world points (n,3) -> pixel coordinates (n,2) and depth along the view axis (n,)"""
    C, f, r, u = cam_basis(tau); d = np.asarray(pts, float) - C; z = d @ f; k = (H / 2) / 0.36
    return np.stack([W / 2 + k * (d @ r) / z, H / 2 + CAM_SHIFT * H - k * (d @ u) / z], 1), z
