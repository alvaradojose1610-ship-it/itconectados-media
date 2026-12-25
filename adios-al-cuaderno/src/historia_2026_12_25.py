"""Historia 25-dic-2026: teaser HOY 7 PM del carrusel El amigo secreto del mostrador.
Uso: python3 historia_2026_12_25.py salida.jpg ../2026-12-25-amigo-secreto/capturas/panel-burgerlab.png"""
import sys
from PIL import Image, ImageDraw
from cuaderno import *

W, H = 1080, 1920
X = MX + 40
WHITE = (240, 240, 244)
TEAR = 1010

page = paper(W, H)
b = write(page, "Nota para hoy:", X, line_y(1), 74, RED)
underline(page, b[0], b[2], b[3] + 10)
b = write(page, "HOY 7 PM", X + 20, line_y(4), 140)
circle(page, b, pad=26, width=7)

# regalito dibujado a mano
d = ImageDraw.Draw(page)
gx, gy, gw, gh = 830, line_y(2) + 40, 150, 130
d.rectangle([gx, gy, gx + gw, gy + gh], outline=INK, width=6)
d.line([(gx + gw // 2, gy), (gx + gw // 2, gy + gh)], fill=RED, width=6)
d.line([(gx, gy + gh // 2 - 10), (gx + gw, gy + gh // 2 - 10)], fill=RED, width=5)
d.ellipse([gx + gw // 2 - 62, gy - 40, gx + gw // 2 - 4, gy], outline=RED, width=6)
d.ellipse([gx + gw // 2 + 4, gy - 40, gx + gw // 2 + 62, gy], outline=RED, width=6)

write(page, "Anoche jugamos al amigo", X, line_y(6), 80)
write(page, "secreto en el mostrador.", X, line_y(7), 80)
write(page, "Calculadora: pilas nuevas.", X, line_y(8), 80)
write(page, "¿Y a mí, el cuaderno?", X, line_y(9), 80)
b = write(page, "Me tocó", X, line_y(10), 80)
write(page, "un reemplazo.", b[2] + 22, line_y(10) - 2, 84, RED, rot=3)

im = Image.new("RGB", (W, H), DESK)
write(im, "Mi reemplazo suma solo:", 90, 1110, 66, WHITE)

src = Image.open(sys.argv[2]).convert("RGB")
shot = src.crop((34, 146, 748, 574))  # tarjeta "Vendido hoy" (sin el encabezado)
ph = phone(shot, 700)
py = 1140
im.paste(ph, ((W - ph.width) // 2, py), ph)
tag(im, "Datos de ejemplo", 770, py + ph.height - 40, 42, rot=-5)

ys = 1648
write(im, "Adiós, cuaderno.", 90, ys, 88, WHITE)
write(im, "@itconectados", W - 330, ys, 44, (170, 170, 185), kind="kalam")

piece = torn_piece(page, TEAR)
im.paste(piece, (0, 0), piece)
im.convert("RGB").save(sys.argv[1], quality=92)
print("ok", py + ph.height, ys)
