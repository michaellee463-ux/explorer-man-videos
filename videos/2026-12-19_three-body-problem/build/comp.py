"""Compositor: linear Blender frame -> developed picture + on-screen text, gap meter and inset -> H.264 segments -> final mp4.
  python3 comp.py still 0,150,...      PNG previews in /tmp/em3b/prev/
  python3 comp.py frames [seg ...]     encode segments (4 in parallel) from /tmp/em3b/lin
  python3 comp.py mux [crf]            join segments + mix.wav -> ../three-body-problem.mp4"""
import sys, os, json, subprocess, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tl import *
import simdata as SD
from develop import develop
HERE = os.path.dirname(os.path.abspath(__file__)); LIN = '/tmp/em3b/lin'; SEGDIR = '/tmp/em3b/segs'; NSEG = 8
OUTMP4 = os.path.join(HERE, '..', 'three-body-problem.mp4')
BLACKF = '/usr/share/fonts/opentype/inter/Inter-Black.otf'; BOLDF = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
INK = (2, 4, 12)
STARCOL = [(1.0, 0.27, 0.06), (1.0, 0.74, 0.20), (0.22, 0.50, 1.0)]
_fc = {}
def F(p, s):
    s = int(s)
    if (p, s) not in _fc: _fc[(p, s)] = ImageFont.truetype(p, s)
    return _fc[(p, s)]
def tw(s, size, font=BLACKF): return F(font, size).getlength(s)
def fit(s, size, maxw, font=BLACKF):
    size = int(size)
    while size > 18 and F(font, size).getlength(s) > maxw: size -= 2
    return size
