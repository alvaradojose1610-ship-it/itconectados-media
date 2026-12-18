"""Adiós al cuaderno · Ep. 1: el cuaderno de citas del consultorio. Uso: python3 reel_ep1_consultorio.py salida.mp4 carpeta_capturas"""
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
    """Hoja del cuaderno en el tiempo global t (0..11)."""
    im = BASE.copy()
    write(im, "Adiós al cuaderno · Ep. 1", X, line_y(1), 64, RED)
    write(im, "Soy el cuaderno de citas", X, line_y(3), 98)
    write(im, "de un consultorio.", X, line_y(4) + 30, 98)
    b1 = write(im, "Lunes 8:00 — Ana T.", X, line_y(7), 88, reveal=rv(t, 0.25, 1.0))
    b2 = write(im, "Lunes 8:00 — Luisa G.", X, line_y(8), 88, reveal=rv(t, 1.0, 1.8))
    if t > 1.9:
        circle(im, (b1[0], b1[1], b1[0] + 300, b2[3]), prog=rv(t, 1.9, 2.5), pad=16)
    write(im, "¡a la misma hora!", X + 200, line_y(9) + 10, 80, RED, reveal=rv(t, 2.5, 3.3), rot=3)
    b = write(im, "Martes 3:00 — Pedro", X, line_y(11), 88, reveal=rv(t, 4.0, 4.8))
    if t > 4.9:
        strike(im, b, prog=rv(t, 4.9, 5.4))
    write(im, "no vino. tampoco avisó.", X + 40, line_y(12), 78, RED, reveal=rv(t, 5.4, 6.2))
    write(im, "Depósito: \"te lo paso mañana\"", X, line_y(14), 72, reveal=rv(t, 6.5, 7.5))
    write(im, "(mañana nunca llegó)", X + 250, line_y(15), 74, RED, reveal=rv(t, 7.6, 8.3), rot=-2)
    write(im, "Y si alguien cancela...", X, line_y(17), 74, reveal=rv(t, 8.6, 9.5))
    write(im, "me entero cuando ya es tarde.", X, line_y(18), 72, reveal=rv(t, 9.5, 10.5))
    return im

def phone_frame(shot_path, scroll, crop_h=800):
    shot = Image.open(os.path.join(SHOTS, shot_path)).convert("RGB")
    return shot

DESK_IMG = Image.new("RGB", (W, H), DESK)

def screen_scene(shot_name, line1, line2, tl, dur, scroll_px=0, enter=True):
    im = DESK_IMG.copy()
    shot = Image.open(os.path.join(SHOTS, shot_name)).convert("RGB")
    vis = 600  # alto visible del screenshot (de 800)
    off = int(scroll_px * ease(rv(tl, 0.8, dur - 0.3)))
    crop = shot.crop((0, off, 390, off + vis))
    ph = phone(crop, 700)
    dy = int((1 - ease(rv(tl, 0, 0.45))) * 500) if enter else 0
    py = 520 + dy
    im.paste(ph, ((W - ph.width) // 2, py), ph)
    write(im, line1, 90, 330, 84, WHITE, reveal=rv(tl, 0.2, 0.9))
    write(im, line2, 90, 425, 84, WHITE, reveal=rv(tl, 0.9, 1.6))
    tag(im, "Datos de ejemplo", 300, py + ph.height + 70, 48, rot=-5)
    return im

# --- escenas: (duración, fn(tl)) ---
T_PAGE = 11.2
T_RIP = 1.0
scenes = []
scenes.append((T_PAGE, lambda tl: page_content(tl)))

FINAL_PAGE = page_content(99)
FIRST_SCREEN = screen_scene("4-agenda-dueno.jpg", "Cada cita en su hora.", "Nadie se pisa.", 0.0, 3.6, enter=False)
def rip(tl):
    p = ease(tl / T_RIP)
    under = DESK_IMG.copy()
    # pantalla debajo, quieta
    under = FIRST_SCREEN.copy()
    # parte de abajo de la hoja (queda pegada) se va desvaneciendo hacia abajo
    piece = torn_piece(FINAL_PAGE, int(H * 0.98), seed=8)
    ang = 14 * p
    pr = piece.rotate(ang, resample=Image.BICUBIC, center=(0, 0), expand=False)
    under.paste(pr, (int(-80 * p), int(-H * 1.05 * p)), pr)
    return under
scenes.append((T_RIP, rip))
scenes.append((3.6, lambda tl: screen_scene("4-agenda-dueno.jpg", "Cada cita en su hora.", "Nadie se pisa.", tl, 3.6, scroll_px=200, enter=False)))
scenes.append((3.4, lambda tl: screen_scene("2-resumen-deposito.jpg", "El paciente aparta", "con su depósito.", tl, 3.4, scroll_px=200)))
scenes.append((3.6, lambda tl: screen_scene("3-cancelar-cita.jpg", "¿Cancela con tiempo?", "Le queda saldo a favor.", tl, 3.6, scroll_px=200)))

END_BASE = paper(W, H)
def ending(tl):
    im = END_BASE.copy()
    b = write(im, "Adiós,", X, line_y(8), 190, reveal=rv(tl, 0.0, 0.6))
    b2 = write(im, "cuaderno.", X, line_y(11), 190, reveal=rv(tl, 0.6, 1.3))
    if tl > 1.4:
        underline(im, b2[0], b2[2], b2[3] + 8, prog=rv(tl, 1.4, 1.8), width=10)
    write(im, "Ep. 1: el consultorio", X, line_y(14), 76, RED, reveal=rv(tl, 1.9, 2.5))
    write(im, "@itconectados", X, line_y(16), 70, (110, 110, 130), kind="kalam", reveal=rv(tl, 2.3, 2.9))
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
