import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine as E
from PIL import Image, ImageDraw

W, H = 1080, 1350
E.W, E.H = W, H
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
BG, PAPER, VIOLET, LIME, ORANGE, GREY = E.BG, E.PAPER, E.VIOLET, E.LIME, E.ORANGE, E.GREY
INK = (40, 42, 52)

# (título, por qué importa, proyecto real donde lo hicimos)
COSAS = [
    ("Que se vea bien en el celular", "Tu cliente te busca desde el teléfono, a la hora que sea.",
     "GPar: catálogo web pensado para el celular."),
    ("Un buscador de verdad", "Que encuentre lo que busca sin tener que escribirte.",
     "GPar: buscador por código, producto o marca."),
    ("Pedir cotización desde la web", "Arma su lista y te la envía. Tú respondes con precio y entrega.",
     "GPar: arma tu lista y te cotizamos."),
    ("Formas de pago a la vista", "Que no tenga que preguntar \"¿aceptan Zelle?\" por WhatsApp.",
     "Tío Jaime: divisas, Zelle y Cashea en cada mueble."),
    ("Disponibilidad clara", "Saber si hay en tienda o si se hace a pedido, y cuánto tarda.",
     "Tío Jaime: disponible por tienda o hecho a pedido."),
    ("Catálogo con sus modelos", "Cada tipo de producto con su foto y sus modelos, ordenado.",
     "Encajas: cada tipo de caja con sus modelos."),
    ("Fotos reales de tu equipo", "Nada de fotos de banco: tu gente y tu local dan confianza.",
     "Encajas: fotos de su equipo y su planta."),
]


def base(dark):
    img = Image.new("RGB", (W, H), BG if dark else PAPER)
    d = ImageDraw.Draw(img)
    col = (28, 31, 40) if dark else (228, 227, 222)
    for x in range(0, W, 60):
        d.line([(x, 0), (x, H)], fill=col, width=1)
    for y in range(0, H, 60):
        d.line([(0, y), (W, y)], fill=col, width=1)
    return img


def footer(img, n, dark):
    d = ImageDraw.Draw(img)
    f = E.font(E.FM, 30)
    c = GREY if dark else (120, 122, 135)
    d.text((70, H - 80), "@itconectados", font=f, fill=c)
    t = f"{n}/9"
    d.text((W - 70 - f.getlength(t), H - 80), t, font=f, fill=c)


def save(img, n):
    img.save(os.path.join(OUT, f"web_{n:02d}.jpg"), quality=93)


# 1 portada
img = base(True)
E.pill(img, "GUÁRDALO", W // 2, 230, 40, ORANGE, (255, 255, 255))
y = E.text_block(img, "7 cosas que tu página web debe hacer por ti", 330, 104, PAPER,
                 highlight="página web", maxw=960, line_gap=1.2)
E.text_block(img, "Sacadas de webs reales que hicimos en Venezuela", y + 40, 50, GREY,
             fnt=E.FM, maxw=860)
E.text_block(img, "Desliza para ver las 7", H - 230, 44, LIME, fnt=E.FB)
footer(img, 1, True)
save(img, 1)

for i, (tit, por, real) in enumerate(COSAS, start=1):
    img = base(False)
    d = ImageDraw.Draw(img)
    f = E.font(E.FB, 150)
    d.text((70, 60), f"0{i}", font=f, fill=VIOLET)
    E.text_block(img, tit, 290, 84, BG, maxw=940, line_gap=1.18)
    E.card(img, (70, 560, W - 70, 820), (255, 255, 255))
    E.pill(img, "POR QUÉ", 210, 610, 30, ORANGE, (255, 255, 255))
    E.text_block(img, por, 650, 50, INK, fnt=E.FM, maxw=860)
    E.card(img, (70, 880, W - 70, 1160), LIME)
    E.pill(img, "PROYECTO REAL", 280, 930, 30, BG, (255, 255, 255))
    E.text_block(img, real, 975, 50, BG, fnt=E.FM, maxw=860)
    footer(img, i + 1, False)
    save(img, i + 1)

img = base(True)
y = E.text_block(img, "¿Cuántas de las 7 tiene tu web?", 300, 110, PAPER, highlight="7", maxw=940,
                 line_gap=1.2)
y = E.text_block(img, "Comenta WEB y te decimos qué le falta a la tuya", y + 70, 58, PAPER, fnt=E.FM,
                 maxw=880, highlight="web")
E.text_block(img, "Envíaselo a quien te está haciendo la página", y + 60, 50, GREY, fnt=E.FM, maxw=860)
E.pill(img, "@itconectados", W // 2, H - 260, 46, VIOLET, (255, 255, 255))
footer(img, 9, True)
save(img, 9)
print("ok")
