"""Adiós al cuaderno · Carta al Niño Jesús (carrusel 1080x1350, 24-dic-2026).
Uso: python3 carrusel_carta_nino_jesus.py carpeta_salida"""
import sys, os
from PIL import Image, ImageDraw
from cuaderno import *

W, H = 1080, 1350
OUT = sys.argv[1]
X = MX + 40
GREY = (110, 110, 130)
os.makedirs(OUT, exist_ok=True)

def save(im, n):
    im.convert("RGB").save(os.path.join(OUT, f"{n:02d}.jpg"), quality=92)

# 01
im = paper(W, H)
write(im, "Adiós al cuaderno · 24 de diciembre", X, line_y(1), 56, RED)
write(im, "Querido Niño Jesús:", X, line_y(3), 112)
write(im, "Soy el cuaderno de un negocio.", X, line_y(6), 80)
write(im, "Este año me porté bien", X, line_y(7) + 10, 80)
write(im, "(casi siempre)", X + 380, line_y(8) + 20, 72, RED, rot=-3)
write(im, "y hoy te escribo con mi", X, line_y(10) + 10, 80)
b = write(im, "mejor letra.", X, line_y(11) + 20, 80)
underline(im, b[0], b[2], b[3] + 6)
write(im, "pasa la hoja", X + 480, line_y(14) - 6, 66, RED, rot=4)
arrow(im, (X + 820, line_y(14) - 30), (X + 870, line_y(14) - 30))
save(im, 1)

# 02
im = paper(W, H)
write(im, "Para el negocio te pido:", X, line_y(1), 92)
write(im, "1. Que la caja cuadre sola,", X, line_y(4), 78)
write(im, "sin sumar a las 11 de la noche.", X + 50, line_y(5) + 10, 70)
write(im, "2. Que el que dice \"ya te pagué\"", X, line_y(7), 78)
b = write(im, "de verdad haya pagado.", X + 50, line_y(8) + 10, 70)
write(im, "3. Que las citas no se pisen", X, line_y(10), 78)
write(im, "y que el que no viene, avise.", X + 50, line_y(11) + 10, 70)
write(im, "(la lista sigue)", X + 400, line_y(13) + 10, 66, RED, rot=-2)
save(im, 2)

# 03
im = paper(W, H)
write(im, "4. Que los precios se pongan", X, line_y(1), 78)
write(im, "al día con la tasa, sin calculadora.", X + 50, line_y(2) + 10, 60)
write(im, "5. Que el cliente que escribe", X, line_y(4), 78)
write(im, "a medianoche tenga respuesta.", X + 50, line_y(5) + 10, 70)
write(im, "6. Que no se venda dos veces", X, line_y(7), 78)
write(im, "lo último que queda.", X + 50, line_y(8) + 10, 70)
b = write(im, "7. Que el dueño cene en paz", X, line_y(10), 78)
b = write(im, "esta noche.", X + 50, line_y(11) + 10, 84)
underline(im, b[0], b[2], b[3] + 6, seed=12)
save(im, 3)

# 04
im = paper(W, H)
write(im, "Y para mí,", X, line_y(1), 96)
write(im, "una sola cosa:", X, line_y(2) + 20, 96)
b = write(im, "la jubilación.", X, line_y(6), 150)
underline(im, b[0], b[2], b[3] + 10, width=10)
write(im, "Llevo años guardando", X, line_y(10), 80)
write(im, "todo lo que el negocio sabe.", X, line_y(11) + 10, 80)
write(im, "Ya me toca descansar.", X, line_y(13) + 10, 84, RED, rot=-2)
save(im, 4)

# 05
im = paper(W, H)
write(im, "Posdata:", X, line_y(1), 96, RED)
write(im, "Si me traen una pantalla", X, line_y(4), 84)
write(im, "que haga todo eso,", X, line_y(5) + 10, 84)
b = write(im, "prometo no ponerme celoso.", X, line_y(7), 80)
write(im, "Bueno... un poquito.", X + 160, line_y(9) + 10, 80, RED, rot=-3)
write(im, "Pero que guarde bien mis números,", X, line_y(12), 68)
write(im, "que algunos me costaron mucho.", X, line_y(13) + 10, 68)
save(im, 5)

# 06
im = paper(W, H)
write(im, "Feliz Navidad.", X, line_y(1), 110)
write(im, "Con cariño, el cuaderno.", X, line_y(3), 76, RED, rot=-2)
write(im, "Adiós,", X, line_y(7), 190)
b = write(im, "cuaderno.", X, line_y(10), 190)
underline(im, b[0], b[2], b[3] + 8, width=10)
write(im, "@itconectados", X, line_y(14), 66, GREY, kind="kalam")
save(im, 6)
print("ok")
