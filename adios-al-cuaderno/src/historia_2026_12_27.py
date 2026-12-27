"""Historia 27-dic-2026: teaser HOY 7 PM del carrusel La ferretería (inventario de fin de año).
Uso: python3 historia_2026_12_27.py salida.jpg ../2026-12-27-ferreteria/capturas/3-poca-existencia.png"""
import sys
from PIL import Image, ImageDraw
from cuaderno import *

W, H = 1080, 1920
X = MX + 40
WHITE = (240, 240, 244)
TEAR = 1050

page = paper(W, H)
b = write(page, "Ojo, domingo:", X, line_y(1), 74, RED)
underline(page, b[0], b[2], b[3] + 10)
b = write(page, "HOY 7 PM", X + 20, line_y(4), 140)
circle(page, b, pad=26, width=7)

# tornillo dibujado a mano
d = ImageDraw.Draw(page)
sx, sy = 880, line_y(2) + 40
d.rectangle([sx - 42, sy, sx + 42, sy + 30], outline=INK, width=6)          # cabeza
d.line([(sx, sy + 4), (sx, sy + 26)], fill=INK, width=4)                      # ranura
d.line([(sx - 18, sy + 30), (sx - 18, sy + 150)], fill=INK, width=6)          # cuerpo
d.line([(sx + 18, sy + 30), (sx + 18, sy + 150)], fill=INK, width=6)
d.line([(sx - 18, sy + 150), (sx, sy + 185), (sx + 18, sy + 150)], fill=INK, width=6)
for k in range(6):                                                            # rosca
    yy = sy + 45 + k * 18
    d.line([(sx - 18, yy + 10), (sx + 18, yy)], fill=INK, width=4)

write(page, "Soy el cuaderno de una ferretería", X, line_y(6), 70)
write(page, "y hoy toca contar todo.", X, line_y(7), 80)
write(page, "Según yo: 12 cintas aislantes.", X, line_y(8), 74)
b = write(page, "En el estante: ninguna.", X, line_y(9), 80)
b2 = write(page, "¿Y quién se las llevó?", X + 40, line_y(10) + 6, 72, RED, rot=-2)

im = Image.new("RGB", (W, H), DESK)
write(im, "Esta noche me arrancan la hoja.", 90, 1140, 60, WHITE)
write(im, "Esto sí avisa antes:", 90, 1215, 60, WHITE)

src = Image.open(sys.argv[2]).convert("RGB")
shot = src.crop((50, 180, 1120, 580))  # filas Agotado / Quedan 3 + botón (sin el encabezado con emoji)
cw = 800
card = shot.resize((cw, int(shot.height * cw / shot.width)), Image.LANCZOS)
cx, cy = (W - cw) // 2, 1250
im.paste(card, (cx, cy), rounded(card, 34))
tag(im, "Datos de ejemplo", 790, cy + card.height + 4, 38, rot=-4)

ys = 1660
write(im, "Adiós, cuaderno.", 90, ys, 88, WHITE)
write(im, "@itconectados", W - 330, ys, 44, (170, 170, 185), kind="kalam")

piece = torn_piece(page, TEAR)
im.paste(piece, (0, 0), piece)
im.convert("RGB").save(sys.argv[1], quality=92)
print("ok", cy + card.height, ys)
