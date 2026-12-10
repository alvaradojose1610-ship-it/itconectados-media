import sys
sys.path.insert(0, "/home/claude/reelgen")
from engine import *

# Serie "¿Se puede automatizar?" Ep. 1: cobrarle a los que te deben


def s_hook(t, d):
    img = background(t)
    pill(img, "¿SE PUEDE AUTOMATIZAR? · EP. 1", W // 2, 470, 44, ORANGE, (255, 255, 255), alpha=ease_out(t / 0.15))
    sc = 1.35 - 0.35 * ease_out(t / 0.35)
    text_block(img, "Cobrarle a los que te deben", 640, 140, PAPER, scale=sc, highlight="deben")
    a = ease_out((t - 0.45) / 0.3)
    if a > 0:
        text_block(img, "sin pasar vergüenza por WhatsApp", 1180, 64, GREY, fnt=FM, alpha=a)
    return img


def s_hoy(t, d):
    img = background(t)
    text_block(img, "Hoy:", 420, 110, RED, scale=0.8 + 0.2 * ease_back(t / 0.25))
    lines = ["Revisas el cuaderno", "Sacas la cuenta", "Escribes uno por uno", "\"Hola, disculpa la molestia…\""]
    for i, ln in enumerate(lines):
        a = ease_out((t - 0.25 - i * 0.35) / 0.2)
        if a > 0:
            text_block(img, ln, 640 + i * 150, 74, PAPER, fnt=FB if i < 3 else FM, alpha=a)
    return img


def s_si(t, d):
    img = background(t)
    sc = 1.8 - 0.8 * ease_back(t / 0.3)
    text_block(img, "SÍ", 380 - (sc - 1) * 100, 330, LIME, scale=sc, alpha=ease_out(t / 0.1))
    a = ease_out((t - 0.45) / 0.25)
    if a > 0:
        text_block(img, "se puede automatizar", 860, 96, PAPER, alpha=a)
    return img


def s_como(t, d):
    img = background(t)
    text_block(img, "Así funciona:", 330, 92, PAPER)
    steps = [("1", "El sistema sabe quién te debe y cuánto"),
             ("2", "Le llega el recordatorio por WhatsApp"),
             ("3", "Paga y se marca solo como cobrado")]
    for i, (n, s) in enumerate(steps):
        a = ease_out((t - 0.2 - i * 0.55) / 0.25)
        if a <= 0:
            continue
        y0 = 560 + i * 330
        off = int((1 - a) * 120)
        card(img, (110 + off, y0, 970 + off, y0 + 250), PAPER)
        d = ImageDraw.Draw(img)
        d.ellipse([150 + off, y0 + 75, 250 + off, y0 + 175], fill=VIOLET)
        f = font(FB, 60)
        d.text((200 + off - f.getlength(n) / 2, y0 + 82), n, font=f, fill=(255, 255, 255))
        text_block(img, s, y0 + 55, 54, BG, maxw=620, center_x=610 + off)
    return img


def s_end(t, d):
    img = background(t)
    sc = 0.8 + 0.2 * ease_back(t / 0.3)
    text_block(img, "¿Qué tarea quieres que automaticemos?", 470, 104, PAPER, scale=sc, highlight="tarea")
    text_block(img, "Déjala en comentarios: la respondemos en el próximo episodio", 960, 58, GREY, fnt=FM, maxw=860)
    logo(img, y=1250)
    return img


scenes = [(2.2, s_hook), (2.6, s_hoy), (1.6, s_si), (3.4, s_como), (2.6, s_end)]
print(render(scenes, sys.argv[1], bpm=116))
