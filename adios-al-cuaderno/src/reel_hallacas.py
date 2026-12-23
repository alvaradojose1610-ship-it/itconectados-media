"""Adiós al cuaderno · Mientras comes hallacas (26-dic-2026). Uso: python3 reel_hallacas.py salida.mp4 carpeta_capturas"""
import sys, os, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../reels-dic/src"))
import engine
from PIL import Image, ImageDraw
from cuaderno import *

W, H, FPS = 1080, 1920, 30
OUT, SHOTS = sys.argv[1], sys.argv[2]
X = MX + 40
WHITE = (240, 240, 244)
CHAT_BG = (238, 233, 224)

def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3

def rv(t, a, b):
    return max(0.0, min(1.0, (t - a) / (b - a)))

def hallaca(im, x, y, w, color=INK, string=RED, width=6):
    """Hallaca dibujada a bolígrafo: paquetico rectangular amarrado con pabilo."""
    d = ImageDraw.Draw(im)
    h = w * 0.62
    d.rounded_rectangle([x, y, x + w, y + h], int(w * 0.09), outline=color, width=width)
    for k in (0.33, 0.67):
        scribble_line(d, (x + w * k, y), (x + w * k, y + h), string, max(3, width - 1), int(k * 100))
    scribble_line(d, (x, y + h * 0.5), (x + w, y + h * 0.5), string, max(3, width - 1), 50)
    cx, cy, r = x + w * 0.5, y + h * 0.5, w * 0.1
    d.ellipse([cx - 2 * r, cy - r * 1.5, cx, cy], outline=string, width=max(3, width - 2))
    d.ellipse([cx, cy - r * 1.5, cx + 2 * r, cy], outline=string, width=max(3, width - 2))

# --- hoja: el gancho está completo desde el primer cuadro ---
PAGE = paper(W, H)
write(PAGE, "Mientras comes", X, line_y(2), 150)
_b = write(PAGE, "hallacas...", X, line_y(4) + 20, 190, RED)
hallaca(PAGE, 760, line_y(5) + 30, 230)
write(PAGE, "Sábado 26, 9:41 pm", X, line_y(9), 86)

def page_content(t):
    im = PAGE.copy()
    write(im, "\"¿Tienes bujía?\" ", X + 40, line_y(11), 118, RED, reveal=rv(t, 0.3, 0.9), rot=-2)
    write(im, "Yo no contesto.", X, line_y(14), 96, reveal=rv(t, 1.3, 1.9))
    write(im, "Yo soy un cuaderno.", X, line_y(15) + 34, 96, reveal=rv(t, 2.0, 2.7))
    return im

DESK_IMG = Image.new("RGB", (W, H), DESK)

def load(name, box):
    return Image.open(os.path.join(SHOTS, name)).convert("RGB").crop(box)

S1 = load("1-tienda-cerrada.png", (0, 0, 780, 1098))
S2 = load("2-chat-pregunta.png", (0, 0, 780, 1080))
S3 = load("3-pedido-anotado.png", (0, 0, 780, 1262))
S4 = Image.open(os.path.join(SHOTS, "4-pedidos-lunes.png")).convert("RGB")

def shot1(tl):
    im = S1.copy()
    underline(im, 356, 690, 890, prog=rv(tl, 0.8, 1.2), width=8)
    underline(im, 66, 616, 936, prog=rv(tl, 1.2, 1.7), seed=9, width=8)
    return im

def shot2(tl):
    im = S2.copy()
    d = ImageDraw.Draw(im)
    if tl < 0.5:
        d.rectangle([0, 418, 780, 1080], fill=CHAT_BG)
    elif tl < 1.2:
        d.rectangle([0, 552, 780, 1080], fill=CHAT_BG)
    return im

def shot3(tl):
    im = S3.copy()
    underline(im, 450, 610, 566, prog=rv(tl, 0.7, 1.0), width=8)
    underline(im, 50, 616, 612, prog=rv(tl, 1.0, 1.6), seed=9, width=8)
    return im

