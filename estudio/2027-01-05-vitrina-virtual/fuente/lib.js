const {chromium}=require('playwright'),fs=require('fs');
// Abre la vitrina real (copia local de la página publicada) en un teléfono, con la persona 3D como cámara. SOLO la cámara es simulada.
exports.abrir=async(o={})=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']});
const c=await b.newContext({viewport:{width:390,height:o.h||780},deviceScaleFactor:o.k||2,isMobile:true,hasTouch:true,locale:'es-VE'});await c.route('**/*',async r=>{const u=new URL(r.request().url());const q=await fetch('http://localhost:8123'+u.pathname);await r.fulfill({status:q.status,headers:{'content-type':q.headers.get('content-type'),'cache-control':'max-age=999'},body:Buffer.from(await q.arrayBuffer())})});const p=await c.newPage();
p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>/error/i.test(m.type())&&console.log('LOG',m.text().slice(0,200)));
await p.addInitScript(fav=>{try{if(fav)localStorage.setItem('vitrina-fav-osuna',JSON.stringify(fav))}catch{};window.__cam=async()=>{const s=window.__c.captureStream(0);window.__tr=s.getVideoTracks()[0];return s};Object.defineProperty(navigator,'mediaDevices',{value:{getUserMedia:()=>window.__cam()}})},o.fav);
await p.goto('https://www.opticas.itconectados.com/vitrina/osuna');await p.addScriptTag({url:'/w/s/av.out.js'});
await p.evaluate(async()=>{const W=720,H=1440;window.__a=await crear(W*1.5,H*1.5);const c=window.__c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d');x.imageSmoothingQuality='high';
window.__pose=q=>x.drawImage(__a.pinta(q),0,0,W,H);
// una pose = un cuadro de cámara; espera a que el probador lo procese
window.__paso=async q=>{__pose(q);const v=document.getElementById('pv-video');const n=new Promise(r=>{let ok=0;const f=()=>{if(!ok){ok=1;r()}};v.requestVideoFrameCallback(f);setTimeout(f,1500)});__tr.requestFrame();await n;await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>requestAnimationFrame(r))))};__pose({})});
return{b,p}}
