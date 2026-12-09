"""frame(t) -> numpy uint8 (H, W, 3). Scenes cross-dissolve; the HUD (verdict pills + progress bar) sits on top of everything."""
from scenes_b import *

SC = [(0.0, sc_open)] + [(st(k) - 0.22, f) for k, f in (
    ('rule', sc_rule), ('two', sc_two), ('jets', sc_jets), ('gps', sc_gps), ('howfar', sc_iss), ('tease2', sc_tease2), ('lhc', sc_lhc), ('ship', sc_ship),
    ('bh', sc_bh), ('fverdict', sc_fverdict), ('back', sc_godel), ('worm', sc_worm), ('recipe', sc_recipe), ('catch1', sc_catch1), ('catch2', sc_catch2),
    ('others', sc_others), ('hawking', sc_hawking), ('party', sc_party), ('paradox', sc_paradox), ('memory', sc_memory), ('open', sc_open2), ('v1', sc_verdict),
    ('share', sc_share), ('comment', sc_comment), ('outro', sc_outro))]
XF = 0.36


def frame_im(t):
    i = max(n for n, (s, _) in enumerate(SC) if s <= t); s, fn = SC[i]; im = fn(t)
    if i > 0 and t < s + XF: im = Image.blend(SC[i - 1][1](t), im, ease((t - s) / XF))
    hud(im, t); return im


def frame(t): return np.asarray(frame_im(t).convert('RGB'))
