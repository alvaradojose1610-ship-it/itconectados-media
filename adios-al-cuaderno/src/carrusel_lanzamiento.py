import sys, os
from PIL import Image, ImageDraw
from cuaderno import *

W, H = 1080, 1350
OUT = sys.argv[1]
SHOTS = sys.argv[2]
os.makedirs(OUT, exist_ok=True)
X = MX + 40

def foot(im, n):
    write(im, "@itconectados", W - 330, H - 40, 46, (120, 120, 140), kind="kalam")
    write(im, f"{n}/8", X, H - 40, 46, (120, 120, 140), kind="kalam")

slides = []

# 1 portada
im = paper(W, H)
b = write(im, "Serie nueva", X, line_y(1), 70, RED, rot=2)
underline(im, b[0], b[2], b[3] + 4)
write(im, "Todo negocio", X, line_y(3), 150)
write(im, "venezolano", X, line_y(5), 150)
write(im, "tiene un", X, line_y(7), 150)
b = write(im, "cuaderno.", X, line_y(9), 170)
underline(im, b[0], b[2], b[3] + 4, width=9)
underline(im, b[0] + 20, b[2] - 10, b[3] + 22, width=7, seed=9)
write(im, "Y ya va siendo hora de despedirlo.", X, line_y(12), 72)
b = write(im, "desliza", W - 380, line_y(14), 64, RED)
arrow(im, (b[2] + 15, b[3] - 25), (b[2] + 110, b[3] - 25))
slides.append(im)

# 2 fiado
im = paper(W, H)
b = write(im, "El del fiado.", X, line_y(1), 120)
underline(im, b[0], b[2], b[3] + 6, color=INK)
b = write(im, "Sra. Carmen ....... 15$", X, line_y(4), 84)
strike(im, (b[2] - 70, b[1], b[2], b[3]))
write(im, "¿20$?", b[2] + 20, line_y(3) + 10, 76, RED, rot=6)
write(im, "El vecino del 4 ... \"mañana te pago\"", X, line_y(6), 74)
write(im, "(eso fue en agosto)", X + 340, line_y(7), 66, RED)
b = write(im, "Jhonny ........ ???", X, line_y(9), 84)
write(im, "preguntarle a mi mamá", X + 60, line_y(10), 66, RED, rot=-2)
write(im, "Total que me deben:", X, line_y(13), 84)
b = write(im, "ni idea", X + 560, line_y(13), 90, RED)
circle(im, b)
foot(im, 2)
slides.append(im)

# 3 citas
im = paper(W, H)
b = write(im, "El de las citas.", X, line_y(1), 120)
underline(im, b[0], b[2], b[3] + 6, color=INK)
b1 = write(im, "Martes 10:00 — Luisa", X, line_y(4), 84)
b2 = write(im, "Martes 10:00 — Luis", X, line_y(5), 84)
circle(im, (b1[0] + 10, b1[1], b1[0] + 230, b2[3]), pad=14)
write(im, "¡¿los dos?!", X + 380, line_y(6) + 5, 80, RED, rot=4)
b = write(im, "Miércoles 3:00 — Pedro", X, line_y(8), 84)
strike(im, b)
write(im, "no vino. tampoco avisó.", X + 40, line_y(9), 72, RED)
write(im, "Jueves — ¿quién era el de", X, line_y(11), 80)
write(im, "la muela? llamarlo (número?)", X, line_y(12), 80)
foot(im, 3)
slides.append(im)

