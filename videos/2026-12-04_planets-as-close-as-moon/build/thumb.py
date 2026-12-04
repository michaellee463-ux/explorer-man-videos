import scenes as R
from PIL import Image
im = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 255)); R.sky(im, R.st('jupiter') + 1.0, 'jupiter'); im.alpha_composite(R.TOPG)
# cover the HUD/rungs area with land colour for a clean thumbnail
Image.Image.paste(im, (4, 6, 10, 255), (0, 1640, R.W, R.H))
R.text(im, (540, 230), 'JUPITER, AS CLOSE', 96, R.WHITE); R.text(im, (540, 345), 'AS THE MOON', 96, R.WHITE)
R.text(im, (540, 520), '≈40× WIDER', R.fit('≈40× WIDER', 210, 1010), R.GOLD)
R.text(im, (540, 1750), 'EVERY PLANET, TO SCALE', 70, R.WHITE)
im.convert('RGB').save('../thumbnail.jpg', quality=90)
