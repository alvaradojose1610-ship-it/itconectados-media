"""Música y efectos originales (sintetizados, sin derechos de terceros). Cada pieza elige un estilo distinto."""
import numpy as np, wave
SR=44100
def nota(m): return 440*2**((m-69)/12)
class Pista:
    def __init__(s,dur): s.n=int(dur*SR); s.b=np.zeros((s.n+SR*3,2),np.float32)
    def pon(s,t,x,v=1,pan=0):
        i=int(t*SR)
        if i<0 or i>=s.n: return
        x=x[:len(s.b)-i]; s.b[i:i+len(x),0]+=x*v*(1-max(0,pan)); s.b[i:i+len(x),1]+=x*v*(1+min(0,pan))
    def guarda(s,f,fade=.5,eco=.0):
        b=s.b
        if eco:
            d=int(.19*SR); 
            for k in(1,2,3): b[d*k:]+=s.b[:-d*k,::-1]*eco**k
        b=b[:s.n]; k=int(fade*SR); b[-k:]*=np.linspace(1,0,k)[:,None]; b=np.tanh(b*1.1); b*=.86/max(1e-6,np.abs(b).max())
        with wave.open(f,'wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((b*32767).astype('<i2').tobytes())
def _t(d): return np.arange(int(d*SR))/SR
def marimba(m,d=.6): t=_t(d);f=nota(m);return (np.sin(2*np.pi*f*t)*np.exp(-t*7)+.35*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*22)+.1*np.sin(2*np.pi*f*9.2*t)*np.exp(-t*50)).astype(np.float32)
def bajo(m,d=.35,dur=5): t=_t(d);f=nota(m);x=np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t)+.15*np.sin(6*np.pi*f*t);return (x*np.exp(-t*dur)*np.minimum(1,t/.004)).astype(np.float32)
def acorde(ms,d=.5,k=5):
    t=_t(d);x=0
    for m in ms:
        for h in range(1,7): x=x+np.sin(2*np.pi*nota(m)*h*t+m)*np.exp(-t*(k+h*1.6))/h**1.3
    return (x/len(ms)*np.minimum(1,t/.005)).astype(np.float32)
def bombo(): t=_t(.32);return (np.sin(2*np.pi*(48*t+ (150-48)/34*(1-np.exp(-34*t))))*np.exp(-t*11)).astype(np.float32)
_r=np.random.default_rng(7)
def ruido(d,k,hp=.95):
    x=_r.standard_normal(int(d*SR)).astype(np.float32);y=x-np.concatenate([[0],x[:-1]])*hp;return (y*np.exp(-_t(d)*k)*.5).astype(np.float32)
def hat(): return ruido(.07,75)
def shaker(): return ruido(.1,40)*.7
def palma(): x=np.zeros(int(.2*SR),np.float32);[x.__iadd__(np.concatenate([np.zeros(int(o*SR)),ruido(.2,38,.6)])[:len(x)].astype(np.float32)) for o in(0,.011,.021)];return x*.8
def plop(f=500,d=.12): t=_t(d);return (np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*26)).astype(np.float32)
def toque(): return plop(900,.06)
def campana(): 
    t=_t(1.2);return sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,a,k in((1318.5,.7,4),(1975.5,.5,5),(2637,.25,7))).astype(np.float32)
def barrido(d=.6,sube=True):
    n=int(d*SR);x=_r.standard_normal(n);y=np.zeros(n);u=np.linspace(0,1,n);c=.02+.25*(u if sube else 1-u)**2;s=0.
    for i in range(n): s+=c[i]*(x[i]-s);y[i]=s
    return (y*np.sin(np.pi*u)**1.5).astype(np.float32)
def motor(d=2.2): t=_t(d);f=55+45*np.minimum(1,t/.8);p=2*np.pi*np.cumsum(f)/SR;return ((np.sign(np.sin(p))*.4+np.sin(p*2)*.4+np.sin(p*.5)*.3)*np.exp(-t*1.5)*np.minimum(1,t/.08)*.5).astype(np.float32)
