import sys;sys.path.insert(0,__file__.rsplit('/',2)[0]+'/lib')
from musica import *
from musica import _t
# House suave a 120: un clic por cada uña que pasa, el acorde entra cuando sale el color.
D=13;p=Pista(D);B=.5
def paso(t): return 8*t if t<3.4 else 27.2+4.8*(1-(1-min(1,(t-3.4)/1.6))**(8/3))
k=0
for i in range(int(5.1*1000)):
    if paso(i/1000)>=k+.6:
        p.pon(i/1000,plop(620+45*(k%12),.07),.5,(-.35,.35)[k%2]);p.pon(i/1000,hat(),.16);k+=1
def rhodes(ms,d=1.1):
    t=_t(d);x=0
    for m in ms:
        f=nota(m);x=x+np.sin(2*np.pi*f*t+1.6*np.exp(-t*5)*np.sin(2*np.pi*f*2*t))*np.exp(-t*2.8)
    return (x/len(ms)*np.minimum(1,t/.006)).astype(np.float32)
AC=[((57,60,64,67),33),((62,65,69,72),38),((55,59,62,65),31),((60,64,67,71),36)]
for b in range(26):
    t=b*B;c,r=AC[(b//4)%4];on=t>=5
    if t<4.5 or on: p.pon(t,bombo(),.62)
    if b%2 and(t<4 or on): p.pon(t,palma(),.3)
    p.pon(t+.25,shaker(),.25,.3)
    if b%4==0: p.pon(t,rhodes(c),.34 if on else .17)
    if on and b%4 in(1,3): p.pon(t+.25,rhodes(c,.5),.26,-.2)
    if on:
        for o,n in((0,0),(.25,12),(.375,7)): p.pon(t+o,bajo(r+n,.24,8),.36)
p.pon(4.3,barrido(.7),.5);p.pon(5,campana(),.5)
for x in(6.15,7.45,8.6): p.pon(x,toque(),.8)
p.pon(8.8,campana(),.32);p.pon(10.2,barrido(.8),.5)
for j,m in enumerate((72,76,79,83,84)): p.pon(11+j*.125,marimba(m),.3,(-.3,.3)[j%2])
p.guarda(sys.argv[1],.35)
