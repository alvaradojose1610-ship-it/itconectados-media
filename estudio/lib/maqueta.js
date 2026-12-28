// Piezas 3D reutilizables: teléfono con pantalla real, toldo, hamburguesa, moto, planta, etc.
import * as THREE from 'three';
import {RoundedBoxGeometry} from './jsm/geometries/RoundedBoxGeometry.js';
import {RoomEnvironment} from './jsm/environments/RoomEnvironment.js';
export {THREE};
export const mat=(c,r=.62,m=0)=>new THREE.MeshStandardMaterial({color:c,roughness:r,metalness:m});
export const box=(w,h,d,c,r=.12)=>sh(new THREE.Mesh(new RoundedBoxGeometry(w,h,d,4,Math.min(r,w/2.01,h/2.01,d/2.01)),c.isMaterial?c:mat(c)));
export const cyl=(a,b,h,c,s=40)=>sh(new THREE.Mesh(new THREE.CylinderGeometry(a,b,h,s),c.isMaterial?c:mat(c)));
export const ball=(r,c)=>sh(new THREE.Mesh(new THREE.SphereGeometry(r,32,24),c.isMaterial?c:mat(c)));
export const sh=m=>{m.castShadow=m.receiveShadow=true;return m};
export const at=(o,x,y,z)=>{o.position.set(x,y,z);return o};
export const group=(...c)=>{const g=new THREE.Group();c.forEach(x=>g.add(x));return g};
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const ss=(a,b,t)=>{const x=clamp((t-a)/(b-a));return x*x*x*(x*(x*6-15)+10)};
export const pop=(a,d,t)=>{const x=clamp((t-a)/d);if(x<=0)return 0.0001;const c=2.2;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
export const loadImg=src=>new Promise((r,j)=>{const i=new Image();i.onload=()=>r(i);i.onerror=()=>j(new Error(src));i.src=src});

export function escena({W=1080,H=1920,fondo='#ffb21a',piso=fondo,sombra=26,exp=1}={}){
  const R=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H,false);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;
  R.toneMapping=THREE.NoToneMapping;R.toneMappingExposure=exp;
  const S=new THREE.Scene();S.background=new THREE.Color(fondo);
  const pm=new THREE.PMREMGenerator(R);S.environment=pm.fromScene(new RoomEnvironment(),.04).texture;S.environmentIntensity=.55;
  const sun=new THREE.DirectionalLight('#fff3dc',2.3);sun.position.set(9,18,12);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);
  Object.assign(sun.shadow.camera,{left:-sombra/2,right:sombra/2,top:sombra/2,bottom:-sombra/2,near:1,far:60});sun.shadow.radius=6;sun.shadow.bias=-.0004;sun.shadow.normalBias=.03;S.add(sun,sun.target);
  // El piso solo recibe sombra: así el color de fondo queda plano e infinito.
  const f=new THREE.Mesh(new THREE.PlaneGeometry(300,300),new THREE.ShadowMaterial({opacity:.2}));f.rotation.x=-Math.PI/2;f.receiveShadow=true;S.add(f);
  return {R,S,sun,piso:f};
}
// Pantalla: canvas 2D donde se dibujan capturas reales, transiciones y toques.
export function pantalla(imgs,seq){
  const c=document.createElement('canvas');c.width=780;c.height=1688;const x=c.getContext('2d');const tex=new THREE.CanvasTexture(c);tex.colorSpace=THREE.SRGBColorSpace;tex.anisotropy=8;
  // seq: [{t,img,tap:[x,y],tt}] en coordenadas de 390x844
  const draw=t=>{let i=0;while(i+1<seq.length&&t>=seq[i+1].t)i++;const s=seq[i],k=i?ss(s.t,s.t+.28,t):1;
    const d=(im,dx,a)=>{x.globalAlpha=a;x.drawImage(imgs[im],dx,0,780,1688);x.globalAlpha=1};
    if(k<1){d(seq[i-1].img,0,1);if(s.modo==='sube'){x.save();x.translate(0,(1-k)*500);d(s.img,0,k);x.restore()}else if(s.modo==='funde')d(s.img,0,k);else d(s.img,(1-k)*780,1)}else d(s.img,0,1);
    if(s.tap){const u=(t-s.tt)/.5;if(u>-.5&&u<1){const X=s.tap[0]*2,Y=s.tap[1]*2,p=clamp((u+.5)/.5);x.fillStyle=`rgba(15,20,40,${.42*p*(1-clamp(u))})`;x.beginPath();x.arc(X,Y,u<0?70-24*p:46,0,7);x.fill();x.lineWidth=7;x.strokeStyle=`rgba(255,255,255,${p*(1-clamp(u))})`;x.stroke();
      if(u>0){x.strokeStyle=`rgba(15,20,40,${.6*(1-u)})`;x.lineWidth=9;x.beginPath();x.arc(X,Y,46+110*u,0,7);x.stroke()}}}
    tex.needsUpdate=true};
  return {tex,draw};
}
function rr(w,h,r){const s=new THREE.Shape(),x=-w/2,y=-h/2;s.moveTo(x+r,y);s.lineTo(x+w-r,y);s.quadraticCurveTo(x+w,y,x+w,y+r);s.lineTo(x+w,y+h-r);s.quadraticCurveTo(x+w,y+h,x+w-r,y+h);s.lineTo(x+r,y+h);s.quadraticCurveTo(x,y+h,x,y+h-r);s.lineTo(x,y+r);s.quadraticCurveTo(x,y,x+r,y);return s}
export function telefono({w=3.6,color='#1b1d27',frente,atras,d=.42}){
  const sw=w-.24,shh=sw*844/390,h=shh+.24;const g=group(box(w,h,d,mat(color,.3,.35),.2));
  const cara=(tex,z,ry)=>{const ge=new THREE.ShapeGeometry(rr(sw,shh,.36),12);const p=ge.attributes.position,u=ge.attributes.uv;for(let i=0;i<p.count;i++)u.setXY(i,p.getX(i)/sw+.5,p.getY(i)/shh+.5);const m=new THREE.Mesh(ge,new THREE.MeshBasicMaterial({map:tex,toneMapped:false}));m.position.z=z;m.rotation.y=ry;g.add(m)};
  if(frente)cara(frente,d/2+.006,0);if(atras)cara(atras,-d/2-.006,Math.PI);g.userData={w,h,d};return g;
}
export function toldo(w,n=8,a='#e8452c',b='#fff6e8',prof=1.5){const g=new THREE.Group(),sw=w/n;for(let i=0;i<n;i++){const c=mat(i%2?b:a,.75),x=-w/2+sw*(i+.5);const t=box(sw*.995,.12,prof,c,.05);t.position.set(x,0,prof/2);g.add(t);const f=sh(new THREE.Mesh(new THREE.CylinderGeometry(sw/2,sw/2,.12,28,1,false,Math.PI/2,Math.PI),c));f.rotation.x=Math.PI/2;f.rotation.y=0;f.position.set(x,-.02,prof);f.rotation.set(Math.PI/2,0,0);const q=group(f);q.position.set(0,0,0);g.add(q)}return g}
export function hamburguesa(){const g=new THREE.Group();const pan=mat('#e39a3b',.5);
  g.add(at(cyl(1,.9,.34,pan),0,.17,0));const car=mat('#6b3318',.85);g.add(at(cyl(1.07,1.07,.26,car),0,.46,0));const q=box(1.75,.07,1.75,mat('#ffc531',.45),.03);q.rotation.y=.6;g.add(at(q,0,.63,0));g.add(at(cyl(1.07,1.07,.26,car),0,.79,0));const q2=q.clone();q2.rotation.y=.15;g.add(at(q2,0,.95,0));
  const le=mat('#6fbf3a',.7);for(let i=0;i<14;i++){const a=i/14*6.283;const l=ball(.27,le);l.scale.set(1,.28,1);g.add(at(l,Math.cos(a)*.93,1.03+Math.sin(i*2.3)*.03,Math.sin(a)*.93))}g.add(at(cyl(.98,.98,.12,mat('#e23d2b',.5)),0,1.12,0));
  const top=sh(new THREE.Mesh(new THREE.SphereGeometry(1.05,40,20,0,6.2832,0,Math.PI/2),pan));top.scale.y=.72;g.add(at(top,0,1.17,0));const se=mat('#fff0cf',.6);for(let i=0;i<30;i++){const a=i*2.4,r=.13+.82*Math.sqrt(i/30)*.92;const y=Math.sqrt(Math.max(0,1.05*1.05-r*r))*.72;const s=ball(.05,se);s.scale.set(1,.6,1.6);s.rotation.y=a;g.add(at(s,Math.cos(a)*r,1.18+y,Math.sin(a)*r))}return g}
