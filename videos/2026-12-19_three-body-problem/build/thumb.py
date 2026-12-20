"""Cover thumbnail, 1080x1920 JPEG, in the channel's Shorts style: dark space, white + gold Inter Black block on top, one hero picture
(one extra Blender frame of the same three-star run, closer and with longer trails), one pill, one honest label.
The 1,000-copies burst is kept off the thumbnail: it is the reveal.
  python3 thumb.py [sim_t fit]   (candidates: python3 thumb.py test)"""
import sys, os, json, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('SPP', '16'); os.environ.setdefault('THREADS', '2')
import tl, simdata as SD, bl_render as B
from tl import *
B.OUT = '/tmp/em3b/thumb'; os.makedirs(B.OUT, exist_ok=True)
def shot(t_sim, fit, tg, az=-90.0, el=44.0, mem=9.0, idx=0):
    SD.TAU = mem                                                      # longer trails than in the video
    c = dict(az=az, el=el, D=fit / HW, fit=fit, scale=fit / 3.5, tg=tg)
    B.cam = lambda tau: c; B.simt = lambda tau: t_sim; B.scene = lambda tau: 'hook'
    RIG.frame(idx); return np.load(f'{B.OUT}/f_{idx:05d}.npy'), json.load(open(f'{B.OUT}/f_{idx:05d}.json')), c
RIG = B.Rig()
if len(sys.argv) > 1 and sys.argv[1] == 'test':
    from develop import develop
    from PIL import Image
    ims = []
    for k, (t, fit) in enumerate(((21.9, 2.7), (24.5, 2.7), (28.0, 2.9), (31.0, 2.9), (34.5, 2.9), (38.0, 2.9))):
        p = SD.py_pos(t); tg = (float(p[:, 0].mean()) * 0.6, float(p[:, 1].mean()) * 0.6 + 0.3)
        lin, info, c = shot(t, fit, tg, idx=k); ims.append(Image.fromarray(develop(lin.astype(np.float32))).resize((360, 640)))
    sheet = Image.new('RGB', (360 * 6, 640))
    for i, im in enumerate(ims): sheet.paste(im, (i * 360, 0))
    sheet.save('/tmp/em3b/prev/thumb_cands.png'); print('candidates saved')
else:
    import comp as C
    from develop import develop
    from PIL import Image
    T = float(sys.argv[1]) if len(sys.argv) > 1 else 28.0; FIT = float(sys.argv[2]) if len(sys.argv) > 2 else 2.9
    TG = (float(sys.argv[3]), float(sys.argv[4])) if len(sys.argv) > 4 else (0.25, 0.78)
    lin, info, c = shot(T, FIT, TG)
    # background stars through the same camera, glints on the three stars
    tl_cam = tl.cam; tl.cam = lambda tau: c; C.cam_basis.__globals__['cam'] = lambda tau: c
    lin = C.add_bg_stars(lin.astype(np.float32), 0.0)
    gl = [(s[0], s[1], C.STARCOL[i], 1.0) for i, s in enumerate(info['stars'])]
    im = Image.fromarray(develop(lin, exposure=1.15, glow=1.15, glints=gl)).convert('RGBA')
    im.alpha_composite(C.scrim(900, True, 245), (0, 0)); im.alpha_composite(C.scrim(420, True, 150), (0, 0)); im.alpha_composite(C.scrim(420, False, 200), (0, H - 420))
    C.text(im, (540, 214), 'THE THREE-BODY PROBLEM', C.fit('THE THREE-BODY PROBLEM', 62, 990), CYAN, stroke=7)
    C.text(im, (540, 352), '3 STARS', 168, WHITE, stroke=15)
    C.text(im, (540, 524), '= CHAOS', 176, GOLD, stroke=15)
    C.pill(im, 540, 668, '1,000 COPIES · 1,000 FUTURES', 42, (22, 78, 130), WHITE)
    C.text(im, (540, 1846), 'real Newtonian gravity simulation · star sizes not to scale', 30, GREY, C.BOLDF, stroke=5)
    out = os.path.join(C.HERE, '..', 'thumbnail.jpg'); im.convert('RGB').save(out, quality=92)
    print('thumbnail', Image.open(out).size, os.path.getsize(out), 'sim t', T, 'fit', FIT, 'target', TG)
