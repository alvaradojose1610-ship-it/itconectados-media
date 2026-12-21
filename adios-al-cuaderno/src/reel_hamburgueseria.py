"""Adiós al cuaderno · la hamburguesería (22-dic-2026). Uso: python3 reel_hamburgueseria.py salida.mp4 carpeta_capturas"""
import sys, os, subprocess, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../reels-dic/src"))
import engine
from PIL import Image, ImageDraw
from cuaderno import *

W, H, FPS = 1080, 1920, 30
OUT, SHOTS = sys.argv[1], sys.argv[2]
X = MX + 40
WHITE = (240, 240, 244)

def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3

def rv(t, a, b):
    return max(0.0, min(1.0, (t - a) / (b - a)))

BASE = paper(W, H)

def page_content(t):
    """Hoja del cuaderno en el tiempo global t."""
    im = BASE.copy()
    write(im, "Adiós al cuaderno · la hamburguesería", X, line_y(1), 60, RED)
    write(im, "Soy el cuaderno de pedidos", X, line_y(3), 90)
    write(im, "de una hamburguesería.", X, line_y(4) + 30, 90)
    b1 = write(im, "#14 — 2 Doble Bacon", X, line_y(7), 88, reveal=rv(t, 0.2, 0.9))
    write(im, "¿delivery a dónde?", X + 260, line_y(8) + 6, 78, RED, reveal=rv(t, 1.0, 1.7), rot=3)
    b = write(im, "#15 — Smash + papas", X, line_y(10), 88, reveal=rv(t, 2.2, 2.9))
    if t > 3.0:
        strike(im, b, prog=rv(t, 3.0, 3.5))
    write(im, "eso era del #14", X + 120, line_y(11) + 6, 78, RED, reveal=rv(t, 3.5, 4.2), rot=-2)
    b = write(im, "Pago Móvil: ¿llegó?", X, line_y(13), 88, reveal=rv(t, 4.8, 5.6))
    if t > 5.7:
        circle(im, (b[0] + int(text_w("Pago Móvil: ", 88)) + 8, b[1], b[2], b[3]), prog=rv(t, 5.7, 6.2), pad=14)
    write(im, "Y el cliente, cada 5 minutos:", X, line_y(15), 74, reveal=rv(t, 6.6, 7.5))
    write(im, "\"¿ya viene?\"", X + 200, line_y(17), 110, RED, reveal=rv(t, 7.6, 8.3), rot=-3)
    return im

def phone_frame(shot_path, scroll, crop_h=800):
    shot = Image.open(os.path.join(SHOTS, shot_path)).convert("RGB")
    return shot

DESK_IMG = Image.new("RGB", (W, H), DESK)

def screen_scene(shot_name, line1, line2, tl, dur, scroll_px=0, enter=True):
    im = DESK_IMG.copy()
    shot = Image.open(os.path.join(SHOTS, shot_name)).convert("RGB")
    vis = 1000  # alto visible del screenshot
    off = int(scroll_px * ease(rv(tl, 0.8, dur - 0.3)))
    crop = shot.crop((0, off, shot.width, off + vis))
    ph = phone(crop, 780)
    dy = int((1 - ease(rv(tl, 0, 0.45))) * 500) if enter else 0
    py = 540 + dy
    im.paste(ph, ((W - ph.width) // 2, py), ph)
    write(im, line1, 90, 330, 84, WHITE, reveal=rv(tl, 0.2, 0.9))
    write(im, line2, 90, 425, 84, WHITE, reveal=rv(tl, 0.9, 1.6))
    tag(im, "Datos de ejemplo", 300, py + ph.height + 70, 48, rot=-5)
    return im

# --- escenas: (duración, fn(tl)) ---
T_PAGE = 9.3
T_RIP = 1.0
scenes = []
scenes.append((T_PAGE, lambda tl: page_content(tl)))

FINAL_PAGE = page_content(99)
FIRST_SCREEN = screen_scene("05-panel-del-duenio.jpg", "Cada pedido entra solo,", "con su pago por validar.", 0.0, 3.4, enter=False)
def rip(tl):
    p = ease(tl / T_RIP)
    under = FIRST_SCREEN.copy()
    piece = torn_piece(FINAL_PAGE, int(H * 0.98), seed=8)
    pr = piece.rotate(14 * p, resample=Image.BICUBIC, center=(0, 0), expand=False)
    under.paste(pr, (int(-80 * p), int(-H * 1.05 * p)), pr)
    return under
scenes.append((T_RIP, rip))
scenes.append((3.4, lambda tl: screen_scene("05-panel-del-duenio.jpg", "Cada pedido entra solo,", "con su pago por validar.", tl, 3.4, scroll_px=90, enter=False)))
scenes.append((3.2, lambda tl: screen_scene("03-chat-delivery-por-km.jpg", "Manda su ubicación", "y el delivery se cobra por km.", tl, 3.2, scroll_px=200)))
scenes.append((3.4, lambda tl: screen_scene("06-pedido-por-validar.jpg", "¿Llegó el pago?", "Pasa a cocina con un toque.", tl, 3.4, scroll_px=200)))
scenes.append((3.4, lambda tl: screen_scene("07-cliente-sigue-su-pedido.jpg", "Y el cliente ve en su chat", "cuándo va en camino.", tl, 3.4, scroll_px=230)))

END_BASE = paper(W, H)
def ending(tl):
    im = END_BASE.copy()
    write(im, "Adiós,", X, line_y(8), 190, reveal=rv(tl, 0.0, 0.6))
    b2 = write(im, "cuaderno.", X, line_y(11), 190, reveal=rv(tl, 0.6, 1.3))
    if tl > 1.4:
        underline(im, b2[0], b2[2], b2[3] + 8, prog=rv(tl, 1.4, 1.8), width=10)
    write(im, "La hamburguesería", X, line_y(14), 76, RED, reveal=rv(tl, 1.9, 2.5))
    write(im, "@itconectados", X, line_y(16), 70, (110, 110, 130), kind="kalam", reveal=rv(tl, 2.3, 2.9))
    return im
scenes.append((3.4, ending))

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
                fn(w - acc).convert("RGB").save(f"/tmp/still_{w:05.1f}.jpg", quality=85)
        acc += d
    sys.exit()

wav = OUT + ".wav"
engine.music(wav, total, bpm=96, cuts=cuts)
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
