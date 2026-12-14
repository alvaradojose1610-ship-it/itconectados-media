import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *

# PROYECTO REAL · Mueblería Tío Jaime: el cliente ve su mueble en su color
SRC = sys.argv[2]  # tio-jaime/tiojaime_04.jpg
shot = Image.open(SRC).convert("RGB").crop((560, 680, 1000, 1170))
shot = shot.resize((int(shot.width * 1.45), int(shot.height * 1.45)), Image.LANCZOS)


def chat(img, t, n_photos, t0=0.25, rate=0.09):
    card(img, (150, 820, 930, 1640), PAPER, r=48)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([150, 820, 930, 940], radius=48, fill=(37, 211, 102))
    d.rectangle([150, 890, 930, 940], fill=(37, 211, 102))
    d.text((210, 850), "Cliente", font=font(FB, 44), fill=(255, 255, 255))
    f = font(FM, 38)
    d.rounded_rectangle([190, 975, 720, 1060], radius=24, fill=(255, 255, 255), outline=(210, 210, 210), width=2)
    d.text((215, 992), "¿Y ese mueble en gris?", font=f, fill=BG)
    shown = max(0, min(n_photos, int((t - t0) / rate) + 1)) if t >= t0 else 0
    cols = [(120, 120, 125), (60, 70, 90), (30, 30, 35), (230, 228, 220), (170, 40, 90), (140, 110, 80)]
    for i in range(min(shown, 6)):
        x = 470 + (i % 3) * 140
        y = 1090 + (i // 3) * 140
        d.rounded_rectangle([x, y, x + 125, y + 125], radius=16, fill=(220, 248, 198), outline=(200, 200, 200), width=2)
        d.rounded_rectangle([x + 15, y + 45, x + 110, y + 95], radius=12, fill=cols[i % len(cols)])
    if shown:
        pill(img, f"Foto {shown} de 20", 640, 1420, 46, RED, (255, 255, 255))
    return shown


def s_hook(t, d):
    img = background(t)
    pill(img, "PROYECTO REAL", W // 2, 270, 52, ORANGE, (255, 255, 255))
    sc = 1.12 - 0.12 * ease_out(t / 0.35)
    text_block(img, "¿20 fotos de telas por WhatsApp?", 370, 98, PAPER, scale=sc, highlight="20 fotos", maxw=920)
    chat(img, t, 20, t0=0.0, rate=0.11)
    return img


def s_pain(t, d):
    img = background(t)
    text_block(img, "Solo para que el cliente se imagine un color", 330, 86, RED, maxw=900)
    chat(img, 99, 20)
    return img


def s_shop(t, d):
    img = background(t)
    pill(img, "MUEBLERÍA TÍO JAIME", W // 2, 240, 46, ORANGE, (255, 255, 255))
    text_block(img, "En su tienda online el cliente elige el color", 320, 78, PAPER,
               scale=0.85 + 0.15 * ease_back(t / 0.3), highlight="color", maxw=920)
    z = 1.0 + 0.06 * (t / d)
    sw, sh = int(shot.width * z), int(shot.height * z)
    im2 = shot.resize((sw, sh), Image.BILINEAR)
    x0, y0 = (W - sw) // 2, 720 + int((1 - ease_out(t / 0.4)) * 120)
    card(img, (x0 - 10, y0 - 10, x0 + sw + 10, y0 + sh + 10), PAPER, r=30)
    img.paste(im2, (x0, y0))
    return img


def s_benefit(t, d):
    img = background(t)
    text_block(img, "y la foto cambia al instante", 330, 92, LIME, scale=0.85 + 0.15 * ease_back(t / 0.3), maxw=900)
    text_block(img, "Sin pedir fotos. Sin esperar respuesta.", 600, 58, PAPER, fnt=FM, maxw=880,
               alpha=ease_out((t - 0.4) / 0.3))
    sw, sh = int(shot.width * 0.9), int(shot.height * 0.9)
    im2 = shot.resize((sw, sh), Image.BILINEAR)
    x0, y0 = (W - sw) // 2, 820
    card(img, (x0 - 10, y0 - 10, x0 + sw + 10, y0 + sh + 10), PAPER, r=30)
    img.paste(im2, (x0, y0))
    return img


def s_end(t, d):
    img = background(t)
    sc = 0.8 + 0.2 * ease_back(t / 0.3)
    text_block(img, "Que tu cliente se enamore antes de escribirte", 430, 100, PAPER, scale=sc, highlight="enamore")
    text_block(img, "Comenta TIENDA y te contamos cómo lo hicimos", 1000, 58, GREY, fnt=FM, maxw=860)
    logo(img, y=1300)
    return img


scenes = [(2.6, s_hook), (2.0, s_pain), (3.4, s_shop), (2.6, s_benefit), (2.8, s_end)]
print(render(scenes, sys.argv[1], bpm=112))
