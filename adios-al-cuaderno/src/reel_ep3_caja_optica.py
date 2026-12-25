"""Adiós al cuaderno · Ep. 3: la caja de la óptica (28-dic-2026, Día de los Inocentes).
Uso: python3 reel_ep3_caja_optica.py salida.mp4 carpeta_capturas   (STILLS=0,1.5,... saca cuadros sueltos)"""
import sys, os, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../reels-dic/src"))
import engine
from PIL import Image, ImageDraw
from cuaderno import *

W, H, FPS = 1080, 1920, 30
OUT, SHOTS = sys.argv[1], sys.argv[2]
X = MX + 40
WHITE = (240, 240, 244)
SOFT = (255, 122, 122)

_write = write
def write(im, text, *a, **k):
    x0, y0, x1, y1 = _write(im, text + " ", *a, **k)
    return x0, y0, x1 - 12, y1

def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3

def rv(t, a, b):
    return max(0.0, min(1.0, (t - a) / (b - a)))

# --- hoja: gancho completo desde el primer cuadro ---
PAGE = paper(W, H)
write(PAGE, "Óptica. Cierre de caja, 28 de diciembre.", X, line_y(1), 56, RED)
CUADRO = write(PAGE, "La caja cuadró.", X, line_y(4), 158)

def page_content(t):
    im = PAGE.copy()
    if t > 0.2:
        strike(im, CUADRO, prog=rv(t, 0.2, 0.45), seed=4)
    write(im, "¡Inocente!", X, line_y(7), 190, RED, reveal=rv(t, 0.4, 0.75), rot=-3)
    b = write(im, "Faltan $20.", X, line_y(10) + 20, 150, reveal=rv(t, 0.95, 1.3))
    if t > 1.3:
        underline(im, b[0], b[2], b[3], prog=rv(t, 1.3, 1.5), width=9)
    write(im, "Y ya sumé tres veces.", X, line_y(13), 100, reveal=rv(t, 1.5, 1.95))
    write(im, "Zelle $180, ¿de quién?", X, line_y(15) + 10, 92, RED, reveal=rv(t, 1.95, 2.4), rot=-1)
    return im

DESK_IMG = Image.new("RGB", (W, H), DESK)

def shot_img(name):
    im = Image.open(os.path.join(SHOTS, name)).convert("RGB")
    return im.resize((780, im.height * 780 // im.width), Image.LANCZOS)

S1, S2, S3 = shot_img("1-medio-de-pago.png"), shot_img("2-ultimos-cobros.png"), shot_img("3-cierre-de-caja.png")
VH = 1190   # alto visible de la pantalla

def fit(im, off=0):
    out = Image.new("RGB", (780, VH), (245, 246, 250))
    out.paste(im, (0, -off))
    return out

def shot1(tl):
    im = S1.copy()
    circle(im, (52, 1361, 728, 1431), prog=rv(tl, 1.5, 2.0), pad=12, width=7) if tl > 1.5 else None
    return fit(im, int((S1.height - VH) * ease(rv(tl, 0.5, 1.4))))

def shot2(tl):
    im = S2.copy()
    if tl > 1.6:
        underline(im, 90, 290, 2272, prog=rv(tl, 1.6, 1.9), width=8)
        underline(im, 535, 625, 2318, prog=rv(tl, 1.9, 2.2), seed=9, width=8)
    return fit(im, int((S2.height - VH) * ease(rv(tl, 0.4, 1.5))))

def shot3(tl):
    im = S3.copy()
    if tl > 0.5:
        underline(im, 40, 400, 172, prog=rv(tl, 0.5, 1.0), width=8)
    if tl > 1.1:
        circle(im, (50, 278, 292, 325), prog=rv(tl, 1.1, 1.6), pad=10, width=7)
    return fit(im)

def screen(label, line, shot, tl, width=800, enter=True):
    im = DESK_IMG.copy()
    ph = phone(shot(tl), width)
    py = 480 + (int((1 - ease(rv(tl, 0, 0.35))) * 500) if enter else 0)
    im.paste(ph, ((W - ph.width) // 2, py), ph)
    write(im, label, 90, 290, 88, SOFT)
    write(im, line, 90, 400, 92, WHITE, reveal=rv(tl, 0.0, 0.5) if enter else 1.0)
    tag(im, "Datos de ejemplo", 290, py + ph.height + 14, 46, rot=-5)
    return im

T_PAGE, T_RIP = 3.0, 0.6
FIRST = screen("La pantalla no juega:", "cada cobro en su lugar.", shot1, 0.0, enter=False)
PIECE = torn_piece(page_content(99), int(H * 0.98), seed=8)

def rip(tl):
    p = ease(tl / T_RIP)
    under = FIRST.copy()
    pr = PIECE.rotate(14 * p, resample=Image.BICUBIC, center=(0, 0), expand=False)
    under.paste(pr, (int(-80 * p), int(-H * 1.05 * p)), pr)
    return under

END_BASE = paper(W, H)
def ending(tl):
    im = END_BASE.copy()
    write(im, "Adiós,", X, line_y(6), 190, reveal=rv(tl, 0.0, 0.4))
    b = write(im, "cuaderno.", X, line_y(9), 190, reveal=rv(tl, 0.4, 0.9))
    if tl > 1.0:
        underline(im, b[0], b[2], b[3] + 8, prog=rv(tl, 1.0, 1.3), width=10)
    write(im, "(los $20 eran del almuerzo)", X, line_y(12), 80, RED, reveal=rv(tl, 1.3, 1.9))
    write(im, "@itconectados", X, line_y(14), 70, (110, 110, 130), kind="kalam", reveal=rv(tl, 1.6, 2.1))
    return im

scenes = [
    (T_PAGE, page_content),
    (T_RIP, rip),
    (3.4, lambda tl: screen("La pantalla no juega:", "cada cobro en su lugar.", shot1, tl, enter=False)),
    (3.6, lambda tl: screen("¿De quién es el Zelle?", "De Andrés, venta #5.", shot2, tl)),
    (3.2, lambda tl: screen("¿Y los abonos viejos?", "También entran en la caja.", shot3, tl)),
    (3.2, ending),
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
engine.music(wav, total, bpm=112, cuts=cuts)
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
