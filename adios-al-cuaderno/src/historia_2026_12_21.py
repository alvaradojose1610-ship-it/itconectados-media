"""Historia 21-dic-2026: teaser HOY 7 PM del carrusel Ep. 2 (cuaderno de la academia deportiva).
Uso: python3 historia_2026_12_21.py salida.jpg ../2026-12-21-ep2-academia/capturas/fin_cxc.png"""
import sys
from PIL import Image
from cuaderno import *

W, H = 1080, 1920
X = MX + 40
WHITE = (240, 240, 244)
TEAR = 1015

page = paper(W, H)
b = write(page, "Nota para hoy:", X, line_y(1), 74, RED)
underline(page, b[0], b[2], b[3] + 10)
b = write(page, "HOY 7 PM", X + 60, line_y(4), 160)
circle(page, b, pad=16, width=7)
write(page, "Soy el cuaderno de una", X, line_y(6), 92)
write(page, "academia de fútbol.", X, line_y(7), 92)
b = write(page, "Lucas: pagó", X, line_y(9), 80)
write(page, "(creo)", b[2] + 24, line_y(9), 80, RED, rot=-4)
b = write(page, "Zelle $30", X, line_y(10), 80)
write(page, "¿de quién?", b[2] + 30, line_y(10) - 4, 74, RED, rot=3)

im = Image.new("RGB", (W, H), DESK)
write(im, "Ep. 2: la academia sin mí.", 90, 1105, 72, WHITE)

shot = Image.open(sys.argv[2]).convert("RGB").crop((0, 608, 1080, 1408))
ph = phone(shot, 560)
py = 1140
im.paste(ph, ((W - ph.width) // 2, py), ph)
tag(im, "Datos de ejemplo", 250, py + ph.height - 40, 44, rot=-5)

ys = max(1660, py + ph.height + 10)
write(im, "Adiós, cuaderno.", 90, ys, 96, WHITE)
write(im, "@itconectados", W - 330, ys, 44, (170, 170, 185), kind="kalam")

piece = torn_piece(page, TEAR)
im.paste(piece, (0, 0), piece)
im.convert("RGB").save(sys.argv[1], quality=92)
print("ok", py + ph.height)
