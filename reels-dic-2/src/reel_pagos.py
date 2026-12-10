import sys, subprocess
sys.path.insert(0, "/home/user/itconectados-media/reels-dic/src")
from engine import *
from PIL import Image, ImageDraw

DEMO = "/home/user/itconectados-media/material/demo_opticas_64s.mp4"


def demo_frames(start, dur):
    n = int(round(dur * FPS))
    p = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(start), "-i", DEMO, "-t", str(dur), "-f", "rawvideo",
                        "-pix_fmt", "rgb24", "-r", str(FPS), "-"], capture_output=True, check=True)
    fs = W * H * 3
    frames = [Image.frombytes("RGB", (W, H), p.stdout[i * fs:(i + 1) * fs]) for i in range(len(p.stdout) // fs)]
    while len(frames) < n:
        frames.append(frames[-1])
    return frames[:n]


def banner(img, text, t, highlight=None):
    a = ease_out(t / 0.25)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    y0 = 30 - int((1 - a) * 60)
    d.rounded_rectangle([50 + 12, y0 + 12, W - 50 + 12, y0 + 330 + 12], radius=36, fill=VIOLET + (int(255 * a),))
    d.rounded_rectangle([50, y0, W - 50, y0 + 330], radius=36, fill=BG + (int(255 * a),))
    img.paste(layer, (0, 0), layer)
    text_block(img, text, y0 + 40, 74, PAPER, alpha=a, highlight=highlight, maxw=880)
    pill(img, "Datos de ejemplo", W // 2, y0 + 270, 34, (60, 62, 75), PAPER, alpha=a)


def make_clip(start, dur, text, hl):
    fr = demo_frames(start, dur)

    def f(t, d):
        i = min(len(fr) - 1, int(round(t * FPS)))
        img = fr[i].copy()
        banner(img, text, t, hl)
        return img
    return f


def s_hook(t, d):
    img = background(t)
    a0 = ease_out(t / 0.15)
    pill(img, "POV", W // 2, 470, 64, ORANGE, (255, 255, 255), alpha=a0)
    sc = 1.12 - 0.12 * ease_out(t / 0.35)
    text_block(img, "El paciente jura que ya te pagó", 620, 130, PAPER, scale=sc, highlight="pagó", maxw=int(920 * sc))
    a = ease_out((t - 0.6) / 0.3)
    if a > 0:
        text_block(img, "y tú buscando el recibo", 1260, 66, GREY, fnt=FM, alpha=a)
    return img


def s_end(t, d):
    img = background(t)
    sc = 0.8 + 0.2 * ease_back(t / 0.3)
    text_block(img, "Cada venta con su pago registrado", 430, 104, PAPER, scale=sc, highlight="pago")
    a = ease_out((t - 0.5) / 0.3)
    if a > 0:
        text_block(img, "Comenta COBROS y te mostramos el sistema para ópticas", 1000, 60, GREY, fnt=FM,
                   alpha=a, maxw=860, highlight="cobros")
    logo(img, y=1400)
    return img


scenes = [
    (2.3, s_hook),
    (4.0, make_clip(25.0, 4.0, "Abres su historial: pagado o pendiente", "pagado pendiente")),
    (4.0, make_clip(42.0, 4.0, "Y ves quién te debe y cuánto", "debe")),
    (3.2, s_end),
]
print(render(scenes, sys.argv[1], bpm=112))
