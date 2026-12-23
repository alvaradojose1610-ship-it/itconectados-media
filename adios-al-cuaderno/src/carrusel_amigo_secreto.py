"""Adiós al cuaderno · El amigo secreto del mostrador (carrusel 1080x1350, 25-dic-2026).
Uso: python3 carrusel_amigo_secreto.py carpeta_salida carpeta_capturas"""
import sys, os
from PIL import Image, ImageDraw
from cuaderno import *

W, H = 1080, 1350
OUT, SHOTS = sys.argv[1], sys.argv[2]
X = MX + 40
GREY = (110, 110, 130)
os.makedirs(OUT, exist_ok=True)

def save(im, n):
    im.convert("RGB").save(os.path.join(OUT, f"{n:02d}.jpg"), quality=92)

def gift(im, x, y, w, h, color=INK, width=6):
    """Regalo dibujado a bolígrafo."""
    d = ImageDraw.Draw(im)
    for i, (p, q) in enumerate([((x, y), (x + w, y)), ((x + w, y), (x + w, y + h)), ((x + w, y + h), (x, y + h)), ((x, y + h), (x, y))]):
        scribble_line(d, p, q, color, width, 20 + i)
    scribble_line(d, (x + w / 2, y), (x + w / 2, y + h), RED, width, 31)
    scribble_line(d, (x, y + h * 0.45), (x + w, y + h * 0.45), RED, width, 32)
    r = w * 0.2
    d.ellipse([x + w / 2 - 2 * r, y - r * 1.3, x + w / 2, y], outline=RED, width=width)
    d.ellipse([x + w / 2, y - r * 1.3, x + w / 2 + 2 * r, y], outline=RED, width=width)

# 01 portada
im = paper(W, H)
write(im, "Adiós al cuaderno · 25 de diciembre", X, line_y(1), 56, RED)
write(im, "El amigo secreto", X, line_y(3) + 10, 126)
b = write(im, "del mostrador.", X, line_y(5) + 10, 126)
underline(im, b[0], b[2], b[3] + 4, width=9)
write(im, "Anoche, cuando cerraste,", X, line_y(8), 78)
write(im, "jugamos: la calculadora,", X, line_y(9) + 10, 78)
write(im, "el bolígrafo, la caja,", X, line_y(10) + 20, 78)
write(im, "el WhatsApp y yo,", X, line_y(11) + 30, 78)
write(im, "el cuaderno.", X, line_y(12) + 40, 78)
gift(im, 790, line_y(10) + 60, 190, 170)
write(im, "pasa la hoja", X + 480, line_y(15) - 20, 62, RED, rot=4)
arrow(im, (X + 800, line_y(15) - 44), (X + 850, line_y(15) - 44))
save(im, 1)

def turn(n, who, what, size, lines, punch, seed):
    im = paper(W, H)
    write(im, who, X, line_y(1) + 10, 88)
    b = write(im, what, X, line_y(4), size, RED)
    underline(im, b[0], b[2], b[3] + 4, seed=seed, color=INK)
    for i, t in enumerate(lines):
        write(im, t, X, line_y(7 + i) + 10 * i, 82)
    write(im, punch, X + 60, line_y(12), 80, RED, rot=-2)
    save(im, n)

turn(2, "A la calculadora le tocaron", "pilas nuevas.", 150,
     ["Lleva desde octubre", "sin marcar el 8.", "Por eso no daba la cuenta."], "(ves que no era yo)", 5)
turn(3, "Al bolígrafo le tocó", "un cordón.", 160,
     ["Para que los clientes", "no se lo lleven más."], "Se lo llevaron con cordón.", 8)
turn(4, "A la caja le tocaron", "billetes de $1.", 144,
     ["¡Por fin hay vuelto!", "Lloró de la emoción."], "Duraron hasta las 9 am.", 11)

# 05 WhatsApp
im = paper(W, H)
write(im, "Al WhatsApp le tocó", X, line_y(1) + 10, 88)
b = write(im, "un día de paz.", X, line_y(4), 150, RED)
underline(im, b[0], b[2], b[3] + 4, seed=14, color=INK)
for i, t in enumerate(["\"Hola, ¿precio?\" ", "\"¿Precio?\" ", "\"¿Están abiertos?\" ", "\"¿Hola?\" "]):
    write(im, t, X + (40 if i % 2 == 0 else 300), line_y(7 + i) + 8 * i, 80)
write(im, "Duró cuatro minutos.", X + 60, line_y(13), 76, RED, rot=-2)
save(im, 5)

# 06 el regalo del cuaderno
page = paper(W, H)
write(page, "¿Y a mí? A mí me tocó", X, line_y(1), 84)
b = write(page, "un reemplazo.", X, line_y(2) + 40, 120, RED)
strip = torn_piece(page, line_y(3) + 70, seed=18)
im = Image.new("RGB", (W, H), DESK)
shot = Image.open(os.path.join(SHOTS, "panel-burgerlab.png")).convert("RGB")
ph = phone(shot.crop((0, 0, shot.width, 590)), 700)
py = line_y(3) + 130
im.paste(ph, ((W - ph.width) // 2, py), ph)
im.paste(strip, (0, 0), strip)
y2 = py + ph.height
tag(im, "Datos de ejemplo", 300, y2 + 20, 44)
write(im, "Suma el día sola, en $ y en Bs.", 130, y2 + 150, 72, (240, 240, 244))
save(im, 6)

# 07 cierre
im = paper(W, H)
write(im, "Feliz Navidad.", X, line_y(1) + 10, 116)
write(im, "De parte de todo el mostrador.", X, line_y(3), 74, RED, rot=-1)
write(im, "Adiós,", X, line_y(7), 190)
b = write(im, "cuaderno.", X, line_y(10), 190)
underline(im, b[0], b[2], b[3] + 8, width=10)
write(im, "@itconectados", X, line_y(14), 66, GREY, kind="kalam")
save(im, 7)
print("ok")
