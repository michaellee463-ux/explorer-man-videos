"""Thumbnail (1280x720): the opening frame of the video with thumbnail lettering."""
import os
from PIL import Image
import render as Rm
from render import *
def hud(d, f):
    xc = HUD_X + 362
    draw_words(d, xc, 250, parse_rich('CUTTING THE'), FB, 88, anchor='m', stroke=7)
    draw_words(d, xc, 400, parse_rich('OMNIVERSE'), FB, 126, col=GOLD, anchor='m', stroke=9)
    draw_words(d, xc, 536, parse_rich('IN HALF'), FB, 124, anchor='m', stroke=9)
    w = line_w(parse_rich('UNTIL THE PLANCK LENGTH'), FB, 44) + 56
    d.rounded_rectangle((xc - w / 2, 628, xc + w / 2, 712), 42, fill=GOLD + (255,))
    draw_words(d, xc, 686, parse_rich('UNTIL THE PLANCK LENGTH'), FB, 44, col=INK, gold=INK, anchor='m', stroke=0)
Rm.draw_hud = hud; Rm.draw_extras = lambda d, f: None; Rm.draw_caption = lambda d, f: None
im = Image.fromarray(Rm.frame(0))
out = os.path.join(os.path.dirname(Rm.HERE), 'thumbnail.jpg')
im.resize((1280, 720), Image.LANCZOS).save(out, quality=92); print('wrote', out)
