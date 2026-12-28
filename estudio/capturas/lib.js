// Requiere Pedidos ITC corriendo en localhost:3111 con db:seed, y la carpeta /tmp/cap creada. comida-delivery.js: argumentos "Enviar esta ubicaci" "T:Luis" "T:04141234567" "^Efectivo"
const {chromium}=require('playwright');
exports.open=async(slug,dsf=3)=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:dsf,isMobile:true,hasTouch:true,locale:'es-VE',timezoneId:'America/Caracas',geolocation:{latitude:10.4985,longitude:-66.8520},permissions:['geolocation']});
await c.addInitScript(()=>{const s=document.createElement('style');s.textContent='nextjs-portal{display:none!important}*{caret-color:transparent}::-webkit-scrollbar{display:none}';document.addEventListener('DOMContentLoaded',()=>document.head.append(s))});
const p=await c.newPage();await p.goto('http://localhost:3111/'+slug,{timeout:90000});await p.waitForTimeout(2000);
let n=0;const log=[];const shot=async(nm)=>{await p.waitForTimeout(500);await p.screenshot({path:`/tmp/cap/${nm}.jpg`,quality:93,type:'jpeg'})};
const tap=async(l,nm)=>{const bb=await l.boundingBox();log.push([nm,Math.round(bb.x+bb.width/2),Math.round(bb.y+bb.height/2)]);await l.click();await p.waitForTimeout(900);if(nm)await shot(nm)};
return{b,c,p,shot,tap,log}};
