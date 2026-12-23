"""frame(t) -> numpy uint8 (H, W, 3). Scenes cross-dissolve; the HUD (status strip + progress bar) sits on top of everything."""
from scenes_b import *

LATE = {'verify': 1.92}         # step C: the '201 DAYS' card and its two unspoken lines were readable for 1.5 s; the next scene now starts 1.9 s later (no audio change)
SC = [(0.0, sc_hook)] + [(st(k) - 0.22 + LATE.get(k, 0.0), f) for k, f in (
    ('tease', sc_tease), ('primes', sc_primes), ('random', sc_random), ('gauss', sc_gauss), ('riemann', sc_riemann), ('land', sc_land), ('waves', sc_waves),
    ('hyp', sc_hyp), ('plain', sc_plain), ('check', sc_check), ('never', sc_never), ('stakes', sc_stakes), ('nov20', sc_nov20), ('lean', sc_lean),
    ('verify', sc_verify), ('claude1', sc_claude1), ('claude2', sc_claude2), ('claude3', sc_claude3), ('aug', sc_aug), ('catch', sc_catch), ('how', sc_how),
    ('shrink', sc_shrink), ('mit', sc_mit), ('v1', sc_v1), ('prize', sc_prize), ('share', sc_share), ('outro', sc_outro))]
XF = 0.36


def frame_im(t):
    i = max(n for n, (s, _) in enumerate(SC) if s <= t); s, fn = SC[i]; im = fn(t)
    if i > 0 and t < s + XF: im = Image.blend(SC[i - 1][1](t), im, ease((t - s) / XF))
    hud(im, t); return im


def frame(t): return np.asarray(frame_im(t).convert('RGB'))
