import render as R
from PIL import Image
im = R.BG.copy(); R.map_scene(im, 0, 1.0, arrow=False)
# big to-scale pair: Sun vs red blood cell
lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); from PIL import ImageDraw
ImageDraw.Draw(lay).rounded_rectangle((90, 1330, 990, 1800), 40, fill=(8, 10, 24, 235), outline=(255, 205, 90, 255), width=6); im.alpha_composite(lay)
R.panel_rbc(im, 540, 1530, 52)
R.text(im, (540 - 4.4 * 52, 1745), 'SUN', 48, R.GOLD); R.text(im, (540 + 4.6 * 52, 1745), 'RED BLOOD CELL', 40, (255, 130, 130))
R.text(im, (540, 250), 'IF THE MILKY WAY', 104, R.WHITE)
R.text(im, (540, 370), 'WERE AS WIDE AS THE USA…', R.fit('WERE AS WIDE AS THE USA…', 100, 1010), R.CYAN)
R.text(im, (540, 520), 'THE SUN < 1', 120, R.GOLD)
R.text(im, (540, 640), 'BLOOD CELL', 120, R.GOLD)
R.text(im, (540, 1290), 'to scale', 34, R.GREY, R.POP_B, stroke=4)
im.convert('RGB').save('../thumbnail.jpg', quality=90)
im.convert('RGB').resize((360, 640)).save('/tmp/claude-0/tf/thumbsmall.jpg')
