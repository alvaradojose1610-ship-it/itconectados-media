import sys;sys.path.insert(0,__file__.rsplit('/',2)[0]+'/lib')
from musica import *
D=13.5;p=Pista(D);B=60/124;k=0
riff=[33,33,45,33,36,33,43,40]
while k*B/4<D:
    t=k*B/4;s=k%16;bar=k//16
    full=t<1.5 or 2.0<t<10 or t>10.55
    if full and s in(0,4,8,12): p.pon(t,bombo(),.75)
    if full and s in(4,12): p.pon(t,palma(),.5)
    if s%4==2: p.pon(t,hat(),.45)
    elif full: p.pon(t,hat(),.13,.4)
    if full and s%2==0: p.pon(t,bajo(riff[s//2]+(5 if bar%4==2 else 0),.2,9),.5)
    if t>10.55 and s in(0,3,6,10): p.pon(t,acorde([57,60,64,69],.3,9),.45)
    k+=1
for i in range(14): p.pon(2.15+i*.56,plop(620 if i%2 else 480),.6,-.4)
for t in(2.9,4.15,5.1,6.3): p.pon(t,toque(),.8,.4)
p.pon(6.35,campana(),.5,.2);p.pon(1.4,barrido(.7),.8);p.pon(9.85,barrido(.8),1);p.pon(10.72,plop(260),.9)
p.guarda(sys.argv[1],.5)
