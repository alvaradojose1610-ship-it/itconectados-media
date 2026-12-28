import sys;sys.path.insert(0,__file__.rsplit('/',2)[0]+'/lib')
from musica import *
D=15;p=Pista(D);B=60/112
prog=[(60,64,67,71),(57,60,64,67),(62,65,69,72),(55,59,62,65)]
mel=[76,None,79,None,83,79,None,76, 72,None,76,None,79,76,None,74]
k=0
while k*B/2<D:
    t=k*B/2;bar=k//8;ch=prog[bar%4];s=k%8
    if t>1.6 and s in(0,4): p.pon(t,bombo(),.55)
    if t>1.6 and s in(2,6): p.pon(t,palma(),.3)
    p.pon(t,shaker(),.16 if s%2 else .09,.3)
    if s in(0,3,6): p.pon(t,bajo(ch[0]-24,.4),.42)
    if s in(1,3,5,7): p.pon(t,acorde([c for c in ch],.22,14),.2,-.3)
    m=mel[(k)%16]
    if m: p.pon(t,marimba(m+(bar%4==2)*2-(bar%4==3)*0),.3,.2)
    k+=1
for i,t in enumerate([.0,.1,.18,.35,.45,.6,.75,.82]): p.pon(t,plop(380+70*i),.4)
for t in(3.55,4.95,5.85,6.85,9.45,11.0): p.pon(t,toque(),.55)
p.pon(7.05,campana(),.25);p.pon(8.75,campana(),.42)
p.pon(2.0,barrido(1),.5);p.pon(7.4,barrido(1.4),.7);p.pon(11.4,barrido(1.2),.5);p.pon(12.1,plop(300),.6);p.pon(12.2,motor(),.28)
p.guarda(sys.argv[1],.6)
