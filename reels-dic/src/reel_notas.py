import sys
sys.path.insert(0, "/home/claude/reelgen")
from engine import *

ITEMS = [
    ("El cuaderno", "3/10", "se moja, se pierde y nadie entiende la letra", RED),
    ("El Excel", "5/10", "hasta que se daña el archivo", ORANGE),
    ("Preguntarle al socio por WhatsApp", "1/10", "lo dejó en visto", RED),
    ("Tu memoria", "0/10", "\"¿quién era que me debía?\"", RED),
]


def s_hook(t, d):
    img = background(t)
    sc = 1.35 - 0.35 * ease_out(t / 0.35)
    text_block(img, "Calificando cómo llevas tu negocio", 520, 128, PAPER, scale=sc, highlight="calificando")
    a = ease_out((t - 0.4) / 0.3)
    if a > 0:
        text_block(img, "del 0 al 10, sin piedad", 1050, 64, GREY, fnt=FM, alpha=a)
    return img


def stamp(img, txt, color, t):
    sc = 1.8 - 0.8 * ease_back(t / 0.25)
    a = ease_out(t / 0.1)
    text_block(img, txt, 960 - (sc - 1) * 120, 230, color, scale=sc, alpha=a)


def make_item(name, nota, sub, color):
    def f(t, d):
        img = background(t)
        text_block(img, name, 480, 96, PAPER, scale=0.8 + 0.2 * ease_out(t / 0.2), maxw=900)
        if t > 0.45:
            stamp(img, nota, color, t - 0.45)
        if t > 0.75:
            text_block(img, sub, 1320, 56, GREY, fnt=FM, alpha=ease_out((t - 0.75) / 0.2), maxw=860)
        return img
    return f


def s_win(t, d):
    img = background(t)
    text_block(img, "Un sistema hecho a tu medida", 420, 96, PAPER, scale=0.8 + 0.2 * ease_out(t / 0.2),
               highlight="medida", maxw=900)
    if t > 0.45:
        sc = 1.8 - 0.8 * ease_back((t - 0.45) / 0.25)
        text_block(img, "10/10", 860 - (sc - 1) * 120, 260, LIME, scale=sc, alpha=ease_out((t - 0.45) / 0.1))
    if t > 0.8:
        text_block(img, "Ventas, inventario, caja y cobros en una sola pantalla", 1300, 56, PAPER, fnt=FM,
                   alpha=ease_out((t - 0.8) / 0.2), maxw=860)
    return img


def s_end(t, d):
    img = background(t)
    sc = 0.8 + 0.2 * ease_back(t / 0.3)
    text_block(img, "¿Qué nota le pones al tuyo?", 520, 112, PAPER, scale=sc, highlight="nota")
    text_block(img, "Comenta SISTEMA y te contamos cómo sería el tuyo", 930, 58, GREY, fnt=FM, maxw=860)
    logo(img, y=1250)
    return img


scenes = [(2.0, s_hook)]
for it in ITEMS:
    scenes.append((1.9, make_item(*it)))
scenes += [(2.6, s_win), (2.4, s_end)]
print(render(scenes, sys.argv[1], bpm=112))