def shot4(tl):
    off = 640 + int(440 * ease(rv(tl, 1.0, 2.6)))
    return S4.crop((0, off, 780, off + 1120))

def screen(n, label, line, shot, tl, width=780, enter=True):
    im = DESK_IMG.copy()
    ph = phone(shot(tl), width)
    py = 520 + (int((1 - ease(rv(tl, 0, 0.35))) * 500) if enter else 0)
    im.paste(ph, ((W - ph.width) // 2, py), ph)
    write(im, label, 90, 320, 84, (255, 122, 122))
    x = 90 + text_w(label, 84) + 50
    for i in range(n):
        hallaca(im, x + i * 130, 262, 105, WHITE, (255, 122, 122), 5)
    write(im, line, 90, 425, 88, WHITE, reveal=rv(tl, 0.0, 0.55))
    tag(im, "Datos de ejemplo", 300, py + ph.height + 50, 48, rot=-5)
    return im

T_PAGE, T_RIP = 3.4, 0.7
FINAL_PAGE = page_content(99)
FIRST = screen(1, "Hallaca 1:", "tu tienda dice \"cerrado\".", shot1, 0.0, enter=False)
PIECE = torn_piece(FINAL_PAGE, int(H * 0.98), seed=8)

def rip(tl):
    p = ease(tl / T_RIP)
    under = FIRST.copy()
    pr = PIECE.rotate(14 * p, resample=Image.BICUBIC, center=(0, 0), expand=False)
    under.paste(pr, (int(-80 * p), int(-H * 1.05 * p)), pr)
    return under

END_BASE = paper(W, H)
def ending(tl):
    im = END_BASE.copy()
    write(im, "Adiós,", X, line_y(8), 190, reveal=rv(tl, 0.0, 0.4))
    b = write(im, "cuaderno.", X, line_y(11), 190, reveal=rv(tl, 0.4, 0.9))
    if tl > 1.0:
        underline(im, b[0], b[2], b[3] + 8, prog=rv(tl, 1.0, 1.3), width=10)
    write(im, "(y pásame otra hallaca)", X, line_y(14), 82, RED, reveal=rv(tl, 1.3, 1.9))
    write(im, "@itconectados", X, line_y(16), 70, (110, 110, 130), kind="kalam", reveal=rv(tl, 1.6, 2.1))
    return im

scenes = [
    (T_PAGE, page_content),
    (T_RIP, rip),
    (2.7, lambda tl: screen(1, "Hallaca 1:", "tu tienda dice \"cerrado\".", shot1, tl, enter=False)),
    (3.2, lambda tl: screen(2, "Hallaca 2:", "escriben, y la tienda responde.", shot2, tl)),
    (3.0, lambda tl: screen(3, "Hallaca 3:", "el pedido queda anotado.", shot3, tl, width=690)),
    (3.4, lambda tl: screen(0, "Lunes, 8 am:", "tres pedidos te esperan.", shot4, tl)),
    (3.0, ending),
]
total = sum(d for d, _ in scenes)
cuts, acc = [], 0
for d, _ in scenes[:-1]:
    acc += d
    cuts.append(acc)

if os.environ.get("STILLS"):
    acc = 0
    want = [float(x) for x in os.environ["STILLS"].split(",")]
    for d, fn in scenes:
        for w in want:
            if acc <= w < acc + d:
                fn(w - acc).convert("RGB").save(f"{OUT}_{w:05.1f}.jpg", quality=92)
        acc += d
    sys.exit()

wav = OUT + ".wav"
engine.music(wav, total, bpm=104, cuts=cuts)
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                      "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "19",
                      "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
                      OUT], stdin=subprocess.PIPE)
for d, fn in scenes:
    for i in range(int(round(d * FPS))):
        p.stdin.write(fn(i / FPS).convert("RGB").tobytes())
p.stdin.close(); p.wait()
os.remove(wav)
print("total", total)