export function moto(c='#e8452c'){const g=new THREE.Group(),n=mat('#22242e',.6),b=mat(c,.35),gr=mat('#c9ccd6',.3,.5);
  g.userData.ruedas=[];for(const x of[-.95,.95]){const r=group(sh(new THREE.Mesh(new THREE.TorusGeometry(.36,.13,16,36),n)),(()=>{const q=cyl(.2,.2,.12,gr);q.rotation.x=Math.PI/2;return q})(),box(.5,.07,.08,gr,.03));g.userData.ruedas.push(r);g.add(at(r,x,.49,0))}
  g.add(at(box(1.35,.2,.5,b,.09),0,.55,0));g.add(at(box(.85,.62,.52,b,.2),-.62,.88,0));g.add(at(box(.85,.17,.48,n,.08),-.5,1.25,0));const f=box(.2,1.15,.56,b,.09);f.rotation.z=.3;g.add(at(f,.74,1.02,0));const m=cyl(.045,.045,.95,n);m.rotation.x=Math.PI/2;g.add(at(m,.56,1.66,0));g.add(at(ball(.15,mat('#fff3b8',.2)),.86,1.38,0));g.add(at(box(.38,.12,.36,b,.05),.98,.92,0));
  g.add(at(box(.95,.85,.85,mat('#ffb21a',.55),.1),-1.02,1.78,0));g.add(at(box(.97,.14,.87,n,.05),-1.02,2.1,0));return g}
