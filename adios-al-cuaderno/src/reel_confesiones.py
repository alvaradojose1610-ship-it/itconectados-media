"""Adiós al cuaderno · Confesiones de un cuaderno (20-dic-2026).
Uso: python3 reel_confesiones.py salida.mp4 carpeta_capturas_academia
(STILLS=1.0,5.0 para sacar cuadros sueltos en /tmp)"""
import sys, os, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../reels-dic/src"))
import engine
from PIL import Image, ImageDraw
from cuaderno import *

W, H, FPS = 1080, 1920, 30
OUT, SHOTS = sys.argv[1], sys.argv[2]
X = MX + 40
WHITE = (240, 240, 244)
COFFEE = (150, 100, 60)

def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3

def rv(t, a, b):
    return max(0.0, min(1.0, (t - a) / (b - a)))

BASE = paper(W, H)

def coffee_ring(im, cx, cy, r, alpha):
    if alpha <= 0:
        return
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    a = int(110 * alpha)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=COFFEE + (a,), width=14)
    d.ellipse([cx - r + 10, cy - r + 6, cx + r - 4, cy + r - 12], outline=COFFEE + (a // 2,), width=6)
    d.ellipse([cx - r + 30, cy - r + 30, cx + r - 30, cy + r - 30], fill=COFFEE + (a // 5,))
    im.paste(lay, (0, 0), lay)

def page_content(t):
    im = BASE.copy()
    coffee_ring(im, 900, line_y(21) + 20, 120, rv(t, 2.2, 2.8))
    write(im, "Adiós al cuaderno", X, line_y(1), 64, RED)
    write(im, "Confesiones", X, line_y(2) + 40, 130)
    write(im, "de un cuaderno.", X, line_y(4) + 10, 110)
    # 1. café
    write(im, "1. Esa mancha no es diseño.", X, line_y(7), 74, reveal=rv(t, 0.6, 1.8))
    write(im, "Es café.", X + 520, line_y(8), 80, RED, reveal=rv(t, 1.9, 2.4), rot=3)
    # 2. el 7 o el 1
    b = write(im, "2. Debe: $7", X, line_y(10), 80, reveal=rv(t, 3.0, 3.8))
    if t > 3.9:
        circle(im, (b[2] - 60, b[1], b[2], b[3]), prog=rv(t, 3.9, 4.4), pad=14)
    write(im, "¿o era $1? Nadie sabe.", X + 120, line_y(11) + 4, 66, RED, reveal=rv(t, 4.4, 5.3), rot=-2)
    # 3. hojas arrancadas
    write(im, "3. Me arrancaron 3 hojas.", X, line_y(13), 76, reveal=rv(t, 5.8, 6.8))
    write(im, "Nadie sabe cuáles.", X + 120, line_y(14), 76, RED, reveal=rv(t, 6.9, 7.6))
    # 4. la suma
    b4 = write(im, "4. Total del día: $412", X, line_y(16), 78, reveal=rv(t, 8.1, 9.0))
    if t > 9.1:
        strike(im, (b4[2] - 140, b4[1], b4[2], b4[3]), prog=rv(t, 9.1, 9.5), seed=9)
    write(im, "no cuadra.", X + 470, line_y(17), 78, RED, reveal=rv(t, 9.6, 10.1), rot=2)
    # 5. si me pierdo
    b5 = write(im, "5. Si me pierdo,", X, line_y(19), 82, reveal=rv(t, 10.6, 11.4))
    b6 = write(im, "se pierde el negocio.", X, line_y(20), 82, reveal=rv(t, 11.4, 12.3))
    if t > 12.4:
        underline(im, b6[0], b6[2], b6[3] + 6, prog=rv(t, 12.4, 12.9), width=8)
    return im

DESK_IMG = Image.new("RGB", (W, H), DESK)

def screen_scene(shot_name, line1, line2, tl, dur, scroll_px=0, enter=True):
    im = DESK_IMG.copy()
    shot = Image.open(os.path.join(SHOTS, shot_name)).convert("RGB")
    vis = 1500
    off = int(scroll_px * ease(rv(tl, 0.8, dur - 0.3)))
    crop = shot.crop((0, off, 1080, off + vis))
    ph = phone(crop, 700)
    dy = int((1 - ease(rv(tl, 0, 0.45))) * 500) if enter else 0
    py = 520 + dy
    im.paste(ph, ((W - ph.width) // 2, py), ph)
    write(im, line1, 90, 330, 84, WHITE, reveal=1.0 if not enter else rv(tl, 0.2, 0.9))
    write(im, line2, 90, 425, 84, WHITE, reveal=1.0 if not enter else rv(tl, 0.9, 1.6))
    tag(im, "Datos de ejemplo", 300, min(py + ph.height + 70, H - 90), 48, rot=-5)
    return im

T_PAGE = 13.8
T_RIP = 1.0
L1, L2 = "Lo que yo nunca pude:", "el día entero, sumado solo."
scenes = [(T_PAGE, page_content)]
FINAL_PAGE = page_content(99)
FIRST_SCREEN = screen_scene("dash.png", L1, L2, 0.0, 3.8, enter=False)

def rip(tl):
    p = ease(tl / T_RIP)
    under = FIRST_SCREEN.copy()
    piece = torn_piece(FINAL_PAGE, int(H * 0.98), seed=8)
    pr = piece.rotate(14 * p, resample=Image.BICUBIC, center=(0, 0), expand=False)
    under.paste(pr, (int(-80 * p), int(-H * 1.05 * p)), pr)
    return under

scenes.append((T_RIP, rip))
scenes.append((3.8, lambda tl: screen_scene("dash.png", L1, L2, tl, 3.8, scroll_px=300, enter=False)))

END_BASE = paper(W, H)
def ending(tl):
    im = END_BASE.copy()
    write(im, "Adiós,", X, line_y(7), 190, reveal=rv(tl, 0.0, 0.6))
    b2 = write(im, "cuaderno.", X, line_y(10), 190, reveal=rv(tl, 0.6, 1.3))
    if tl > 1.4:
        underline(im, b2[0], b2[2], b2[3] + 8, prog=rv(tl, 1.4, 1.8), width=10)
    write(im, "Mañana, Ep. 2: la academia", X, line_y(13), 76, RED, reveal=rv(tl, 1.9, 2.6))
    write(im, "@itconectados", X, line_y(15), 70, (110, 110, 130), kind="kalam", reveal=rv(tl, 2.4, 3.0))
    return im
scenes.append((3.6, ending))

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
                fn(w - acc).convert("RGB").save(f"/tmp/conf_{w:05.1f}.jpg", quality=85)
        acc += d
    sys.exit()

wav = OUT + ".wav"
engine.music(wav, total, bpm=92, cuts=cuts)
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                      "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                      "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
                      OUT], stdin=subprocess.PIPE)
for d, fn in scenes:
    for i in range(int(round(d * FPS))):
        p.stdin.write(fn(i / FPS).convert("RGB").tobytes())
p.stdin.close(); p.wait()
os.remove(wav)
print("total", total)
