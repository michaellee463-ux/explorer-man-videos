"""Cover thumbnail, 1080x1920 JPEG, in the channel's Shorts style: black space, white + gold Inter Black text block on top, one hero picture, one pill, one honest label.
The answer ("1... that we know of") and the septillion are kept off the thumbnail: they are the reveals."""
import numpy as np
from PIL import Image
from base import *
MV = json.load(open(os.path.join(HERE, 'assets', 'multiverse.json')))
src = load('multiverse.jpg'); arr = np.asarray(src); arr = np.concatenate([arr, arr[::-1][:260]], 0); src = Image.fromarray(arr)
sc = 1.06; CX, CY = 540, 1190
big = src.resize((int(src.width * sc), int(src.height * sc)), Image.LANCZOS)
im = Image.new('RGB', (W, H), (2, 3, 10))
im.paste(big, (int(CX - MV['centre'][0] * sc), int(CY - MV['centre'][1] * sc)))
im = im.convert('RGBA')
im.alpha_composite(scrim(900, True, 255), (0, 0)); im.alpha_composite(scrim(560, True, 235), (0, 0)); im.alpha_composite(scrim(420, False, 235), (0, H - 420))
R = abs(MV['edge'][0] - MV['centre'][0]) * sc
ring(im, CX, CY, R + 12, CYAN, 7)
with_line = Image.new('RGBA', im.size, (0, 0, 0, 0))
from PIL import ImageDraw
d = ImageDraw.Draw(with_line); d.line((CX + (R + 12) * 0.71, CY - (R + 12) * 0.71, 858, 760), fill=CYAN + (255,), width=6); im.alpha_composite(with_line)
text(im, (858, 716), 'OUR UNIVERSE', 46, CYAN, BLACK, stroke=7)
text(im, (540, 208), 'STARS?  GALAXIES?  AND…', 56, GREY, BLACK, stroke=7)
text(im, (540, 336), 'HOW MANY', 158, WHITE, BLACK, stroke=15)
text(im, (540, 500), 'UNIVERSES?', fit('UNIVERSES?', 170, 1010), GOLD, BLACK, stroke=15)
pill(im, 540, 628, 'THE LAST NUMBER: NOBODY KNOWS IT', 40, (22, 78, 130), WHITE)
for (x, y, s_) in ((180, 1010, 150), (935, 1420, 170), (250, 1650, 130)):
    text(im, (x, y), '?', s_, GOLD, BLACK, stroke=12)
text(im, (540, 1846), "other universes: artist's concept · none has ever been observed", 30, GREY, BOLD, stroke=5)
out = os.path.join(HERE, '..', 'thumbnail.jpg'); im.convert('RGB').save(out, quality=92)
print('thumbnail', Image.open(out).size, os.path.getsize(out))
