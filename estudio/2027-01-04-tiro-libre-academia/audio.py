import sys;sys.path.insert(0,__file__.rsplit('/',2)[0]+'/lib')
from musica import *
from musica import _t
# Tribuna: redoblantes de samba a 104, silbato, estadio que crece y estalla en el gol (6.45 s).
D=14;p=Pista(D);S=60/104/4
def silbato(d):
    t=_t(d);f=2900+90*np.sign(np.sin(2*np.pi*32*t));return (np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,t/.01)*np.minimum(1,(d-t)/.03)*.5).astype(np.float32)
def patada(): x=bombo();x[:3000]+=ruido(3000/SR,50,.4)[:3000];return x
def publico(d,sube,baja):
    n=int(d*SR);r=np.random.default_rng(3).standard_normal(n);t=np.arange(n)/SR;F=np.fft.rfft(r);f=np.fft.rfftfreq(n,1/SR)
    F*=np.exp(-((f-750)/520)**2)+.35*np.exp(-((f-1700)/600)**2);y=np.fft.irfft(F,n);y/=np.abs(y).max();return (y*np.minimum(1,t/sube)*np.exp(-np.maximum(0,t-sube)*baja)*(1+.15*np.sin(2*np.pi*5*t))).astype(np.float32)
CAJA=[1,.2,.25,.9,.2,.3,1,.2,.25,.2,.9,.25,1,.2,.8,.3];SURDO={4:1,12:1,14:.5};AGO=[(0,83),(3,83),(6,78),(8,83),(10,83),(13,78)]
n=int(D/S)
for k in range(n):
    t=k*S;s=k%16
    if 5.15<t<6.45: p.pon(t,ruido(.09,32,.7),.15+.35*(t-5.15)/1.3);continue      # redoble mientras vuela el balón
    lleno=t>=6.45;v=.3 if lleno else .2
    p.pon(t,ruido(.1,34,.75),CAJA[s]*v,.15)
    if s in SURDO: p.pon(t,bajo(36,.45,6),.6*SURDO[s]);p.pon(t,bombo(),.35*SURDO[s])
    if s==4 and lleno: p.pon(t,palma(),.3)
    for a,m in AGO:
        if a==s: p.pon(t,marimba(m,.25),.3 if lleno else .15,-.35)
if 1:
    for b,ac in enumerate(((60,64,67,72),(65,69,72,77),(67,71,74,79),(60,64,67,72))*1):
        t=6.45+b*S*8*1.0
        for o in(0,3*S,6*S): p.pon(t+o,acorde(ac,.45,6),.38)
    for b in range(12):
        t=6.45+32*S+b*S*8
        if t<13.4: p.pon(t,acorde(((60,64,67),(65,69,72),(67,71,74),(64,67,72))[b%4],.5,6),.25)
p.pon(0,patada(),.5);p.pon(.38,patada(),.7);p.pon(1.4,patada(),.7);p.pon(1.95,patada(),.7)
p.pon(0,publico(6.4,5.5,.1),.13);p.pon(2.3,barrido(.6),.5);p.pon(3.1,silbato(.14),.22);p.pon(3.3,silbato(.38),.22)
p.pon(5.0,toque(),.9);p.pon(5.15,patada(),1);p.pon(6.45,publico(6.5,.12,.38),.62);p.pon(6.45,bombo(),.9)
for j in range(3): p.pon(6.97+j*.16,plop(170-j*25,.18),.6)
p.pon(8.35,barrido(.4),.4);p.pon(8.75,campana(),.45);p.pon(11.3,barrido(.5),.4);p.pon(13.3,silbato(.3),.12)
p.guarda(sys.argv[1],.3)
