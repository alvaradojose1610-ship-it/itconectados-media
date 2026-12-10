import sys
sys.path.insert(0, "/home/claude/reelgen")
from engine import *
img = background(0)
pill(img, "HOY 7:00 PM", W//2, 420, 52, ORANGE, (255,255,255))
text_block(img, "¿Tu negocio te está dando señales?", 560, 120, PAPER, highlight="señales", maxw=920)
card(img, (130, 1080, 950, 1440), PAPER)
text_block(img, "Inventario en cuaderno, fiado en la memoria, caja a las 11 pm…", 1130, 56, BG, fnt=FM, maxw=720)
text_block(img, "Nuevo reel en el perfil", 1530, 60, LIME, maxw=900)
pill(img, "@itconectados", W//2, 1660, 46, VIOLET, (255,255,255))
img.save(sys.argv[1], quality=92)
