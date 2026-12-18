"""Historia 18-dic-2026: teaser HOY 7 PM del carrusel de lanzamiento de "Adiós al cuaderno"."""
import sys
from PIL import ImageDraw
from cuaderno import *

W, H = 1080, 1920
X = MX + 40
im = paper(W, H)

b = write(im, "Nota para hoy:", X, line_y(1), 74, RED)
underline(im, b[0], b[2], b[3] + 10)
b = write(im, "HOY 7 PM", X + 60, line_y(4), 160)
circle(im, b, pad=16, width=7)

write(im, "Yo soy el cuaderno", X, line_y(7), 96)
write(im, "de tu negocio.", X, line_y(8), 96)

write(im, "El fiado, las citas, la caja...", X, line_y(10), 76)
b = write(im, "todo está en mí.", X, line_y(11), 76)
write(im, "(más o menos)", b[2] + 20, line_y(11), 62, RED, rot=-3)

write(im, "Y esta noche empiezan", X, line_y(13), 86)
b = write(im, "a botarme.", X, line_y(14), 86)
strike(im, b)
b2 = write(im, "a jubilarme.", b[2] + 30, line_y(14) - 8, 86, RED, rot=4)

write(im, "Serie nueva en el perfil.", X, line_y(16), 80)

b = write(im, "Adiós, cuaderno.", X, line_y(18), 120)
underline(im, b[0], b[2], b[3] + 8, width=8)
write(im, "@itconectados", W - 330, line_y(19) + 20, 46, (120, 120, 140), kind="kalam")

# mancha de café
d = ImageDraw.Draw(im)
d.ellipse([885, 640, 1065, 820], outline=(196, 160, 112), width=12)

im.convert("RGB").save(sys.argv[1], quality=92)
print("ok")
