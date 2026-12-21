"""Adiós al cuaderno · la tienda de ropa (carrusel 1080x1350, 23-dic-2026).
Uso: python3 carrusel_tienda_ropa.py carpeta_salida carpeta_capturas"""
import sys, os
from PIL import Image, ImageDraw
from cuaderno import *

W, H = 1080, 1350
OUT, SHOTS = sys.argv[1], sys.argv[2]
X = MX + 40
os.makedirs(OUT, exist_ok=True)

def save(im, n):
    im.convert("RGB").save(os.path.join(OUT, f"{n:02d}.jpg"), quality=92)

# 01 portada
im = paper(W, H)
write(im, "Adiós al cuaderno · la tienda de ropa", X, line_y(1), 56, RED)
write(im, "Soy el cuaderno", X, line_y(3), 120)
write(im, "de una tienda de ropa.", X, line_y(5), 104)
write(im, "Blusa de lino:", X, line_y(8), 82)
write(im, "S — 2     M — 1", X + 40, line_y(9) + 10, 80)
b = write(im, "L — ¿?", X + 40, line_y(10) + 20, 80)
circle(im, (b[0] + int(text_w("L — ", 80)), b[1], b[2], b[3]), pad=14)
write(im, "¿y la blanca? ¿quedaba?", X + 40, line_y(12), 76, RED, rot=-2)
write(im, "pasa la hoja", X + 480, line_y(14) - 6, 66, RED, rot=4)
arrow(im, (X + 820, line_y(14) - 30), (X + 870, line_y(14) - 30))
save(im, 1)

# 02 diciembre
im = paper(W, H)
write(im, "Es diciembre.", X, line_y(1), 100)
write(im, "Y el WhatsApp no para:", X, line_y(2) + 20, 84)
write(im, "\"¿Hay talla M?\"", X + 40, line_y(5), 84)
write(im, "\"¿Y en beige?\"", X + 40, line_y(6) + 10, 84)
write(im, "\"¿Y en blanco?\"", X + 40, line_y(7) + 20, 84)
write(im, "Yo reviso. Tú respondes.", X, line_y(10), 80)
write(im, "Y ella ya le compró", X, line_y(12), 80, RED, rot=-1)
b = write(im, "a otra tienda.", X + 120, line_y(13) + 10, 80, RED, rot=-1)
underline(im, b[0], b[2], b[3] + 6)
save(im, 2)

# 03 lo peor
im = paper(W, H)
write(im, "Y lo peor:", X, line_y(1), 100)
b = write(im, "Blusa blanca talla L — 1", X, line_y(4), 84)
strike(im, b, seed=6)
write(im, "vendida en la tienda...", X + 40, line_y(5) + 10, 78, RED)
write(im, "...y vendida por Instagram.", X + 40, line_y(6) + 20, 78, RED)
write(im, "La misma blusa. Dos veces.", X, line_y(9), 86)
write(im, "Una clienta se quedó", X, line_y(12), 80)
b = write(im, "sin blusa (y sin regalo).", X, line_y(13) + 10, 80)
underline(im, b[0], b[2], b[3] + 6, seed=9)
save(im, 3)

def screen_slide(n, shot, l1, l2, width=640, anchor="top"):
    page = paper(W, H)
    write(page, l1, X, line_y(1), 76)
    write(page, l2, X, line_y(2) + 10, 76)
    write(page, "(la hoja ya se arrancó)", X + 300, line_y(3) + 18, 56, RED, rot=-2)
    strip = torn_piece(page, line_y(3) + 58, seed=n * 3)
    im = Image.new("RGB", (W, H), DESK)
    shot_im = Image.open(os.path.join(SHOTS, shot)).convert("RGB")
    ph = phone(shot_im, width)
    maxh = H - (line_y(3) + 110) - 40
    if ph.height > maxh:
        keep = int(shot_im.height * maxh / ph.height)
        box = (0, 0, shot_im.width, keep) if anchor == "top" else (0, shot_im.height - keep, shot_im.width, shot_im.height)
        ph = phone(shot_im.crop(box), width)
    py = line_y(3) + 110
    im.paste(ph, (W - ph.width - 110, py), ph)
    im.paste(strip, (0, 0), strip)
    tag(im, "Datos de ejemplo", 165, H - 110, 40, rot=-6)
    save(im, n)

screen_slide(4, "blusa-talla-color.jpg", "La clienta elige talla y color.", "Lo agotado sale tachado.", anchor="bottom")
screen_slide(5, "blusa-disponibles.jpg", "Y ve cuántas quedan", "antes de escribirte.", anchor="bottom")
screen_slide(6, "pedido-por-validar.jpg", "El pedido llega con talla,", "color y su pago por validar.", width=700)
screen_slide(7, "avisar-whatsapp.jpg", "Lo despachas y le avisas", "por WhatsApp con un toque.", width=700)

# 08 cierre
im = paper(W, H)
write(im, "Lo que no hay, ya no se vende.", X, line_y(1), 74)
write(im, "Lo que hay, se vende solo.", X, line_y(2) + 10, 74)
write(im, "Adiós,", X, line_y(6), 190)
b = write(im, "cuaderno.", X, line_y(9), 190)
underline(im, b[0], b[2], b[3] + 8, width=10)
write(im, "La tienda de ropa", X, line_y(12), 76, RED)
write(im, "@itconectados", X, line_y(14), 66, (110, 110, 130), kind="kalam")
save(im, 8)
print("ok")