def text(im, xy, s, size, col=WHITE, font=BLACKF, anchor='mm', stroke=None, alpha=1.0):
    if alpha <= 0.004 or not s: return
    size = int(size); stroke = max(3, size // 11) if stroke is None else stroke
    f = F(font, size); d = ImageDraw.Draw(im); x0, y0, x1, y1 = d.textbbox(xy, s, font=f, anchor=anchor, stroke_width=stroke)
    x0, y0 = int(x0) - 2, int(y0) - 2; lay = Image.new('RGBA', (int(x1) - x0 + 4, int(y1) - y0 + 4), (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((xy[0] - x0, xy[1] - y0), s, font=f, fill=tuple(col) + (255,), anchor=anchor, stroke_width=stroke, stroke_fill=INK + (255,))
    if alpha < 0.999: lay.putalpha(lay.getchannel('A').point(lambda v: int(v * alpha)))
    comp(im, lay, x0, y0)
def comp(im, lay, x0, y0):
    sx, sy = max(0, -x0), max(0, -y0)
    if sx >= lay.width or sy >= lay.height: return
    if sx or sy: lay = lay.crop((sx, sy, lay.width, lay.height))
    im.alpha_composite(lay, (max(0, x0), max(0, y0)))
def pill(im, cx, cy, s, size, bg, fg=WHITE, alpha=1.0, pad=1.3):
    if alpha <= 0.004: return
    w = tw(s, size) + size * pad; h = size * 1.75
    lay = Image.new('RGBA', (int(w) + 4, int(h) + 4), (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle((1, 1, w + 1, h + 1), h / 2, fill=tuple(bg) + (int(235 * alpha),))
    comp(im, lay, int(cx - w / 2 - 1), int(cy - h / 2 - 1)); text(im, (cx, cy), s, size, fg, stroke=0, alpha=alpha)
_sc = {}
def scrim(h, top, strength):
    k = (h, top, strength)
    if k not in _sc:
        a = (np.linspace(1, 0, h) if top else np.linspace(0, 1, h)) ** 1.35
        arr = np.zeros((h, W, 4), np.uint8); arr[..., 2] = 6; arr[..., 3] = (a * strength).astype(np.uint8)[:, None]; _sc[k] = Image.fromarray(arr, 'RGBA')
    return _sc[k]

def draw_card(im, tau, eject_note):
    c = card_at(tau); a_in = 1.0 if c.get('nopop') else ramp(tau, c['t0'], c['t0'] + 0.12)
    last = (c is CARDS[-1]); a_out = 1.0 if last else 1 - ramp(tau, c['t1'] - 0.10, c['t1'])
    al = a_in * a_out; pop = 1.0 if c.get('nopop') else 0.90 + 0.10 * ease(ramp(tau, c['t0'], c['t0'] + 0.16))
    y = 232
    if c.get('kicker'): text(im, (540, y), c['kicker'], fit(c['kicker'], 54, 980), CYAN, alpha=al, stroke=6)
    y += 108
    for (s, col) in c['lines']:
        sz = fit(s, 124, 990); text(im, (540, y), s, int(sz * pop), col, alpha=al, stroke=max(8, sz // 9)); y += int(min(sz, 124) * 1.06) + 8
    y += 4
    if c.get('pill'): pt = c['t0'] + c.get('pill_t', 0.0); pill(im, 540, y + 14, c['pill'], 40, (150, 40, 20), WHITE, alpha=al * (ramp(tau, pt, pt + 0.2) if pt > c['t0'] else 1.0)); y += 80
    if c.get('sub'):
        st = c['t0'] + c.get('sub_t', 0.15); text(im, (540, y), c['sub'], fit(c['sub'], 44, 980, BOLDF), GREY, BOLDF, alpha=al * ramp(tau, st, st + 0.25), stroke=5); y += 64
    if c.get('arrow'):
        bob = 8 * math.sin(tau * 2 * math.pi * 1.2); text(im, (540, y + 34 + bob), '▼', 76, GOLD, alpha=al, stroke=7)
    fine = c.get('fine')
    if fine == '__EJECT__': fine = eject_note
    if fine: text(im, (540, 1452), fine, fit(fine, 29, 1000, BOLDF), GREY, BOLDF, alpha=0.92 * al, stroke=4)

LOG0, LOG1 = -7.0, 1.2; MX0, MX1, MY = 96, 984, 716
def meter_x(lg): return MX0 + (MX1 - MX0) * (min(max(lg, LOG0), LOG1) - LOG0) / (LOG1 - LOG0)
def draw_meter(im, tau):
    """log bar: biggest gap between any copy and the un-nudged copy, as a fraction of the triangle's longest side (5 units)"""
    al = ramp(tau, T_NUDGE, T_NUDGE + 0.4)
    if al <= 0: return
    g = max(SD.ens_gap(simt(tau)) / 5.0, 1e-9); lg = math.log10(g)
    lay = Image.new('RGBA', (W, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); y0 = 62
    d.rounded_rectangle((MX0 - 4, y0, MX1 + 4, y0 + 20), 10, fill=(20, 30, 60, 235), outline=(120, 150, 210, 255), width=2)
    x = meter_x(lg); col = GOLD if lg < -1.5 else ORANGE
    d.rounded_rectangle((MX0, y0 + 3, max(MX0 + 6, x), y0 + 17), 7, fill=tuple(col) + (255,))
    for lgt, lab in ((-6, '1 MILLIONTH'), (-3, '1 THOUSANDTH'), (0, 'WHOLE TRIANGLE')):
        xt = meter_x(lgt); d.line((xt, y0 - 8, xt, y0 + 28), fill=(235, 240, 255, 255), width=3)
    d.polygon([(x, y0 - 4), (x - 13, y0 - 26), (x + 13, y0 - 26)], fill=tuple(col) + (255,), outline=INK + (255,))
    if al < 0.999: lay.putalpha(lay.getchannel('A').point(lambda v: int(v * al)))
    im.alpha_composite(lay, (0, MY - 62))
    text(im, (MX0, MY - 58), 'BIGGEST GAP BETWEEN COPIES', 31, WHITE, anchor='lm', alpha=al, stroke=5)
    text(im, (MX1, MY - 58), f'SIM TIME {simt(tau):4.1f}', 29, GREY, BOLDF, anchor='rm', alpha=al, stroke=4)
    for lgt, lab, anc in ((-6, '1 MILLIONTH', 'mm'), (-3, '1 THOUSANDTH', 'mm'), (0, 'WHOLE TRIANGLE', 'mm')):
        xt = meter_x(lgt); xt = min(xt, MX1 - tw(lab, 25, BOLDF) / 2 + 6); text(im, (xt, MY + 50), lab, 25, GREY, BOLDF, anchor=anc, alpha=al, stroke=4)

PX0, PY0, PX1, PY1 = 44, 806, 494, 1150                                                       # inset panel
def draw_inset(im, tau, info):
    """magnified view of where the lightest (orange) star starts in each of the 1,000 copies: the same camera, exactly 1,000,000x.
    The offsets (simulation units) go through the camera's own projection at that star (so the disc is seen at the same tilt)."""
    a = ramp(tau, T_NUDGE + 0.1, T_NUDGE + 0.6) * (1 - ramp(tau, T_FF - 0.4, T_FF))
    if a <= 0: return
    p0 = SD.py_pos(0.0)[0]; h = 1e-3
    q, _ = project(tau, np.array([[p0[0], p0[1], 0.0], [p0[0] + h, p0[1], 0.0], [p0[0], p0[1] + h, 0.0]]))
    sx, sy = q[0]; Jx = (q[1] - q[0]) / h; Jy = (q[2] - q[0]) / h                               # pixels per simulation unit along world x and y
    cx, cy = (PX0 + PX1) / 2, (PY0 + PY1) / 2 + 6; grow = ease(ramp(tau, T_NUDGE + 0.1, T_NUDGE + 0.7))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.line((sx, sy, PX1, PY0 + 60), fill=(255, 190, 120, int(230 * a)), width=4)
    d.ellipse((sx - 30, sy - 30, sx + 30, sy + 30), outline=(255, 190, 120, int(255 * a)), width=4)
    d.rounded_rectangle((PX0, PY0, PX1, PY1), 26, fill=(6, 10, 26, int(238 * a)), outline=(255, 190, 120, int(255 * a)), width=5)
    k = ramp(grow, 0.4, 1.0); dr = SD.arr('ens_dr')
    for (ox, oy) in dr[1:]:
        px_, py_ = cx + (ox * Jx[0] + oy * Jy[0]) * 1e6, cy + (ox * Jx[1] + oy * Jy[1]) * 1e6
        d.ellipse((px_ - 2.6, py_ - 2.6, px_ + 2.6, py_ + 2.6), fill=(255, 150, 70, int(255 * a * k)))
    d.ellipse((cx - 5, cy - 5, cx + 5, cy + 5), fill=(255, 255, 255, int(255 * a * k)))
    im.alpha_composite(lay)
    text(im, (cx, PY0 + 38), 'ZOOM ×1,000,000', 36, ORANGE, alpha=a, stroke=5)
    cap = 'where the orange star starts in each copy'; text(im, (cx, PY1 - 30), cap, fit(cap, 24, PX1 - PX0 - 36, BOLDF), GREY, BOLDF, alpha=a, stroke=3)

_cat = None
def bg_catalog():
    """22,000 faint background stars, fixed directions on the sky (illustration only: they are infinitely far away, so only the camera's turn moves them)"""
    global _cat
    if _cat is None:
        rng = np.random.default_rng(7); n = 22000; v = rng.normal(size=(n, 3)); v /= np.linalg.norm(v, axis=1, keepdims=True)
        br = np.minimum(rng.pareto(1.9, n) * 0.035 + 0.012, 3.0); tint = np.clip(1 + rng.normal(0, 0.22, (n, 3)) * np.array([1, 0.35, 1]), 0.55, 1.5)
        _cat = (v, br.astype(np.float32), tint.astype(np.float32))
    return _cat
_st = {}
def stamp(fx, fy, sig):
    k = (int(fx * 4), int(fy * 4), int(sig * 10))
    if k not in _st:
        g = np.arange(-4, 5); _st[k] = np.exp(-(((g[None, :] - k[0] / 4) ** 2 + (g[:, None] - k[1] / 4) ** 2) / (2 * (k[2] / 10) ** 2))).astype(np.float32)[..., None]
    return _st[k]
def add_bg_stars(lin, tau):
    v, br, tint = bg_catalog(); C, f, r, u = cam_basis(tau); z = v @ f; ok = z > 0.8; k = (H / 2) / 0.36
    x = W / 2 + k * (v[ok] @ r) / z[ok]; y = H / 2 + CAM_SHIFT * H - k * (v[ok] @ u) / z[ok]; b = br[ok]; tt = tint[ok]
    ins = (x > 5) & (x < W - 6) & (y > 5) & (y < H - 6)
    for xi, yi, bi, ti in zip(x[ins], y[ins], b[ins], tt[ins]):
        ix, iy = int(xi), int(yi); lin[iy - 4:iy + 5, ix - 4:ix + 5] += stamp(xi - ix, yi - iy, 0.75 + 0.3 * min(bi, 2.0)) * (ti * (1.8 * bi))
    return lin

_ej = None
def eject_note():
    global _ej
    if _ej is None:
        p = os.path.join(HERE, 'ens_stats.json'); _ej = json.load(open(p))['fine'] if os.path.exists(p) else ''
    return _ej

def frame(f):
    tau = f / FPS; lin = np.load(f'{LIN}/f_{f:05d}.npy'); info = json.load(open(f'{LIN}/f_{f:05d}.json'))
    flash = 1.0 + 0.45 * math.exp(-(tau - REVEAL_T) / 0.22) if tau >= REVEAL_T else 1.0
    gl = [(s[0], s[1], STARCOL[i], 1.0 - info['cloud_w'][i]) for i, s in enumerate(info['stars']) if s is not None]
    im = Image.fromarray(develop(add_bg_stars(lin.astype(np.float32), tau), exposure=flash, glints=gl)).convert('RGBA')
    im.alpha_composite(scrim(760, True, 215), (0, 0)); im.alpha_composite(scrim(300, True, 120), (0, 0)); im.alpha_composite(scrim(520, False, 150), (0, H - 520))
    sc = scene(tau)
    draw_card(im, tau, eject_note())
    if sc == 'ens': draw_meter(im, tau); draw_inset(im, tau, info)
    tag = 'real Newtonian gravity simulation · star sizes & grid dents not to scale'
    if sc == 'two': tag = 'exact Newtonian orbits · star sizes & grid dents not to scale'
    if sc == 'ens' and tau >= T_NUDGE: tag = 'every copy simulated on its own · copies do not pull on each other'
    text(im, (540, 1496), tag, fit(tag, 27, 1000, BOLDF), (170, 180, 205), BOLDF, alpha=0.9, stroke=4)
    return im.convert('RGB')

BT709 = ['-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv']
def seg_range(i): return i * NF // NSEG, (i + 1) * NF // NSEG
def work(i):
    a, b = seg_range(i); out = f'{SEGDIR}/seg_{i:02d}.mp4'; tmp = out[:-4] + '.part.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '10', '-pix_fmt', 'yuv420p', *BT709, tmp], stdin=subprocess.PIPE)
    for f in range(a, b): p.stdin.write(frame(f).tobytes())
    p.stdin.close(); p.wait(); assert p.returncode == 0, i
    os.replace(tmp, out); return i, a, b

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'still':
        os.makedirs('/tmp/em3b/prev', exist_ok=True)
        for f in [int(x) for x in sys.argv[2].split(',')]: frame(f).save(f'/tmp/em3b/prev/p_{f:05d}.png'); print('still', f)
    elif mode == 'frames':
        from multiprocessing import Pool
        os.makedirs(SEGDIR, exist_ok=True); segs = [int(x) for x in sys.argv[2:]] or list(range(NSEG))
        with Pool(4) as pool:
            for i, a, b in pool.imap_unordered(work, segs): print('segment', i, 'frames', a, b - 1, flush=True)
    elif mode == 'mux':
        lst = f'{SEGDIR}/list.txt'; open(lst, 'w').write(''.join(f"file '{SEGDIR}/seg_{i:02d}.mp4'\n" for i in range(NSEG)))
        crf = sys.argv[2] if len(sys.argv) > 2 else '19'
        subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-i', os.path.join(HERE, 'mix.wav'), '-map', '0:v', '-map', '1:a',
                               '-c:v', 'libx264', '-preset', 'slow', '-crf', crf, '-maxrate', '9M', '-bufsize', '18M', '-g', '150', '-pix_fmt', 'yuv420p', *BT709,
                               '-r', str(FPS), '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', '-shortest', OUTMP4])
        print('wrote', os.path.abspath(OUTMP4))
