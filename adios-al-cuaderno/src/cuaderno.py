"""Estilo "Adiós al cuaderno": hoja de cuaderno escolar, bolígrafo azul, tachones rojos.
Fuentes (Google Fonts, OFL) en /tmp:
  https://raw.githubusercontent.com/google/fonts/main/ofl/caveat/Caveat%5Bwght%5D.ttf
  https://raw.githubusercontent.com/google/fonts/main/ofl/kalam/Kalam-Bold.ttf
  https://raw.githubusercontent.com/google/fonts/main/ofl/kalam/Kalam-Regular.ttf
"""
import math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

PAPER = (251, 250, 244)
RULE = (178, 205, 232)
MARGIN = (224, 92, 92)
INK = (28, 58, 158)       # bolígrafo azul
RED = (214, 38, 38)       # corrección
DESK = (44, 46, 52)       # lo que hay debajo de la hoja
HOLE = (226, 224, 216)
CAVEAT = "/tmp/Caveat%5Bwght%5D.ttf"
KALAM_B = "/tmp/Kalam-Bold.ttf"
KALAM = "/tmp/Kalam-Regular.ttf"
LINE = 72
TOP = 230
MX = 170  # margen rojo

_fc = {}
def font(size, kind="caveat", weight="Bold"):
    k = (size, kind, weight)
    if k not in _fc:
        if kind == "caveat":
            f = ImageFont.truetype(CAVEAT, size)
            try:
                f.set_variation_by_name(weight)
            except Exception:
                pass
        elif kind == "kalamb":
            f = ImageFont.truetype(KALAM_B, size)
        else:
            f = ImageFont.truetype(KALAM, size)
        _fc[k] = f
    return _fc[k]

def paper(W, H, holes=True):
    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im)
    y = TOP
    while y < H - 20:
        d.line([(0, y), (W, y)], fill=RULE, width=3)
        y += LINE
    d.line([(MX, 0), (MX, H)], fill=MARGIN, width=4)
    d.line([(MX + 8, 0), (MX + 8, H)], fill=MARGIN, width=2)
    if holes:
        for hy in (H * 0.18, H * 0.5, H * 0.82):
            d.ellipse([46, hy - 26, 98, hy + 26], fill=HOLE)
    return im

def line_y(i):
    """baseline of rule i (0 = first rule)."""
    return TOP + i * LINE

def write(im, text, x, baseline, size=78, color=INK, reveal=1.0, kind="caveat", rot=0.0, weight="Bold"):
    """Write text with its baseline on y=baseline. reveal 0..1 uncovers left to right. Returns bbox."""
    f = font(size, kind, weight)
    asc, desc = f.getmetrics()
    w = int(f.getlength(text)) + 20
    h = asc + desc + 20
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(layer).text((10, 10), text, font=f, fill=color + (255,))
    if reveal < 1.0:
        cut = int(w * max(0.0, reveal))
        layer.paste((0, 0, 0, 0), (cut, 0, w, h))
    if rot:
        layer = layer.rotate(rot, resample=Image.BICUBIC, expand=True)
    y = baseline - asc - 10 + int(size * 0.08)
    im.paste(layer, (int(x) - 10, int(y)), layer)
    return (int(x), int(y) + 10, int(x) + w - 20, int(y) + h - 10)

def text_w(text, size=78, kind="caveat", weight="Bold"):
    return font(size, kind, weight).getlength(text)

def scribble_line(d, p0, p1, color=RED, width=7, seed=1, prog=1.0):
    rnd = random.Random(seed)
    x0, y0 = p0; x1, y1 = p1
    n = 14
    pts = []
    for i in range(n + 1):
        t = i / n
        if t > prog: break
        pts.append((x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + rnd.uniform(-3, 3)))
    if len(pts) > 1:
        d.line(pts, fill=color, width=width, joint="curve")

