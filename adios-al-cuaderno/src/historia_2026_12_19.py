"""Historia 19-dic-2026: teaser HOY 7 PM del reel Ep. 1 (cuaderno de citas del consultorio).
Uso: python3 historia_2026_12_19.py salida.jpg frame_agenda.png (frame 13.5 s del reel Ep. 1)"""
import sys
from PIL import Image, ImageDraw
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
write(page, "Soy el cuaderno de citas", X, line_y(6), 92)
write(page, "de un consultorio.", X, line_y(7), 92)
write(page, "Lunes 8:00: Ana T. y Luisa G.", X, line_y(9), 80)
write(page, "¡a la misma hora!", X + 330, line_y(10) - 4, 74, RED, rot=3)

im = Image.new("RGB", (W, H), DESK)
write(im, "Esta noche me arrancan la hoja.", 90, 1105, 72, WHITE)

fr = Image.open(sys.argv[2]).convert("RGB")
shot = fr.crop((214, 600, 866, 1060))
ph = phone(shot, 600)
py = 1140
im.paste(ph, ((W - ph.width) // 2, py), ph)
tag(im, "Datos de ejemplo", 250, py + ph.height - 40, 44, rot=-5)

b = write(im, "Adiós, cuaderno.", 90, 1660, 96, WHITE)
write(im, "@itconectados", W - 330, 1660, 44, (170, 170, 185), kind="kalam")

piece = torn_piece(page, TEAR)
im.paste(piece, (0, 0), piece)
im.convert("RGB").save(sys.argv[1], quality=92)
print("ok")
