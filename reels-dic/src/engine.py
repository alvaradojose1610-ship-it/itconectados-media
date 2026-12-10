"""Motor simple para reels 1080x1920 con texto animado + música sintetizada."""
import math, subprocess, wave, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
BG = (17, 19, 24)
PAPER = (244, 243, 239)
VIOLET = (108, 75, 255)
LIME = (215, 255, 58)
ORANGE = (255, 90, 31)
RED = (255, 70, 70)
GREY = (150, 152, 165)
FB = "/tmp/Poppins-ExtraBold.ttf"
FM = "/tmp/Poppins-Medium.ttf"
_fc = {}


def font(path, size):
    k = (path, size)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(path, size)
    return _fc[k]


def ease_out(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def ease_back(x):
    x = max(0.0, min(1.0, x))
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def wrap(text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if f.getlength(t) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def background(t, dark=True):
    img = Image.new("RGB", (W, H), BG if dark else PAPER)
    d = ImageDraw.Draw(img)
    col = (28, 31, 40) if dark else (226, 225, 220)
    off = int(t * 20) % 60
    for x in range(-60 + off, W, 60):
        d.line([(x, 0), (x, H)], fill=col, width=1)
    for y in range(-60 + off, H, 60):
        d.line([(0, y), (W, y)], fill=col, width=1)
    return img


def text_block(img, text, y, size, color, fnt=FB, scale=1.0, alpha=1.0,
               highlight=None, maxw=920, line_gap=1.12, center_x=W // 2):
    """Dibuja texto centrado; highlight = palabra(s) con fondo lima. Devuelve y final."""
    size_s = max(8, int(size * scale))
    f = font(fnt, size_s)
    lines = wrap(text, f, maxw)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    lh = int(size_s * line_gap)
    cy = y
    hl = set((highlight or "").lower().split())
    pad = size_s * 0.14
    sp = f.getlength(" ")
    def is_hl(wd):
        return bool(hl) and wd.lower().strip(".,:¿?¡!\"'") in hl
    for ln in lines:
        wds = ln.split()
        widths = [f.getlength(w) + (2 * pad if is_hl(w) else 0) for w in wds]
        lw = sum(widths) + sp * (len(wds) - 1)
        cx = center_x - lw / 2
        for wd, wv in zip(wds, widths):
            ww = f.getlength(wd)
            if is_hl(wd):
                d.rounded_rectangle([cx, cy + size_s * 0.12, cx + wv, cy + size_s * 1.18],
                                    radius=int(size_s * 0.15), fill=LIME + (255,))
                d.text((cx + pad, cy), wd, font=f, fill=BG + (255,))
            else:
                d.text((cx, cy), wd, font=f, fill=color + (255,))
            cx += wv + sp
        cy += lh
    if alpha < 1:
        a = layer.split()[3].point(lambda p: int(p * alpha))
        layer.putalpha(a)
    img.paste(layer, (0, 0), layer)
    return cy


def pill(img, text, cx, cy, size, bg, fg, alpha=1.0):
    f = font(FB, size)
    tw = f.getlength(text)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    pw, ph = tw + size * 1.2, size * 1.6
    d.rounded_rectangle([cx - pw / 2, cy - ph / 2, cx + pw / 2, cy + ph / 2], radius=int(ph / 2),
                        fill=bg + (int(255 * alpha),))
    d.text((cx - tw / 2, cy - size * 0.68), text, font=f, fill=fg + (int(255 * alpha),))
    img.paste(layer, (0, 0), layer)


def card(img, box, fill, border=(0, 0, 0), shadow=VIOLET, r=28):
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = box
    d.rounded_rectangle([x0 + 14, y0 + 14, x1 + 14, y1 + 14], radius=r, fill=shadow)
    d.rounded_rectangle(box, radius=r, fill=fill, outline=border, width=5)


def logo(img, dark=True, y=1700):
    pill(img, "@itconectados", W // 2, y, 46, VIOLET, (255, 255, 255))


def progress(img, t, total):
    d = ImageDraw.Draw(img)
    d.rectangle([0, H - 14, int(W * t / total), H], fill=LIME)


# ---------------- música ----------------
SR = 44100


def _env(n, a=0.005, r=0.2):
    t = np.arange(n) / SR
    e = np.minimum(1, t / a) * np.exp(-t / r)
    return e


def music(path, dur, bpm=118, cuts=()):
    n = int(dur * SR)
    out = np.zeros(n)
    beat = 60 / bpm
    # progresión Am F C G (una barra cada una)
    roots = [220.0, 174.61, 130.81, 196.0]
    chords = [[220, 261.63, 329.63], [174.61, 220, 261.63], [130.81, 164.81, 196], [196, 246.94, 293.66]]
    nb = int(dur / beat) + 1
    rng = np.random.default_rng(3)
    for b in range(nb):
        s = int(b * beat * SR)
        if s >= n:
            break
        bar = (b // 4) % 4
        # kick
        kl = int(0.25 * SR)
        tt = np.arange(kl) / SR
        f = 55 + 90 * np.exp(-tt * 30)
        k = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 9)
        e = min(n, s + kl)
        out[s:e] += 0.9 * k[:e - s]
        # clap en 2 y 4
        if b % 2 == 1:
            cl = int(0.15 * SR)
            c = rng.standard_normal(cl) * np.exp(-np.arange(cl) / SR * 25)
            c = np.convolve(c, np.ones(4) / 4, mode="same")
            e = min(n, s + cl)
            out[s:e] += 0.35 * c[:e - s]
        # hat en contratiempo
        hs = s + int(beat / 2 * SR)
        hl = int(0.05 * SR)
        if hs + hl < n:
            h = rng.standard_normal(hl) * np.exp(-np.arange(hl) / SR * 80)
            h = h - np.convolve(h, np.ones(6) / 6, mode="same")
            out[hs:hs + hl] += 0.25 * h
        # bajo (corcheas)
        for half in (0, 1):
            bs = s + int(half * beat / 2 * SR)
            bl = int(beat / 2 * SR * 0.9)
            if bs + bl >= n:
                continue
            tt = np.arange(bl) / SR
            fr = roots[bar] / 2
            bb = (np.sin(2 * np.pi * fr * tt) + 0.3 * np.sin(2 * np.pi * fr * 2 * tt)) * _env(bl, 0.005, 0.15)
            out[bs:bs + bl] += 0.35 * bb
        # pad / pluck del acorde en cada tiempo
        pl = int(beat * SR)
        if s + pl < n:
            tt = np.arange(pl) / SR
            p = sum(np.sin(2 * np.pi * fq * 2 * tt) for fq in chords[bar]) / 3
            out[s:s + pl] += 0.12 * p * _env(pl, 0.01, 0.25)
    # whoosh en cada corte
    for c in cuts:
        s = int(max(0, c - 0.18) * SR)
        wl = int(0.3 * SR)
        if s + wl >= n:
            continue
        w = rng.standard_normal(wl)
        w = np.convolve(w, np.ones(12) / 12, mode="same")
        env = np.sin(np.linspace(0, np.pi, wl)) ** 2
        out[s:s + wl] += 0.5 * w * env
    # fade out
    fo = int(0.6 * SR)
    out[-fo:] *= np.linspace(1, 0, fo)
    out = out / (np.max(np.abs(out)) + 1e-9) * 0.89
    pcm = (out * 32767).astype(np.int16)
    st = np.stack([pcm, pcm], axis=1)
    with wave.open(path, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(st.tobytes())


def render(scenes, out_mp4, bpm=118):
    """scenes: lista de (duración, función(img_t_local, t_local, dur) -> Image)."""
    total = sum(d for d, _ in scenes)
    cuts, acc = [], 0
    for d, _ in scenes[:-1]:
        acc += d
        cuts.append(acc)
    wav = out_mp4 + ".wav"
    music(wav, total, bpm=bpm, cuts=cuts)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "19",
                          "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
                          out_mp4], stdin=subprocess.PIPE)
    t0 = 0
    for d, fn in scenes:
        nf = int(round(d * FPS))
        for i in range(nf):
            tl = i / FPS
            img = fn(tl, d)
            progress(img, t0 + tl, total)
            p.stdin.write(img.tobytes())
        t0 += d
    p.stdin.close()
    p.wait()
    return total
