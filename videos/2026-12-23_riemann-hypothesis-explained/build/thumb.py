"""Thumbnail, 1280x720 JPEG, in the channel's long-form style: dark, a big white + gold Inter Black text block on the left,
one hero picture on the right (the Blender render of the real zeta function, zeros marked by gold posts), one pill, one honest label.
The question mark is honest: the video's answer is "checked by computer: yes; understood by humans: not yet; prize: not awarded"."""
import numpy as np
from PIL import Image
from scenes_a import *
TW, TH = 1280, 720
src = load('thumb_bg.jpg'); sc = 0.5; OX = 440                      # the row of gold posts (the zeros) sits in the right 40% of the frame
big = src.resize((int(src.width * sc), int(src.height * sc)), Image.LANCZOS).convert('RGBA')
m = np.clip((np.arange(big.width) - 10) / 300.0, 0, 1) ** 1.2 * 255; big.putalpha(Image.fromarray(np.repeat(m[None, :], big.height, 0).astype(np.uint8), 'L'))   # soft left edge
im = Image.new('RGBA', (TW, TH), (2, 3, 10, 255)); im.alpha_composite(big, (OX, 0))
a = np.clip((760 - np.arange(TW)) / 420.0, 0, 1) ** 0.9 * 200; arr = np.zeros((TH, TW, 4), np.uint8); arr[..., 2] = 8; arr[..., 3] = a.astype(np.uint8)[None, :]
im.alpha_composite(Image.fromarray(arr, 'RGBA'))
pill(im, 46, 70, 'RIEMANN HYPOTHESIS', 44, (200, 40, 40), WHITE, anchor='l')
z0 = fit('SOLVED?', 190, 742); text(im, (40, 226), 'SOLVED?', z0, WHITE, BLACK, 'lm', stroke=15)
s1 = '17,374,215 LINES'; z1 = fit(s1, 100, 730); text(im, (46, 392), s1, z1, GOLD, BLACK, 'lm', stroke=11)
s2 = 'NO HUMAN HAS'; s3 = 'READ IT ALL'; z2 = fit(s2, 96, 700)
text(im, (46, 510), s2, z2, WHITE, BLACK, 'lm', stroke=11); text(im, (46, 614), s3, z2, WHITE, BLACK, 'lm', stroke=11)
text(im, (TW - 24, 694), 'picture: the real zeta function (computed)', 22, GREY, BOLD, 'rm', stroke=4)
out = os.path.join(HERE, '..', 'thumbnail.jpg'); im.convert('RGB').save(out, quality=92)
print('thumbnail', Image.open(out).size, os.path.getsize(out), 'sizes', z0, z1, z2)