def strike(im, bbox, prog=1.0, seed=3, color=RED):
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = bbox
    ym = (y0 + y1) / 2 + 6
    scribble_line(d, (x0 - 10, ym + 6), (x1 + 10, ym - 6), color, 7, seed, prog)
    if prog > 0.5:
        scribble_line(d, (x0 - 6, ym - 4), (x1 + 6, ym + 8), color, 6, seed + 7, (prog - 0.5) * 2)

def circle(im, bbox, prog=1.0, color=RED, pad=18, width=6):
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = bbox
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    rx, ry = (x1 - x0) / 2 + pad, (y1 - y0) / 2 + pad * 0.8
    pts = []
    n = 60
    for i in range(int(n * 1.08 * prog) + 1):
        a = -2.4 + 2 * math.pi * i / n
        k = 1 + 0.04 * math.sin(i * 0.7)
        pts.append((cx + rx * k * math.cos(a), cy + ry * k * math.sin(a)))
    if len(pts) > 1:
        d.line(pts, fill=color, width=width, joint="curve")

def underline(im, x0, x1, y, prog=1.0, color=RED, seed=5, width=7):
    scribble_line(ImageDraw.Draw(im), (x0, y), (x0 + (x1 - x0), y - 4), color, width, seed, prog)

def arrow(im, p0, p1, color=RED, width=6):
    d = ImageDraw.Draw(im)
    d.line([p0, p1], fill=color, width=width)
    a = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    for s in (2.6, -2.6):
        d.line([p1, (p1[0] + 30 * math.cos(a + s), p1[1] + 30 * math.sin(a + s))], fill=color, width=width)

def rounded(img, r):
    m = Image.new("L", img.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, img.size[0] - 1, img.size[1] - 1], r, fill=255)
    return m

def phone(shot, width):
    """Flat phone mockup (black bezel) around a screenshot, scaled to width."""
    bez = int(width * 0.035)
    sw = width - 2 * bez
    s = shot.convert("RGB").resize((sw, int(shot.height * sw / shot.width)), Image.LANCZOS)
    H = s.height + 2 * bez
    ph = Image.new("RGBA", (width, H), (0, 0, 0, 0))
    ImageDraw.Draw(ph).rounded_rectangle([0, 0, width - 1, H - 1], int(width * 0.11), fill=(14, 14, 16, 255))
    ph.paste(s, (bez, bez), rounded(s, int(width * 0.08)))
    return ph

def tag(im, text, cx, cy, size=46, rot=-4):
    """Etiqueta 'Datos de ejemplo' tipo papelito pegado, escrita en rojo."""
    f = font(size, "kalamb")
    w = int(f.getlength(text)) + 50
    h = size + 40
    lab = Image.new("RGBA", (w, h), (255, 244, 170, 255))
    ImageDraw.Draw(lab).text((25, 12), text, font=f, fill=RED + (255,))
    lab = lab.rotate(rot, resample=Image.BICUBIC, expand=True)
    im.paste(lab, (int(cx - lab.width / 2), int(cy - lab.height / 2)), lab)

def tear_mask(W, H, y, seed=11, amp=26):
    """Mask (L) that is 255 above a jagged tear line around y."""
    rnd = random.Random(seed)
    pts = [(0, 0), (W, 0)]
    x = W
    edge = []
    while x >= 0:
        edge.append((x, y + rnd.uniform(-amp, amp)))
        x -= rnd.randint(18, 42)
    edge.append((0, y + rnd.uniform(-amp, amp)))
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).polygon(pts + edge, fill=255)
    return m, edge

def torn_piece(page, y, seed=11):
    """Return RGBA of the page part above a ragged tear at y, with a white fibrous edge."""
    W, H = page.size
    m, edge = tear_mask(W, H, y, seed)
    piece = page.convert("RGBA")
    piece.putalpha(m)
    d = ImageDraw.Draw(piece)
    d.line(edge, fill=(255, 255, 255, 255), width=8)
    return piece
