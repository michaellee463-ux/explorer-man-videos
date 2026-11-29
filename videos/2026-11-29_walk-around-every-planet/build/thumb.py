import render as R
from PIL import Image, ImageDraw
im = R.BG.copy(); im.alpha_composite(R.SUNLIMB); d = ImageDraw.Draw(im, 'RGBA')
# small worlds lined up on the limb to scale with each other (not with the Sun)
row = [('moon', 3475), ('mars', 6792), ('earth', 12756), ('jupiter', 142984)]
s = 330 / 142984
x = 520
for n, dk in row[:3]:
    dm = dk * s; R.paste_c(im, R.planet(n, 0, max(dm, 3)), x, 1180, 1); x += dm + 22
R.text(d, (540, 1430), 'Sun, Jupiter, Earth, Mars & Moon to scale', 30, (40, 15, 0), R.POP_B, stroke=0)
R.paste_c(im, R.planet('jupiter', 44, 330), 800, 1060, 1)
R.walker(d, 300, 1288, 90, 0.13, (20, 10, 5))
R.text(d, (540, 330), 'WALK AROUND', 128, R.WHITE)
R.text(d, (540, 480), 'THE SUN?', 180, R.GOLD)
R.text(d, (300, 1170), 'walker not to scale', 26, R.GREY, R.POP_B, stroke=3)
R.text(d, (540, 640), 'HOW LONG? 🤯'.replace(' 🤯',''), 110, R.CYAN)
R.text(d, (540, 760), 'nonstop at 5 km/h', 48, R.WHITE, R.POP_B, stroke=5)
im.convert('RGB').save('../thumbnail.jpg', quality=90)
im.convert('RGB').resize((270, 480)).save('/tmp/claude-0/fr/thumbsmall.jpg')
