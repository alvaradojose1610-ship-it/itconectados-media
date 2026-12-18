"""Adiós al cuaderno · Ep. 2: el cuaderno de la academia (carrusel 1080x1350, 21-dic-2026).
Uso: python3 carrusel_ep2_academia.py carpeta_salida carpeta_capturas"""
import sys, os
from PIL import Image, ImageDraw
from cuaderno import *

W, H = 1080, 1350
OUT, SHOTS = sys.argv[1], sys.argv[2]
X = MX + 40
os.makedirs(OUT, exist_ok=True)

def check(im, x, y, color=INK, s=34):
    d = ImageDraw.Draw(im)
    d.line([(x, y - s * 0.3), (x + s * 0.35, y + s * 0.15), (x + s, y - s * 0.8)], fill=color, width=7, joint="curve")

def save(im, n):
    im.convert("RGB").save(os.path.join(OUT, f"{n:02d}.jpg"), quality=92)

# 01 portada
im = paper(W, H)
write(im, "Adiós al cuaderno · Ep. 2", X, line_y(1), 64, RED)
write(im, "Soy el cuaderno", X, line_y(3), 120)
write(im, "de la academia.", X, line_y(5), 120)
write(im, "Mensualidad de noviembre:", X, line_y(8), 78)
b = write(im, "Lucas — pagó (creo)", X + 30, line_y(9) + 10, 76)
b = write(im, "Gabriel — ¿?", X + 30, line_y(10) + 20, 76)
circle(im, (b[2] - 50, b[1], b[2], b[3]), pad=16)
write(im, "Camila — \"ya te transferí\"", X + 30, line_y(12), 76)
write(im, "pasa la hoja", X + 480, line_y(14) - 6, 66, RED, rot=4)
arrow(im, (X + 820, line_y(14) - 30), (X + 870, line_y(14) - 30))
save(im, 1)

# 02 los pagos
im = paper(W, H)
write(im, "Mi trabajo:", X, line_y(1), 92)
write(im, "saber quién pagó.", X, line_y(2) + 10, 92)
write(im, "Pago móvil de \"la mamá de alguien\".", X, line_y(5), 66)
b = write(im, "Zelle sin nombre: $30", X, line_y(6) + 10, 74)
write(im, "¿de quién es?", X + 330, line_y(7) + 20, 70, RED, rot=-3)
b = write(im, "Gabriel debe $30", X, line_y(9) + 10, 78)
strike(im, b, seed=4)
write(im, "¿o ya pagó en efectivo?", X + 60, line_y(10) + 20, 74, RED)
write(im, "Y a fin de mes me preguntan", X, line_y(13), 72)
write(im, "cuánto entró. Y yo no sé.", X, line_y(14) + 6, 72)
save(im, 2)

# 03 la asistencia
im = paper(W, H)
write(im, "También llevo la asistencia.", X, line_y(1), 80)
write(im, "Fútbol Sub-12, martes:", X, line_y(3), 76, RED)
for i, (n, ok) in enumerate([("Daniel", True), ("Diego", True), ("Santiago", None), ("Valentina", True)]):
    yb = line_y(4 + i) + 14
    write(im, n, X + 60, yb, 76)
    if ok:
        check(im, X + 420, yb - 22)
    else:
        write(im, "¿faltó o justificó?", X + 340, yb, 68, RED, rot=-2)
b = write(im, "La hoja se mojó en la cancha.", X, line_y(10), 74)
write(im, "(la del jueves no se lee)", X + 160, line_y(11) + 10, 70, RED, rot=2)
write(im, "¿Y los recibos? A mano.", X, line_y(13), 80)
b = write(im, "Cuando me acuerdo.", X + 120, line_y(14) + 6, 80)
underline(im, b[0], b[2], b[3] + 6)
save(im, 3)

# 04-07 pantallas
def screen_slide(n, shot, l1, l2, crop_top=0, crop_h=1150):
    page = paper(W, H)
    write(page, l1, X, line_y(1), 76)
    write(page, l2, X, line_y(2) + 10, 76)
    write(page, "(la hoja ya se arrancó)", X + 300, line_y(3) + 18, 56, RED, rot=-2)
    strip = torn_piece(page, line_y(3) + 58, seed=n * 3)
    im = Image.new("RGB", (W, H), DESK)
    shot_im = Image.open(os.path.join(SHOTS, shot)).convert("RGB").crop((0, crop_top, 1080, crop_top + crop_h))
    ph = phone(shot_im, 640)
    py = line_y(3) + 110
    im.paste(ph, (W - ph.width - 130, py), ph)
    im.paste(strip, (0, 0), strip)
    tag(im, "Datos de ejemplo", 165, H - 110, 40, rot=-6)
    save(im, n)

screen_slide(4, "fin_cxc.png", "Ahora se ve al momento", "quién debe y cuánto.", crop_top=380, crop_h=1150)
screen_slide(5, "asist.png", "La asistencia se pasa", "con un toque por niño.", crop_top=0, crop_h=1150)
screen_slide(6, "rep_pagos.png", "El representante reporta", "su pago desde el celular.", crop_top=0, crop_h=1150)
screen_slide(7, "fin_aprobado.png", "Lo apruebas", "y el recibo sale solo.", crop_top=0, crop_h=1150)

# 08 cierre
im = paper(W, H)
write(im, "A mí me tocaba adivinar.", X, line_y(1), 80)
write(im, "Ahora la academia lo sabe al momento.", X, line_y(2) + 10, 62)
write(im, "Adiós,", X, line_y(6), 190)
b = write(im, "cuaderno.", X, line_y(9), 190)
underline(im, b[0], b[2], b[3] + 8, width=10)
write(im, "Ep. 2: la academia", X, line_y(12), 76, RED)
write(im, "@itconectados", X, line_y(14), 66, (110, 110, 130), kind="kalam")
save(im, 8)
print("ok")
