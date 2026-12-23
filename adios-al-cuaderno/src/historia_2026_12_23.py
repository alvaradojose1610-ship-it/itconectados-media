"""Historia 23-dic-2026: teaser HOY 7 PM del carrusel La tienda de ropa (tallas y colores en diciembre).
Uso: python3 historia_2026_12_23.py salida.jpg ../2026-12-23-tienda-ropa/capturas/blusa-talla-color.jpg"""
import sys
from PIL import Image
from cuaderno import *

W, H = 1080, 1920
X = MX + 40
WHITE = (240, 240, 244)
TEAR = 1000

page = paper(W, H)
b = write(page, "Apunta esto:", X, line_y(1), 74, RED)
underline(page, b[0], b[2], b[3] + 10, seed=8)
b = write(page, "HOY 7 PM", X + 330, line_y(2) + 50, 130)
circle(page, b, pad=16, width=7)
write(page, "Soy el cuaderno de una", X, line_y(5), 82)
write(page, "tienda de ropa en diciembre.", X, line_y(6), 82)
b = write(page, "Blusa de lino: S 2, M 1, L", X, line_y(8), 76)
write(page, "¿?", b[2] + 18, line_y(8) - 4, 80, RED, rot=-6)
b = write(page, "La blanca: vendida", X, line_y(9), 76)
b1 = write(page, "1", b[2] + 22, line_y(9), 76)
strike(page, b1, seed=4)
write(page, "2 veces", b1[2] + 26, line_y(9) - 6, 76, RED, rot=4)

im = Image.new("RGB", (W, H), DESK)
write(im, "Esta noche", 70, 1200, 72, WHITE)
write(im, "la clienta", 70, 1280, 72, WHITE)
write(im, "elige sola", 70, 1360, 72, WHITE)
write(im, "talla y color.", 70, 1440, 72, WHITE)

src = Image.open(sys.argv[2]).convert("RGB")
shot = src.crop((0, 720, src.width, 1240))
ph = phone(shot, 520)
px, py = W - ph.width - 50, 1095
im.paste(ph, (px, py), ph)
tag(im, "Datos de ejemplo", px + ph.width // 2, py + ph.height + 20, 42, rot=4)

ys = 1640
write(im, "Adiós, cuaderno.", 70, ys, 90, WHITE)
write(im, "@itconectados", W - 320, ys, 42, (170, 170, 185), kind="kalam")

piece = torn_piece(page, TEAR, seed=23)
im.paste(piece, (0, 0), piece)
im.convert("RGB").save(sys.argv[1], quality=92)
print("ok phone bottom", py + ph.height)
