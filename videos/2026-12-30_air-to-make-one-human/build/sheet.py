"""Contact sheet of single frames: python3 sheet.py out.jpg cols t1 t2 ...  (reads /tmp/em_work/shots)"""
import sys
from PIL import Image, ImageDraw
out, cols, ts = sys.argv[1], int(sys.argv[2]), [float(x) for x in sys.argv[3:]]; w = 1920 // cols; h = w * 9 // 16; rows = (len(ts) + cols - 1) // cols; S = Image.new('RGB', (cols * w, rows * h))
for i, t in enumerate(ts):
    im = Image.open(f'/tmp/em_work/shots/{t:06.2f}.jpg').resize((w, h), Image.LANCZOS); ImageDraw.Draw(im).text((8, 8), f'{t:.2f}', fill=(255, 255, 0)); S.paste(im, ((i % cols) * w, (i // cols) * h))
S.save(out, quality=88)
