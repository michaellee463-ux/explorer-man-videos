import scenes as R
from PIL import Image
import numpy as np
im = R.BG.copy()
cx, cy = 540, 1000
R.paste_c(im, R.glow(560, (255, 160, 50), 2.0), cx, cy, 0.9)
sun = R.body('sun.png', 700).copy(); a = np.array(sun.getchannel('A')).astype(np.float32)
x = np.linspace(0, 1, sun.width)[None, :]; fadeoff = np.clip((0.95 - x) / 0.5, 0, 1)   # right side dissolving
sun.putalpha(Image.fromarray((a * fadeoff).astype(np.uint8))); R.paste_c(im, sun, cx, cy)
R.dashed_circle(im, cx, cy, 352, (255, 210, 140), 0.95, 60, 7)
R.paste_c(im, R.body('earth_day.png', 170), 880, 1330)
im.alpha_composite(R.TOPG)
R.text(im, (540, 250), 'WHAT IF THE SUN', 108, R.WHITE)
R.text(im, (540, 380), 'VANISHED?', 150, R.GOLD)
R.text(im, (540, 1560), "YOU WOULDN'T KNOW FOR", R.fit("YOU WOULDN'T KNOW FOR", 76, 1000), R.WHITE)
R.text(im, (540, 1710), '≈8 MINUTES', R.fit('≈8 MINUTES', 170, 980), R.GOLD)
im.convert('RGB').save('../thumbnail.jpg', quality=90)
