import sys
sys.path.insert(0, "/home/claude/reelgen")
from engine import *

# POV: tu cliente quiere comprar a las 11 pm


def phone(img, t, msgs, reveal_t):
    card(img, (190, 760, 890, 1700), PAPER, r=48)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([190, 760, 890, 880], radius=48, fill=(37, 211, 102))
    d.rectangle([190, 830, 890, 880], fill=(37, 211, 102))
    d.text((250, 792), "Cliente nuevo", font=font(FB, 44), fill=(255, 255, 255))
    y = 930
    for i, (txt, mine) in enumerate(msgs):
        a = ease_out((t - reveal_t[i]) / 0.2)
        if a <= 0:
            continue
        f = font(FM, 40)
        lines = wrap(txt, f, 520)
        h = 56 * len(lines) + 40
        w = max(f.getlength(l) for l in lines) + 60
        x0 = 860 - w if mine else 220
        col = (220, 248, 198) if mine else (255, 255, 255)
        d.rounded_rectangle([x0, y, x0 + w, y + h], radius=26, fill=col, outline=(210, 210, 210), width=2)
        for j, l in enumerate(lines):
            d.text((x0 + 30, y + 18 + j * 56), l, font=f, fill=BG)
        y += h + 30


def s_hook(t, d):
    img = background(t)
    pill(img, "POV", W // 2, 290, 56, ORANGE, (255, 255, 255))
    sc = 1.3 - 0.3 * ease_out(t / 0.35)
    text_block(img, "Son las 11 pm y te quieren comprar", 390, 96, PAPER, scale=sc, highlight="comprar", maxw=900)
    phone(img, t, [("Hola! tienen disponible? cuánto cuesta?", False)], [0.5])
    return img


def s_dormido(t, d):
    img = background(t)
    text_block(img, "Y tú: dormido", 300, 96, RED)
    phone(img, 1, [("Hola! tienen disponible? cuánto cuesta?", False), ("Bueno, le compro a otro", False)], [0, 0.6])
    return img


def s_con(t, d):
    img = background(t)
    text_block(img, "Con tu catálogo online:", 300, 88, LIME, scale=0.8 + 0.2 * ease_back(t / 0.25))
    phone(img, t, [("Hola! tienen disponible? cuánto cuesta?", False),
                   ("¡Hola! Aquí ves precios y disponibilidad al momento en nuestro catálogo", True),
                   ("Listo, ya hice el pedido", False)], [0, 0.6, 1.6])
    return img


def s_end(t, d):
    img = background(t)
    sc = 0.8 + 0.2 * ease_back(t / 0.3)
    text_block(img, "Tu negocio vende aunque esté cerrado", 480, 108, PAPER, scale=sc, highlight="cerrado")
    text_block(img, "Comenta CATÁLOGO y te contamos cómo", 960, 60, GREY, fnt=FM, maxw=860)
    logo(img, y=1250)
    return img


scenes = [(2.4, s_hook), (2.2, s_dormido), (3.4, s_con), (2.6, s_end)]
print(render(scenes, sys.argv[1], bpm=110))
