"""Historia 22-dic-2026: teaser HOY 7 PM del reel La hamburguesería (cuaderno de pedidos por delivery).
Uso: python3 historia_2026_12_22.py salida.jpg ../2026-12-22-hamburgueseria/capturas/06-pedido-por-validar.jpg"""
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
write(page, "Soy el cuaderno de pedidos", X, line_y(6), 84)
write(page, "de una hamburguesería.", X, line_y(7), 84)
b = write(page, "2 Doble Bacon", X, line_y(9), 80)
write(page, "¿pa' dónde?", b[2] + 24, line_y(9), 74, RED, rot=-4)
b = write(page, "Pago Móvil", X, line_y(10), 80)
write(page, "¿llegó?", b[2] + 30, line_y(10) - 4, 74, RED, rot=3)

im = Image.new("RGB", (W, H), DESK)
write(im, "Esta noche me cambian por esto.", 90, 1105, 66, WHITE)

src = Image.open(sys.argv[2]).convert("RGB")
shot = src.crop((0, 200, src.width, 200 + int(src.width * 0.70)))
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
