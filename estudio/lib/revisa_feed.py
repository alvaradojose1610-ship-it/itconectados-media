"""Revisa que una portada nueva no se parezca a las últimas del feed.
uso: python3 lib/revisa_feed.py nueva.jpg [siguiente.jpg ...] -- última.jpg penúltima.jpg ... (hasta 9)
Crea /tmp/cuadricula.jpg (cómo lo ve un visitante) y sale con error si hay repetición."""
import sys
from PIL import Image
def lee(f):
    im=Image.open(f).convert('RGB');w,h=im.size;H=int(w*4/3)
    if h>H: im=im.crop((0,(h-H)//2,w,(h-H)//2+H))
    return im
def fondo(im):
    # color que más ocupa la portada
    q=im.resize((48,64)).quantize(6);c=max(q.getcolors());return tuple(q.getpalette()[c[1]*3:c[1]*3+3])
a=sys.argv[1:];i=a.index('--');nuevas,feed=a[:i],a[i+1:][:9];todo=[(f,lee(f)) for f in nuevas[::-1]+feed]
W=300;s=Image.new('RGB',(W*3+12,((len(todo)+2)//3)*(W*4//3+6)),'white')
for k,(f,im) in enumerate(todo): s.paste(im.resize((W,W*4//3)),((k%3)*(W+6),(k//3)*(W*4//3+6)))
s.save('/tmp/cuadricula.jpg',quality=90);mal=0
for k in range(len(nuevas)):
    f,im=todo[k];c=fondo(im);d=[sum((x-y)**2 for x,y in zip(c,fondo(o)))**.5 for _,o in todo[k+1:k+10]];ig=[x<55 for x in d]
    ok=not(ig and ig[0]) and sum(ig)<=1;mal|=not ok;print('OK ' if ok else 'REPITE',f,'fondos parecidos entre las 9 anteriores:',sum(ig),'· distancia con la anterior:',round(d[0]) if d else '-')
sys.exit(mal)