export function planta(h=1.4){const g=group(at(cyl(.36,.26,.55,mat('#f7f1e6',.8)),0,.28,0));const v=mat('#2f9e5b',.7),v2=mat('#47b96f',.7);for(let i=0;i<9;i++){const a=i*2.4,l=ball(.3,i%2?v:v2);l.scale.set(.42,1.5,.2);l.rotation.set(Math.sin(a)*.5,-a,Math.cos(a)*-.5);g.add(at(l,Math.cos(a)*.2,.55+h*.33,Math.sin(a)*.2))}return g}
export function taburete(c='#e8452c'){const g=group(at(cyl(.38,.38,.16,mat(c,.5)),0,1.02,0),at(cyl(.06,.06,.95,mat('#c9ccd6',.3,.5)),0,.5,0),at(cyl(.3,.33,.07,mat('#c9ccd6',.3,.5)),0,.04,0));return g}
// Texto en canvas 2D: líneas grandes con ajuste al ancho.
export function texto(x,lineas,{cx=540,y,size=104,lh=1.0,color='#1b1d27',font='Bricolage',peso=800,align='center'}){x.font=`${peso} ${size}px ${font}`;x.textAlign=align;x.textBaseline='alphabetic';x.fillStyle=color;x.letterSpacing=(-size*.025)+'px';lineas.forEach((l,i)=>x.fillText(l,cx,y+i*size*lh))}
