"""Thumbnail, 1280x720 JPEG, in the channel's long-form style: dark space, a big white + gold/green Inter Black text block on the left,
one hero picture (the Blender wormhole) on the right, one pill, one honest label. The verdict shown is the true one: FUTURE = yes, PAST = an open question."""
import numpy as np
from PIL import Image
from scenes_a import *
TW, TH = 1280, 720
src = load('wormhole.jpg'); j = J('wormhole'); sc = 1.02; CX, CY = 905, 372
big = src.resize((int(src.width * sc), int(src.height * sc)), Image.LANCZOS)
im = Image.new('RGB', (TW, TH), (2, 3, 10)); im.paste(big, (int(CX - j['centre'][0] * sc), int(CY - j['centre'][1] * sc))); im = im.convert('RGBA')
a = np.clip((760 - np.arange(TW)) / 420.0, 0, 1) ** 0.9 * 235; arr = np.zeros((TH, TW, 4), np.uint8); arr[..., 2] = 6; arr[..., 3] = a.astype(np.uint8)[None, :]
im.alpha_composite(Image.fromarray(arr, 'RGBA'))
pill(im, 50, 66, 'IS IT ACTUALLY POSSIBLE?', 34, (200, 40, 40), WHITE, anchor='l')
text(im, (46, 196), 'TIME', 168, WHITE, BLACK, 'lm', stroke=14); text(im, (46, 352), 'TRAVEL', 168, WHITE, BLACK, 'lm', stroke=14)
text(im, (50, 508), 'FUTURE', 92, GREEN, BLACK, 'lm', stroke=10); check(im, 50 + tw('FUTURE', 92) + 70, 504, 78, GREEN, 1.0, 20)
text(im, (50, 622), 'PAST', 92, GOLD, BLACK, 'lm', stroke=10); text(im, (50 + tw('PAST', 92) + 34, 622), '?', 104, GOLD, BLACK, 'lm', stroke=10)
text(im, (CX, 688), 'wormhole: illustration (hypothetical)', 22, GREY, BOLD, stroke=4)
out = os.path.join(HERE, '..', 'thumbnail.jpg'); im.convert('RGB').save(out, quality=92)
print('thumbnail', Image.open(out).size, os.path.getsize(out))
