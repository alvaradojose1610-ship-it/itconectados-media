import sys;sys.path.insert(0,__file__.rsplit('/',2)[0]+'/lib')
from musica import *
# Swing a 100: contrabajo que camina, chasquidos y marimba. Nada de bombo electrónico.
D=12;p=Pista(D);B=.6
baj=[38,41,45,48,43,47,50,47,36,40,43,47,45,49,52,49,38,41,45,48]
ac=[[62,65,69,72],[59,65,67,71],[60,64,67,71],[61,64,67,70],[62,65,69,72]]
mel={0:81,.667:79,1:77,2.667:76,3:77,4:74,5.667:79,6:77,7:74,8:76,8.667:79,9:83,10.667:81,11:79,12:76,13.667:77,14:79,14.667:81,16:84,17:81,17.667:79,18:77}
for i,m in enumerate(baj):
    t=i*B;p.pon(t,bajo(m,.55,4),.8)
    if i%2: p.pon(t,palma(),.42,.2)
    p.pon(t,shaker(),.35,-.3);p.pon(t+B*.667,shaker(),.22,-.3)
    if i%4==0: p.pon(t+B*.667,acorde(ac[i//4],.5,6),.5)
    if i%4==2: p.pon(t+B*.667,acorde(ac[i//4],.3,9),.35)
for b,m in mel.items(): p.pon(b*B,marimba(m),.42,.25)
for t in(.62,2.85,5.1): p.pon(t,campana()[:int(.7*SR)],.32,.1);p.pon(t,toque(),.7)
for t in(2.2,4.42,6.75): p.pon(t,barrido(.6),.7)
p.pon(8.02,plop(300),1);p.pon(8.08,campana(),.6);p.pon(11.1,barrido(.8),.8)
p.guarda(sys.argv[1],.15,.1)
