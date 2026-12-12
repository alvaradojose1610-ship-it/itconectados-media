import sys
sys.path.insert(0, "/home/claude/itconectados-media/reels-dic/src")
from engine import *
img = background(0)
pill(img, "HOY 7:00 PM", W//2, 335, 50, ORANGE, (255,255,255))
y = text_block(img, "Calificando cómo llevas tu negocio", 440, 112, PAPER, highlight="calificando", maxw=940)
text_block(img, "del 0 al 10, sin piedad", y + 20, 56, GREY, fnt=FM)
card(img, (120, 1010, 946, 1410), PAPER)
d = ImageDraw.Draw(img)
rows = [("El cuaderno", "?/10"), ("El Excel", "?/10"), ("Tu memoria", "?/10"), ("Un sistema", "?/10")]
fm = font(FM, 50); fb = font(FB, 56)
for i, (n, s) in enumerate(rows):
    yy = 1045 + i * 88
    d.text((175, yy), n, font=fm, fill=BG)
    d.text((890 - fb.getlength(s), yy - 4), s, font=fb, fill=VIOLET if i == 3 else ORANGE)
    if i < 3:
        d.line([(175, yy + 78), (890, yy + 78)], fill=(205, 204, 198), width=2)
text_block(img, "Míralo hoy a las 7 en el perfil", 1478, 58, LIME, maxw=900)
pill(img, "@itconectados", W//2, 1610, 46, VIOLET, (255,255,255))
img.save(sys.argv[1], quality=92)
