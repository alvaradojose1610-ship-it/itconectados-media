import sys
sys.path.insert(0, "/home/claude/reelgen")
from engine import *

SENALES = [
    ("Tu inventario vive en un cuaderno", "inventario"),
    ("El fiado está en tu memoria", "memoria"),
    ("Cuadras la caja a las 11 pm", "11"),
    ("Te piden un precio y dices: \"déjame calcular\"", "precio"),
    ("Te escriben a las 10 pm y nadie responde", "nadie"),
]


def s_hook(t, d):
    img = background(t)
    sc = 1.35 - 0.35 * ease_out(t / 0.35)
    text_block(img, "Dame una señal", 560, 150, PAPER, scale=sc, highlight="señal")
    a = ease_out((t - 0.35) / 0.3)
    if a > 0:
        text_block(img, "de que mi negocio necesita un sistema", 960, 72, GREY, fnt=FM, alpha=a, maxw=860)
    return img


def make_senal(i, txt, hl):
    def f(t, d):
        img = background(t)
        flash = max(0, 1 - t / 0.12)
        if flash > 0:
            ImageDraw.Draw(img).rectangle([0, 0, W, H], fill=tuple(int(c * (1 - flash) + 255 * flash) for c in BG))
        pill(img, f"Señal #{i}", W // 2, 520, 54, ORANGE, (255, 255, 255), alpha=ease_out(t / 0.15))
        sc = 0.7 + 0.3 * ease_back(t / 0.3)
        text_block(img, txt, 700, 112, PAPER, scale=sc, highlight=hl, maxw=940)
        # contador
        d2 = ImageDraw.Draw(img)
        for k in range(5):
            x = W // 2 - 2 * 70 + k * 70
            d2.ellipse([x - 16, 1400 - 16, x + 16, 1400 + 16], fill=LIME if k < i else (50, 54, 66))
        return img
    return f


def s_q(t, d):
    img = background(t)
    sc = 0.7 + 0.3 * ease_back(t / 0.3)
    text_block(img, "¿Cuántas te pasan?", 600, 130, PAPER, scale=sc, highlight="cuántas")
    a = ease_out((t - 0.4) / 0.3)
    if a > 0:
        text_block(img, "Esta es tu señal.", 1000, 84, LIME, alpha=a)
        text_block(img, "Comenta SISTEMA y te contamos cómo lo resolvemos", 1140, 58, GREY, fnt=FM, alpha=a, maxw=860)
    return img


def s_end(t, d):
    img = background(t)
    sc = 0.8 + 0.2 * ease_back(t / 0.3)
    text_block(img, "Envíaselo a tu socio", 650, 120, PAPER, scale=sc, highlight="socio")
    text_block(img, "(sabes cuál)", 960, 64, GREY, fnt=FM)
    logo(img, y=1250)
    text_block(img, "Sistemas a tu medida para tu negocio", 1360, 48, GREY, fnt=FM)
    return img


scenes = [(2.0, s_hook)]
for i, (txt, hl) in enumerate(SENALES, 1):
    scenes.append((1.5, make_senal(i, txt, hl)))
scenes += [(2.4, s_q), (2.0, s_end)]
out = sys.argv[1]
print(render(scenes, out, bpm=120))
