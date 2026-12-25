"""Adiós al cuaderno · la ferretería, inventario de fin de año (carrusel 1080x1350, 27-dic-2026).
Uso: python3 carrusel_ferreteria.py carpeta_salida carpeta_capturas"""
import sys, os
from PIL import Image, ImageDraw
from cuaderno import *

W, H = 1080, 1350
OUT, SHOTS = sys.argv[1], sys.argv[2]
X = MX + 40
os.makedirs(OUT, exist_ok=True)

_write = write
def write(im, text, *a, **k):   # el espacio final evita que se corte la inclinación de "?" y comillas
    x0, y0, x1, y1 = _write(im, text + " ", *a, **k)
    return x0, y0, x1 - 12, y1

def save(im, n):
    im.convert("RGB").save(os.path.join(OUT, f"{n:02d}.jpg"), quality=92)

# 01 portada
im = paper(W, H)
write(im, "Adiós al cuaderno · la ferretería", X, line_y(1), 56, RED)
write(im, "Inventario", X, line_y(3) + 20, 170)
write(im, "de fin de año.", X, line_y(5) + 20, 136)
write(im, "Tornillos: 198, 199, 200...", X, line_y(8), 80)
write(im, "\"Épale, ¿tienes teflón?\"", X + 40, line_y(9) + 30, 82, RED, rot=-2)
write(im, "Tornillos:", X, line_y(12), 80)
b = write(im, "201", X + 300, line_y(12), 80)
strike(im, b, seed=4)
write(im, "1, 2, 3...", X + 430, line_y(12), 80)
write(im, "pasa la hoja", X + 480, line_y(14) - 6, 66, RED, rot=4)
arrow(im, (X + 800, line_y(14) - 30), (X + 850, line_y(14) - 30))
save(im, 1)

# 02 lo que digo vs lo que hay
im = paper(W, H)
write(im, "Lo que digo yo", X, line_y(1), 88)
write(im, "y lo que hay:", X, line_y(2) + 20, 88, RED)
for k, (a, n, r) in enumerate([("Cinta aislante", "12", "0"), ("Cinta métrica", "10", "3"), ("Candados", "3", "17")]):
    y = line_y(5 + 2 * k)
    write(im, a, X, y, 84)
    b = write(im, n, X + 480, y, 90)
    strike(im, b, seed=k + 2)
    write(im, r, X + 640, y, 104, RED)
write(im, "¿17 candados?", X, line_y(12), 84)
b = write(im, "¿Desde cuándo?", X, line_y(13) + 16, 84)
underline(im, b[0], b[2], b[3] + 4)
save(im, 2)

# 03 por qué
im = paper(W, H)
write(im, "¿Por qué no cuadro?", X, line_y(1), 100)
rows = [("1. Se vendió", "y nadie me anotó."), ("2. Llegó mercancía", "y nadie la sumó."), ("3. \"Me llevo uno", "y lo anoto después\".")]
for k, (a, c) in enumerate(rows):
    y = line_y(4 + 3 * k)
    write(im, a, X, y, 88)
    write(im, c, X + 70, y + LINE + 8, 88, RED if k == 2 else INK)
write(im, "(nunca lo anotó)", X + 300, line_y(13) + 10, 76, RED, rot=-2)
save(im, 3)

def base(n, l1, l2):
    page = paper(W, H)
    write(page, l1, X, line_y(1), 80)
    write(page, l2, X, line_y(2) + 10, 80)
    strip = torn_piece(page, line_y(3) + 10, seed=n * 3)
    return Image.new("RGB", (W, H), DESK), strip

def screen_slide(n, shot, l1, l2, width=720, marks=()):
    im, strip = base(n, l1, l2)
    ph = phone(Image.open(os.path.join(SHOTS, shot)), width)
    py = line_y(3) + 60
    im.paste(ph, (W - ph.width - 36, py), ph)
    im.paste(strip, (0, 0), strip)
    ox, k, bez = W - width - 36, (width - 2 * int(width * 0.035)) / 390, int(width * 0.035)
    for (x0, y0, x1, y1) in marks:   # px css de la captura
        circle(im, (ox + bez + x0 * k, py + bez + y0 * k, ox + bez + x1 * k, py + bez + y1 * k), pad=16, width=7)
    tag(im, "Datos de ejemplo", 176, H - 90, 38, rot=-5)
    save(im, n)

screen_slide(4, "1-existencias.png", "Aquí cada producto", "sabe cuántos quedan.", width=670)
screen_slide(5, "2-mas-menos.png", "¿Llegó mercancía? Tocas el +", "y queda sumada.", width=690, marks=[(112, 288, 146, 322)])
screen_slide(6, "4-catalogo-agotado.png", "Lo agotado no se vende.", "Y tu cliente lo ve.", width=690)

# 07 aviso de poca existencia: tarjeta ampliada
im, strip = base(7, "Y te avisa antes", "de que se acabe.")
sh = Image.open(os.path.join(SHOTS, "3-poca-existencia.png")).convert("RGB")
cw = 940
sh = sh.resize((cw, int(sh.height * cw / sh.width)), Image.LANCZOS)
im.paste(sh, ((W - cw) // 2, 540), rounded(sh, 36))
im.paste(strip, (0, 0), strip)
write(im, "Compras lo que falta.", 110, 1160, 86, (240, 240, 244))
tag(im, "Datos de ejemplo", 760, 540 + sh.height + 14, 42, rot=-4)
save(im, 7)

# 08 cierre
im = paper(W, H)
write(im, "El otro diciembre", X, line_y(1), 84)
write(im, "no me cuentes a mí.", X, line_y(2) + 10, 84)
write(im, "Adiós,", X, line_y(6), 190)
b = write(im, "cuaderno.", X, line_y(9), 190)
underline(im, b[0], b[2], b[3] + 8, width=10)
write(im, "La ferretería", X, line_y(12), 76, RED)
write(im, "@itconectados", X, line_y(14), 66, (110, 110, 130), kind="kalam")
save(im, 8)
print("ok")
