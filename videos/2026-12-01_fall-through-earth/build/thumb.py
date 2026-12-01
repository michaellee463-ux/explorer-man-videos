import render as R
from PIL import Image, ImageDraw
im = R.BG.copy(); view = (1000, 1000, 520)
R.draw_earth(im, view); R.tunnel(im, view, 1.0, upto=4200)
px, py = R.e2s(view, *R.depth_to_e(4200)); R.person(im, px, py, 60)
cx, cy = R.e2s(view, 1000, 1000); im.alpha_composite(R.TOPG)
R.text(im, (540, 230), 'JUMP THROUGH', 112, R.WHITE)
R.text(im, (540, 365), 'THE EARTH', 140, R.GOLD)
R.text(im, (540, 1720), 'HOW LONG?', 150, R.CYAN)
R.text(im, (540, 1830), 'pole to pole · no air · layers drawn to scale', 34, R.GREY, R.POP_B, stroke=4)
im.convert('RGB').save('../thumbnail.jpg', quality=90)
