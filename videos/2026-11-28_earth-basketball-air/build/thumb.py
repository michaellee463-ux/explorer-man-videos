from PIL import Image, ImageDraw
import render as R
from render import W, H, F, BLACK, WHITE, GOLD, CYAN
im = R.BG.copy()
px = 900
R.paste_c(im, R.glow(int(px * 0.62), (90, 170, 255), 2.2), W / 2, 980, 0.55)
R.paste_c(im, R.earth_ball(px, 0.0, seams=0.85), W / 2, 980)
d = ImageDraw.Draw(im, 'RGBA')
R.grad(im, True, 640, 240); d = ImageDraw.Draw(im, 'RGBA')
def t(y, s, size, col): d.text((W / 2, y), s, font=F(BLACK, size), fill=col, anchor='mm', stroke_width=max(8, size // 11), stroke_fill=(5, 8, 16))
t(200, 'HALF OF', 150, WHITE)
t(380, 'ALL THE AIR', 150, CYAN)
R.grad(im, False, 640, 240); d = ImageDraw.Draw(im, 'RGBA')
t(1580, '= 1 SHEET', 170, GOLD)
t(1750, 'OF PAPER', 150, GOLD)
R.pill2(im, W / 2, 1870, 'EARTH AS A BASKETBALL · TO SCALE', 40, (200, 90, 20))
out = im.convert('RGB'); out.save('../thumbnail.jpg', quality=92)
a = out.resize((540, 960)); b = out.resize((270, 480), Image.LANCZOS)
c = Image.new('RGB', (830, 960), (40, 40, 40)); c.paste(a, (0, 0)); c.paste(b, (560, 0)); c.save('thumbcheck.jpg')
