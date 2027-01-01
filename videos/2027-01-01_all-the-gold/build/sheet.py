"""python3 sheet.py out.jpg cols t1 t2 ... -> contact sheet of /tmp/em_work/shots"""
import sys; from PIL import Image, ImageDraw
o, c, ts = sys.argv[1], int(sys.argv[2]), [float(x) for x in sys.argv[3:]]; w, h = 405, 720; r = -(-len(ts) // c); S = Image.new('RGB', (w * c, h * r))
for i, t in enumerate(ts): im = Image.open(f'/tmp/em_work/shots/{t:06.2f}.jpg').resize((w, h)); ImageDraw.Draw(im).text((8, 8), f'{t:.2f}', fill='yellow'); S.paste(im, (i % c * w, i // c * h))
S.save(o, quality=88)
