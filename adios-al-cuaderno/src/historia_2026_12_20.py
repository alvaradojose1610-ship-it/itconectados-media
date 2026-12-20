"""Historia 20-dic-2026: teaser HOY 7 PM del reel "Confesiones de un cuaderno".
Hoja completa (sin pantalla: la pantalla se guarda para el reel). Mancha de café dibujada a mano.
Uso: python3 historia_2026_12_20.py salida.jpg"""
import sys, math, random
from PIL import Image, ImageDraw
from cuaderno import *

W, H = 1080, 1920
X = MX + 40
COFFEE = (176, 128, 86)

page = paper(W, H)

# mancha de café: aro irregular (sin degradado)
d = ImageDraw.Draw(page)
rnd = random.Random(7)
cx, cy, r = 990, 860, 96
pts = []
for i in range(73):
    a = 2 * math.pi * i / 72
    k = r * (1 + 0.035 * math.sin(a * 5) + rnd.uniform(-0.012, 0.012))
    pts.append((cx + k * math.cos(a), cy + k * math.sin(a)))
d.line(pts, fill=COFFEE, width=9, joint="curve")
d.arc([cx - r + 14, cy - r + 14, cx + r - 14, cy + r - 14], 200, 330, fill=COFFEE, width=4)

b = write(page, "Nota para hoy:", X, line_y(1), 74, RED)
underline(page, b[0], b[2], b[3] + 10)
b = write(page, "HOY 7 PM", X + 60, line_y(4), 160)
circle(page, b, pad=16, width=7)

write(page, "Esta noche confieso todo.", X, line_y(6), 86)

write(page, "1. Esa mancha es café", X, line_y(8), 80)
write(page, "de hace tres semanas.", X + 48, line_y(9), 80)

b = write(page, "2. Ese 7 también es un 1.", X, line_y(11), 80)
write(page, "(o al revés, nadie sabe)", X + 170, line_y(12) - 4, 66, RED, rot=2)

write(page, "3. La suma del día:", X, line_y(14), 80)
b1 = write(page, "$340", X + 48, line_y(15), 80)
strike(page, b1, seed=4)
b2 = write(page, "$310", b1[2] + 40, line_y(15), 80)
strike(page, b2, seed=9)
write(page, "¿$325?", b2[2] + 40, line_y(15), 80, RED, rot=-3)

write(page, "Adiós, cuaderno.", X, line_y(18), 100)
write(page, "@itconectados", W - 330, line_y(19) + 6, 44, (120, 120, 135), kind="kalam")

page.save(sys.argv[1], quality=92)
print("ok")
