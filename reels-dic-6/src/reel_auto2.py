import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *

# Serie "¿Se puede automatizar?" Ep. 2: cambiar todos los precios con la tasa del día

ROWS = [("Producto A", "$ 12,00"), ("Producto B", "$ 35,50"), ("Producto C", "$ 8,90")]


def price_card(img, t, y0=1130):
    card(img, (120, y0, 960, y0 + 470), PAPER)
    d = ImageDraw.Draw(img)
    fh = font(FB, 40)
    d.text((165, y0 + 35), "Lista de precios", font=fh, fill=BG)
    fs = font(FM, 26)
    tag = "Datos de ejemplo"
    d.text((915 - fs.getlength(tag), y0 + 46), tag, font=fs, fill=(120, 122, 135))
    f = font(FM, 42)
    fb = font(FB, 42)
    for i, (n, usd) in enumerate(ROWS):
        y = y0 + 125 + i * 105
        d.text((165, y), n, font=f, fill=BG)
        d.text((470, y), usd, font=fb, fill=BG)
        bs = "Bs ¿?"
        bx = 915 - fb.getlength(bs)
        d.text((bx, y), bs, font=fb, fill=RED)
        # tachado que aparece fila por fila
        a = ease_out((t - 0.2 - i * 0.25) / 0.2)
        if a > 0:
            d.line([(bx - 10, y + 30), (bx - 10 + (fb.getlength(bs) + 20) * a, y + 30)], fill=RED, width=7)


def s_hook(t, d):
    img = background(t)
    pill(img, "¿SE PUEDE AUTOMATIZAR? · EP. 2", W // 2, 300, 44, ORANGE, (255, 255, 255))
    sc = 1.25 - 0.25 * ease_out(t / 0.35)
    text_block(img, "Cambiar TODOS los precios con la tasa del día", 430, 116, PAPER, scale=sc,
               highlight="tasa", maxw=960)
    price_card(img, t)
    return img


def s_hoy(t, d):
    img = background(t)
    text_block(img, "Hoy:", 420, 110, RED, scale=0.8 + 0.2 * ease_back(t / 0.25))
    lines = ["Sacas la calculadora", "Precio por precio", "Siempre se te escapa uno", "\"¿A qué tasa me lo cobraste?\""]
    for i, ln in enumerate(lines):
        a = ease_out((t - 0.2 - i * 0.35) / 0.2)
        if a > 0:
            text_block(img, ln, 640 + i * 150, 74, PAPER, fnt=FB if i < 3 else FM, alpha=a)
    return img


def s_si(t, d):
    img = background(t)
    sc = 1.8 - 0.8 * ease_back(t / 0.3)
    text_block(img, "SÍ", 380 - (sc - 1) * 100, 330, LIME, scale=sc, alpha=ease_out(t / 0.1))
    a = ease_out((t - 0.4) / 0.25)
    if a > 0:
        text_block(img, "se puede automatizar", 860, 96, PAPER, alpha=a)
    return img


def s_como(t, d):
    img = background(t)
    text_block(img, "Así funciona:", 330, 92, PAPER)
    steps = [("1", "Cada mañana trae la tasa del BCV"),
             ("2", "Recalcula todos tus precios en bolívares"),
             ("3", "Tu tienda online se actualiza sola")]
    for i, (n, s) in enumerate(steps):
        a = ease_out((t - 0.2 - i * 0.55) / 0.25)
        if a <= 0:
            continue
        y0 = 560 + i * 330
        off = int((1 - a) * 120)
        card(img, (110 + off, y0, 970 + off, y0 + 250), PAPER)
        dd = ImageDraw.Draw(img)
        dd.ellipse([150 + off, y0 + 75, 250 + off, y0 + 175], fill=VIOLET)
        f = font(FB, 60)
        dd.text((200 + off - f.getlength(n) / 2, y0 + 82), n, font=f, fill=(255, 255, 255))
        text_block(img, s, y0 + 55, 54, BG, maxw=620, center_x=610 + off)
    a = ease_out((t - 2.0) / 0.3)
    if a > 0:
        text_block(img, "Ya funciona así en un cliente real", 1560, 46, LIME, fnt=FM, alpha=a)
    return img


def s_end(t, d):
    img = background(t)
    sc = 0.8 + 0.2 * ease_back(t / 0.3)
    text_block(img, "Tú duermes, la tasa cambia y tus precios también", 430, 96, PAPER, scale=sc,
               highlight="también", maxw=940, line_gap=1.24)
    text_block(img, "Comenta TASA y te contamos cómo sería en tu negocio", 1000, 58, PAPER, fnt=FM, maxw=860,
               highlight="tasa")
    logo(img, y=1330)
    return img


scenes = [(2.6, s_hook), (2.5, s_hoy), (1.5, s_si), (3.6, s_como), (2.8, s_end)]
if __name__ == "__main__":
    if sys.argv[1].endswith(".jpg"):
        s_hook(1.5, 2.6).save(sys.argv[1], quality=92)
    else:
        print(render(scenes, sys.argv[1], bpm=116))
