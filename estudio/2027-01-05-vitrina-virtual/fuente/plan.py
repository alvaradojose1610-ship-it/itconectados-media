import json,wave,sys,subprocess
sys.path.insert(0,'/home/user/itconectados-media/estudio/lib')
V='/tmp/w/voz/'
G=[["¿Y si tus|clientes","se prueban|los lentes","sin salir|de su casa?"],
["Esta es la|vitrina virtual","Las monturas|de tu óptica","con foto|y precio","en un solo|enlace"],
["Tocan “probar|en vivo”","encienden|la cámara","y se ven con la|montura puesta"],
["Giran la cara","y los lentes|los siguen","Cambian de color|con un toque"],
["¿Les gustó?","La agregan|al carrito","y te escriben|por WhatsApp"]]
S=[.15,3.95,9.6,15.0,19.75,24.9]
dur=[float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',V+f'v{i}_0.wav'])) for i in range(6)]
dur=[min(d,json.load(open(V+f'v{i}_0.json'))[-1][2]+.25) for i,d in enumerate(dur)]
caps=[]
for i,g in enumerate(G):
    w=json.load(open(V+f'v{i}_0.json'));n=[len(c.replace('|',' ').split()) for c in g];ok=sum(n)==len(w);k=0;print(i,ok,len(w),sum(n));L=[]
    tot=sum(len(c) for c in g);ac=0
    for c,m in zip(g,n):
        L.append(w[k][1] if ok else dur[i]*ac/tot);k+=m;ac+=len(c)
    for j,c in enumerate(g): caps.append(dict(a=round(S[i]+L[j]-.05,2) if j else round(S[i]-.1,2),b=round(S[i]+(L[j+1]-.05 if j+1<len(g) else dur[i]+.35),2),l=c.split('|')))
caps[-1]['b']=24.75
END=round(S[5]+dur[5]+1.0,2)
seg=[dict(a=0,k='hook',n=132),
dict(a=3.75,k='cat',n=198,v=1.14,w=[[0,700],[3.6,700],[4.6,820],[5.6,700]],y=[[0,1130],[3.6,1130],[4.6,1250],[5.6,1130]],r=[[0,-.05],[1.2,0]]),
dict(a=9.4,k='prob',n=366,w=[[0,700],[2,700],[2.9,1010],[7.7,1010],[8.35,700],[13,700]],y=[[0,1130],[2,1130],[2.9,1420],[7.7,1420],[8.35,1130]],taps=[[1.05,44,405.6],[8.5,178,634.9],[9.3,290,634.9],[10.1,324,634.9],[11.3,195,729]]),
dict(a=21.6,k='cart',n=150,w=[[0,700],[.9,700],[1.7,960],[3.9,960]],y=[[0,1130],[.9,1130],[1.7,1395]],taps=[[.5,316,36]]),
dict(a=24.75,k='fin',im=330)]
json.dump(dict(dur=END,caps=caps,seg=seg),open('/tmp/w/plan.json','w'),ensure_ascii=False);print(END,dur)
from musica import *
import numpy as np
# Bossa ligera a 116, piano eléctrico y clave: distinta a las piezas anteriores
p=Pista(END);B=60/116
ac=[[60,64,67,71],[57,60,64,67],[62,65,69,72],[55,59,65,69]];bj=[36,33,38,31];nb=int(END/B)+1
for i in range(0,nb,4):
    q=(i//4)%4
    for o in(0,1.5,2.5): p.pon((i+o)*B,acorde(ac[q],.55,6),.5,-.15)
    p.pon(i*B,bajo(bj[q],.6,3.5),.75);p.pon((i+1.5)*B,bajo(bj[q]+7,.3,5),.5);p.pon((i+2)*B,bajo(bj[q]+7,.6,4),.6)
for i in range(nb*2): p.pon(i*B/2,shaker(),.3 if i%2 else .18,.35)
for i in range(0,nb,8):
    for o in(0,1.5,3,5,6.5): p.pon((i+o)*B,plop(1300,.05),.3,-.4)
for i,m in enumerate([76,79,83,81,None,79,76,None,77,81,84,83,None,81,79,None]*8):
    if m and i*B*1<END: p.pon(i*B,marimba(m-0),.16,.3)
mus='/tmp/w/mus.wav';p.guarda(mus,1.2,.08)
f=Pista(END)
for k in range(1,6): f.pon(k*.6,toque(),.5)
f.pon(3.55,barrido(.5),.6)
for t in(10.45,17.9,18.7,19.5,20.7,22.1): f.pon(t,toque(),.9)
f.pon(11.45,campana(),.35);f.pon(21.4,barrido(.35),.4);f.pon(24.55,barrido(.45),.6);f.pon(26.05,campana(),.4)
f.b*=.5
b=f.b[:f.n];w=wave.open('/tmp/w/fx.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(b,-1,1)*32767).astype('<i2').tobytes());w.close()
inp=[];fl='';
for i in range(6): inp+=['-i',V+f'v{i}_0.wav'];d=int(S[i]*1000);fl+=f'[{i}]atrim=0:{dur[i]},afade=t=out:st={dur[i]-.08}:d=0.08,aresample=44100,loudnorm=I=-16:TP=-2,aresample=44100,aformat=channel_layouts=stereo,adelay={d}|{d}[a{i}];'
fl+=''.join(f'[a{i}]' for i in range(6))+f'amix=6:normalize=0,apad=whole_dur={END},asplit[v][k];[6]volume=.42[m];[m][k]sidechaincompress=threshold=.03:ratio=5:attack=15:release=300[md];[v][md][7]amix=3:normalize=0,loudnorm=I=-14:TP=-1.5,aresample=44100,atrim=0:{END}[o]'
subprocess.run(['ffmpeg','-y','-loglevel','error',*inp,'-i',mus,'-i','/tmp/w/fx.wav','-filter_complex',fl,'-map','[o]','/tmp/w/audio.wav'],check=True)
