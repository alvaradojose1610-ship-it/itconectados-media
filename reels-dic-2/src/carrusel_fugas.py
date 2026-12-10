import sys, os
sys.path.insert(0, "/home/user/itconectados-media/reels-dic/src")
import engine as E
from PIL import Image, ImageDraw

W, H = 1080, 1350
E.W, E.H = W, H
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
BG, PAPER, VIOLET, LIME, ORANGE, GREY = E.BG, E.PAPER, E.VIOLET, E.LIME, E.ORANGE, E.GREY
INK = (40, 42, 52)

FUGAS = [
    ("El fiado que nadie anotó", "Ventas a crédito que solo viven en la memoria de alguien.",
     "El saldo de cada cliente y su recordatorio por WhatsApp."),
    ("Precios viejos con la tasa nueva", "Vendes hoy al precio de ayer y la diferencia la pones tú.",
     "Precios en dólares que se pasan a bolívares con la tasa del día."),
    ("Inventario que no cuadra", "Falta mercancía y nadie sabe cuándo ni cómo.",
     "Cada entrada y salida registrada con fecha y usuario."),
    ("Ventas sin registrar", "Lo que se vende \"rapidito\" y nunca llega a la caja.",
     "Toda venta pasa por el sistema, desde el teléfono o la PC."),
    ("Clientes que no vuelven", "Compraron una vez y nadie los volvió a llamar.",
     "Lista de clientes sin compras recientes para escribirles."),
    ("Horas cuadrando caja", "Tu tiempo (y el del encargado) al final de cada día.",
     "Cierre de caja por método de pago con un clic."),
    ("Mercancía parada", "Dinero dormido en el estante que nadie mueve.",
     "Reporte de productos sin movimiento para rematarlos."),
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
    img.save(os.path.join(OUT, f"fugas_{n:02d}.jpg"), quality=93)


# 1 portada
img = base(True)
E.pill(img, "GUÁRDALO", W // 2, 230, 40, ORANGE, (255, 255, 255))
y = E.text_block(img, "7 fugas de dinero en tu negocio", 360, 128, PAPER, highlight="fugas dinero", maxw=940)
E.text_block(img, "que casi nadie revisa (y cómo taparlas)", y + 50, 56, GREY, fnt=E.FM, maxw=860)
E.text_block(img, "Desliza para ver las 7", H - 230, 44, LIME, fnt=E.FB)
footer(img, 1, True)
save(img, 1)

# 2-8 fugas
for i, (tit, fuga, tapon) in enumerate(FUGAS, start=1):
    img = base(False)
    d = ImageDraw.Draw(img)
    f = E.font(E.FB, 150)
    num = f"0{i}"
    d.text((70, 60), num, font=f, fill=VIOLET)
    E.text_block(img, tit, 270, 84, BG, maxw=940, center_x=W // 2)
    # tarjeta fuga
    E.card(img, (70, 560, W - 70, 820), (255, 255, 255))
    E.pill(img, "LA FUGA", 220, 610, 30, ORANGE, (255, 255, 255))
    E.text_block(img, fuga, 650, 50, INK, fnt=E.FM, maxw=860)
    # tarjeta tapón
    E.card(img, (70, 880, W - 70, 1160), LIME)
    E.pill(img, "CÓMO TAPARLA", 270, 930, 30, BG, (255, 255, 255))
    E.text_block(img, tapon, 970, 50, BG, fnt=E.FM, maxw=860)
    footer(img, i + 1, False)
    save(img, i + 1)

# 9 cierre
img = base(True)
y = E.text_block(img, "¿Cuántas fugas tiene tu negocio?", 300, 110, PAPER, highlight="fugas", maxw=940)
y = E.text_block(img, "Comenta FUGAS y te decimos cuál tapar primero", y + 70, 58, PAPER, fnt=E.FM, maxw=880,
                 highlight="fugas")
E.text_block(img, "Envíaselo a tu socio", y + 60, 50, GREY, fnt=E.FM)
E.pill(img, "@itconectados", W // 2, H - 260, 46, VIOLET, (255, 255, 255))
footer(img, 9, True)
save(img, 9)
print("ok")
