"""1280x720 thumbnail: the universe slab with the blade through it + the question."""
from PIL import Image, ImageDraw, ImageFont
import render as R
f = R.frame(0.0)                          # frame 0: universe, blade half-way down
crop = f.crop((R.SX0 - 12, R.SY0 - 40, R.SX0 + R.P + 48, R.SY0 + R.P + 20)).resize((610, 610))
im = R.BG.copy().convert('RGB').resize((1280, 720)); im.paste(crop, (40, 55))
d = ImageDraw.Draw(im)
def T(xy, s, size, col, font=R.BLACK):
    d.text(xy, s, font=ImageFont.truetype(font, size), fill=col, anchor='lm', stroke_width=max(3, size // 12), stroke_fill=(4, 6, 14))
T((690, 190), 'HOW MANY', 92, (255, 255, 255))
T((690, 300), 'CUTS?', 140, (255, 205, 90))
T((694, 430), 'Universe → smallest length', 40, (190, 205, 230), R.BOLD)
d.rounded_rectangle((694, 490, 1215, 560), 35, fill=(90, 215, 255))
d.text((954, 525), 'CUT IT IN HALF... AGAIN', font=ImageFont.truetype(R.BOLD, 34), fill=(8, 12, 24), anchor='mm')
im.save('../thumbnail.jpg', quality=92); print('thumb ok')