# 4 caja
im = paper(W, H)
b = write(im, "El de la caja.", X, line_y(1), 120)
underline(im, b[0], b[2], b[3] + 6, color=INK)
write(im, "Ventas de hoy:", X, line_y(4), 84)
write(im, "145 + 38 + 22 =", X, line_y(5), 90)
b = write(im, "205", X + 500, line_y(5), 96)
strike(im, b)
write(im, "¿215?", X + 330, line_y(6) + 10, 90, RED, rot=4)
write(im, "En Bs a la tasa de...", X, line_y(8), 84)
b = write(im, "¿cuál tasa?", X + 300, line_y(9), 84, RED)
circle(im, b)
write(im, "Falta plata en la caja.", X, line_y(11), 84)
write(im, "O sobra. Depende de quién sumó.", X, line_y(12), 76, RED)
foot(im, 4)
slides.append(im)

# 5 confesión
im = paper(W, H)
write(im, "Hola.", X, line_y(2), 130)
b = write(im, "Yo soy ese cuaderno.", X, line_y(4), 120)
underline(im, b[0], b[2], b[3] + 6)
write(im, "Tengo café derramado,", X, line_y(7), 88)
write(im, "hojas arrancadas", X, line_y(8), 88)
write(im, "y la letra de tres personas.", X, line_y(9), 88)
write(im, "Y aun así, tu negocio", X, line_y(12), 96)
write(im, "depende de mí.", X, line_y(13), 96, RED)
# mancha de café: anillo plano
d = ImageDraw.Draw(im)
d.ellipse([760, 120, 990, 350], outline=(196, 160, 112), width=14)
foot(im, 5)
slides.append(im)

# 6 cansado
im = paper(W, H)
write(im, "Ya me cansé.", X, line_y(2), 140)
write(im, "Así que cada semana", X, line_y(5), 96)
write(im, "voy a soltar a un negocio.", X, line_y(6), 96)
write(im, "Le quitan su cuaderno", X, line_y(9), 90)
write(im, "y en mi lugar queda", X, line_y(10), 90)
b = write(im, "una pantalla de verdad.", X, line_y(11), 96, RED)
underline(im, b[0], b[2], b[3] + 4)
b = write(im, "Mira la primera", W - 640, line_y(14), 76, RED)
arrow(im, (b[2] + 15, b[3] - 28), (b[2] + 110, b[3] - 28))
foot(im, 6)
slides.append(im)

# 7 hoja arrancada + pantalla
page = paper(W, H)
write(page, "Esto es lo que va", X, line_y(1), 96)
write(page, "en mi lugar:", X, line_y(2), 96)
im = Image.new("RGB", (W, H), DESK)
shot = Image.open(os.path.join(SHOTS, "4-agenda-dueno.jpg"))
ph = phone(shot.crop((0, 0, 390, 560)), 500)
im.paste(ph, ((W - ph.width) // 2 + 90, 440), ph)
piece = torn_piece(page, 400, seed=4)
im.paste(piece, (0, 0), piece)
tag(im, "Datos de ejemplo", 250, 860, 44, rot=-6)
write(im, "Agenda de un consultorio: cada cita con su hora,", 50, H - 95, 54, (235, 235, 240))
write(im, "su depósito y quién la atiende.", 50, H - 35, 54, (235, 235, 240))
slides.append(im)

# 8 episodios + cierre
im = paper(W, H)
b = write(im, "Episodios", X, line_y(1), 110)
underline(im, b[0], b[2], b[3] + 6, color=INK)
write(im, "1. El consultorio", X, line_y(3), 90)
write(im, "(mañana, 7 pm)", X + 70, line_y(4), 66, RED, rot=-2)
write(im, "2. La academia", X, line_y(5), 90)
write(im, "3. La caja de la óptica", X, line_y(6), 90)
write(im, "4. ¿el tuyo?", X, line_y(7), 90, RED)
b = write(im, "Adiós, cuaderno.", X, line_y(10), 150)
underline(im, b[0], b[2], b[3] + 10, width=9)
write(im, "@itconectados", X, line_y(13), 70, (120, 120, 140), kind="kalam")
slides.append(im)

for i, s in enumerate(slides, 1):
    s.convert("RGB").save(os.path.join(OUT, f"{i:02d}.jpg"), quality=92)
print("ok", len(slides))
