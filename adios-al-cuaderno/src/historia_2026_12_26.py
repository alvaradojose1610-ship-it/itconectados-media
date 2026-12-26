"""Historia 26-dic-2026: teaser HOY 7 PM del reel Mientras comes hallacas.
Uso: python3 historia_2026_12_26.py salida.jpg ../2026-12-26-hallacas/capturas/2-chat-pregunta.png"""
import sys
from PIL import Image, ImageDraw
from cuaderno import *

W, H = 1080, 1920
X = MX + 40
WHITE = (240, 240, 244)
TEAR = 1010

page = paper(W, H)
b = write(page, "Ojo, sábado:", X, line_y(1), 74, RED)
underline(page, b[0], b[2], b[3] + 10)
b = write(page, "HOY 7 PM", X + 20, line_y(4), 140)
circle(page, b, pad=26, width=7)

# hallaca dibujada a mano: hoja doblada amarrada con pabilo
d = ImageDraw.Draw(page)
gx, gy, gw, gh = 815, line_y(2) + 50, 175, 120
d.rectangle([gx, gy, gx + gw, gy + gh], outline=INK, width=6)
d.line([(gx + 18, gy + 14), (gx + gw - 18, gy + 14)], fill=INK, width=3)
d.line([(gx + 18, gy + gh - 14), (gx + gw - 18, gy + gh - 14)], fill=INK, width=3)
for fx in (gx + gw // 3, gx + 2 * gw // 3):
    d.line([(fx, gy - 8), (fx, gy + gh + 8)], fill=RED, width=5)
d.line([(gx - 8, gy + gh // 2), (gx + gw + 8, gy + gh // 2)], fill=RED, width=5)

write(page, "Soy el cuaderno de una", X, line_y(6), 80)
write(page, "venta de repuestos para motos.", X, line_y(7), 72)
write(page, "Esta noche me dejan en la", X, line_y(8), 80)
write(page, "gaveta y se van a comer hallacas.", X, line_y(9), 70)
b = write(page, "¿Quién anota los pedidos?", X, line_y(10), 80)

im = Image.new("RGB", (W, H), DESK)
write(im, "9:41 pm. La tienda en línea sí:", 90, 1110, 62, WHITE)

src = Image.open(sys.argv[2]).convert("RGB")
shot = src.crop((0, 420, 780, 975))  # pregunta del cliente + respuesta con el repuesto
ph = phone(shot, 580)
py = 1130
im.paste(ph, ((W - ph.width) // 2, py), ph)
tag(im, "Datos de ejemplo", 800, py + ph.height - 90, 40, rot=-5)

ys = 1660
write(im, "Adiós, cuaderno.", 90, ys, 88, WHITE)
write(im, "@itconectados", W - 330, ys, 44, (170, 170, 185), kind="kalam")

piece = torn_piece(page, TEAR)
im.paste(piece, (0, 0), piece)
im.convert("RGB").save(sys.argv[1], quality=92)
print("ok", py + ph.height, ys)
