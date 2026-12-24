"""Historia 24-dic-2026: teaser HOY 11 AM del carrusel "Carta al Niño Jesús" (del cuaderno).
Hoja completa, sin pantalla (el carrusel tampoco la usa). Estrella dibujada a mano.
Uso: python3 historia_2026_12_24.py salida.jpg"""
import sys, math, random
from PIL import Image, ImageDraw
from cuaderno import *

W, H = 1080, 1920
X = MX + 40

page = paper(W, H)

# estrella de cinco puntas a mano (trazo rojo, sin relleno)
d = ImageDraw.Draw(page)
rnd = random.Random(24)
cx, cy, R, r = 880, line_y(1) + 2, 54, 24
pts = []
for i in range(10):
    a = -math.pi / 2 + i * math.pi / 5
    k = (R if i % 2 == 0 else r) * (1 + rnd.uniform(-0.06, 0.06))
    pts.append((cx + k * math.cos(a), cy + k * math.sin(a)))
pts.append((pts[0][0] + 6, pts[0][1] + 4))
d.line(pts, fill=RED, width=7, joint="curve")

b = write(page, "Ojo, hoy es 24:", X, line_y(1), 74, RED)
underline(page, b[0], b[2], b[3] + 10, seed=12)
b = write(page, "HOY 11 AM", X + 40, line_y(4), 150)
circle(page, b, pad=16, width=7)

write(page, "Hoy no anoto fiados.", X, line_y(6), 84)
write(page, "Hoy le escribo al Niño Jesús.", X, line_y(7), 84)

b = write(page, "Lo que le pido:", X, line_y(9), 78)
underline(page, b[0], b[2], b[3] + 8, seed=3, color=INK, width=5)
write(page, "1. Que la caja cuadre sola.", X, line_y(11), 76)
write(page, "2. Que el \"ya te pagué\" sea verdad.", X, line_y(12), 72)
b = write(page, "3. Y para mí:", X, line_y(13), 76)
b1 = write(page, "vacaciones", b[2] + 24, line_y(13), 76)
strike(page, b1, seed=6)
write(page, "jubilarme.", X + 300, line_y(14) - 4, 82, RED, rot=-3)

write(page, "La carta completa sale a las 11.", X, line_y(16), 74)

write(page, "Adiós, cuaderno.", X, line_y(18), 100)
write(page, "@itconectados", W - 330, line_y(19) + 6, 44, (120, 120, 135), kind="kalam")

page.save(sys.argv[1], quality=92)
print("ok bottom", line_y(19) + 6)
