import sys;sys.path.insert(0,__file__.rsplit('/',2)[0]+'/lib')
from musica import *
# Aire de gaita en 6/8 (melodía propia): tambora, charrasca, furro y cuatro. Negra con puntillo a 126.
D=14;p=Pista(D);B=60/126;C=B/3
def furro(m): 
    t=_t(.3);f=nota(m)*(1+.25*np.exp(-t*14));ph=2*np.pi*np.cumsum(f)/SR
    return ((np.sin(ph)+.5*np.sin(2*ph)+.35*np.sin(3*ph))*np.exp(-t*8)*np.minimum(1,t/.012)*.7).astype(np.float32)
def cuatro(ms,baja=True):
    x=np.zeros(int(.4*SR),np.float32)
    for i,m in enumerate(ms if baja else ms[::-1]):
        t=_t(.32);o=int(i*.007*SR);f=nota(m)
        y=sum(np.sin(2*np.pi*f*h*t)*np.exp(-t*(9+3*h))/h for h in range(1,8));x[o:o+len(t)]+=(y*np.minimum(1,t/.002)*.3).astype(np.float32)
    return x
from musica import _t
AC=[(57,60,64,69),(59,62,65,68),(59,62,65,68),(57,60,64,69),(57,62,65,69),(57,60,64,69),(56,59,62,64),(57,60,64,69)]
RA=[45,40,40,45,50,45,40,45]
# melodía en corcheas, dos pulsos por compás
ME=[76,None,76,77,76,74, 74,None,71,68,None,None, 71,None,71,74,72,71, 72,None,69,69,None,None,
    74,None,74,77,76,74, 76,None,72,69,None,72, 71,72,74,76,80,83, 81,None,None,81,None,None]
n=int(D/C)
for k in range(n):
    t=k*C;s=k%6;bar=(k//6)%8;lleno=t>2.55
    p.pon(t,ruido(.09,48 if s%3 else 26)*.8,.30 if s%3==0 else .17,.35)            # charrasca
    if s in(0,3): p.pon(t,furro(RA[bar] if s==0 else RA[bar]+7),.42)
    if lleno and s in(0,3): p.pon(t,bombo(),.5)
    if lleno and s in(2,5): p.pon(t,plop(210,.16),.38,-.2)                          # palo de tambora
    if s in(0,2,3,5): p.pon(t,cuatro(AC[bar],s in(0,3)),.30 if s in(0,3) else .2,-.35)
    m=ME[(k)%48]
    if m and lleno: p.pon(t,marimba(m,.5),.34,.15);p.pon(t,acorde([m-12],.3,8),.13,.15)
for i in range(27): p.pon(2.75+i*.215,plop(330+i*22,.1),.22,(-.4,.4)[i%2])
p.pon(.75,toque(),.6);p.pon(2.0,barrido(.8),.55);p.pon(8.8,barrido(1.1),.7);p.pon(9.9,campana(),.45);p.pon(10.5,plop(520),.4);p.pon(13.3,barrido(.7),.4)
for d in(9.9,10.35,11.1,11.9): p.pon(d,ruido(1.1,5,.8),.13,(d*7%2)-1)
p.guarda(sys.argv[1],.12)
