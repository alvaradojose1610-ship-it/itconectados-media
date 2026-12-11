"""Reel HABLADO de ópticas: voz en off (Kokoro TTS, voz ef_dora) + subtítulos + pantallas de Óptica 2.0.
Uso: python3 reel_hablado_opticas.py CARPETA_VOZ CARPETA_CAPTURAS salida.mp4
CARPETA_VOZ: 0.wav..5.wav + meta.json (de vo.py). CARPETA_CAPTURAS: celular-*.png de optica-2.0/capturas.
"""
import sys, json, subprocess, wave
import numpy as np
sys.path.insert(0, "/home/user/itconectados-media/reels-dic/src")
from engine import *
from PIL import Image, ImageDraw

VO, CAP, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
meta = json.load(open(f"{VO}/meta.json"))
LINES, VD = meta["lines"], meta["dur"]
GAP = 0.35


def shot(name):
    im = Image.open(f"{CAP}/celular-{name}.png").convert("RGB").crop((820, 80, 1600, 1758))
    if name == "pacientes":  # se omite la primera tarjeta de paciente
        top = im.crop((0, 0, 780, 520)); rest = im.crop((0, 875, 780, im.height))
        n = Image.new("RGB", (780, top.height + rest.height), "white")
        n.paste(top, (0, 0)); n.paste(rest, (0, top.height)); im = n
    PW = 600
    return im.resize((PW, int(im.height * PW / 780)), Image.LANCZOS)


PW, VH, PY = 600, 900, 520  # ancho pantalla, alto visible, y de la pantalla


def phone(img, scr, t, d):
    x0 = (W - PW) // 2
    a = ease_out(t / 0.35)
    y = PY + int((1 - a) * 80)
    card(img, (x0 - 16, y - 16, x0 + PW + 16, y + VH + 16), (255, 255, 255), border=(0, 0, 0), r=44)
    maxs = max(0, scr.height - VH)
    s = int(maxs * ease_out(max(0, t - 0.8) / max(0.1, d - 1.2)) * 0.85)
    view = scr.crop((0, s, PW, s + VH))
    m = Image.new("L", (PW, VH), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, PW, VH], radius=32, fill=255)
    img.paste(view, (x0, y), m)
    pill(img, "Datos de ejemplo", W // 2, y + VH + 70, 30, (60, 62, 75), PAPER, alpha=a)


def subtitles(img, text, t, vdur, hl):
    words = text.split()
    chunks, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= 4 or w[-1] in ".,:?":
            chunks.append(" ".join(cur)); cur = []
    if cur:
        chunks.append(" ".join(cur))
    tot = sum(len(c) for c in chunks)
    acc = 0
    for c in chunks:
        dur = vdur * len(c) / tot
        if acc <= t < acc + dur or (c is chunks[-1] and t >= acc):
            text_block(img, c, 1585, 58, (255, 255, 255), highlight=hl, maxw=960)
            return
        acc += dur


def screen_scene(name, head, hl_head, line, hl_sub):
    scr = shot(name)
    def f(t, d):
        img = background(t)
        pill(img, "SISTEMA PARA ÓPTICAS", W // 2, 140, 34, ORANGE, (255, 255, 255))
        text_block(img, head, 215, 82, PAPER, highlight=hl_head, maxw=940, scale=1.06 - 0.06 * ease_out(t / 0.3))
        phone(img, scr, t, d)
        subtitles(img, line, t, VD[LINES.index(line)], hl_sub)
        return img
    return f


def s_hook(t, d):
    img = background(t)
    pill(img, "SISTEMA PARA ÓPTICAS", W // 2, 520, 44, ORANGE, (255, 255, 255), alpha=ease_out(t / 0.15))
    sc = 1.12 - 0.12 * ease_out(t / 0.35)
    text_block(img, "¿Tu óptica todavía vive en un cuaderno?", 650, 124, PAPER, scale=sc, highlight="cuaderno",
               maxw=int(940 * sc))
    return img


def s_end(t, d):
    img = background(t)
    sc = 0.8 + 0.2 * ease_back(t / 0.3)
    text_block(img, "Tu óptica, en una sola pantalla", 470, 112, PAPER, scale=sc, highlight="pantalla")
    a = ease_out((t - 1.2) / 0.3)
    if a > 0:
        text_block(img, "Comenta ÓPTICA y te lo mostramos en 15 minutos", 1020, 64, GREY, fnt=FM, alpha=a,
                   maxw=860, highlight="óptica")
        logo(img, y=1400)
    return img


S = [
    (s_hook, VD[0]),
    (screen_scene("inicio", "Tu día completo", "completo", LINES[1], "vendido cobrado deben"), VD[1]),
    (screen_scene("pacientes", "Cada paciente y lo que debe", "debe", LINES[2], "debe clic"), VD[2]),
    (screen_scene("monturas", "Monturas con inventario real", "inventario", LINES[3], "inventario qr"), VD[3]),
    (screen_scene("ventas", "¿Pagada o pendiente?", "pendiente", LINES[4], "pagada pendiente"), VD[4]),
    (s_end, VD[5] + 1.0),
]
scenes = [(round((vd + GAP) * FPS) / FPS, fn) for fn, vd in S]
total = render(scenes, OUT + ".silent.mp4", bpm=104)

# mezcla: voz al frente + música de fondo baja
starts, acc = [], 0.0
for d, _ in scenes:
    starts.append(acc); acc += d
inputs = ["-i", OUT + ".silent.mp4"]
fl = []
for i in range(6):
    inputs += ["-i", f"{VO}/{i}.wav"]
    ms = int((starts[i] + (0.12 if i else 0.05)) * 1000)
    fl.append(f"[{i+1}:a]aresample=44100,pan=stereo|c0=c0|c1=c0,adelay={ms}|{ms},volume=1.9[v{i}]")
fl.append("[0:a]volume=0.13[m]")
fl.append("[m]" + "".join(f"[v{i}]" for i in range(6)) + "amix=inputs=7:normalize=0,alimiter=limit=0.95[a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fl), "-map", "0:v", "-map", "[a]",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT], check=True)
print(total)
