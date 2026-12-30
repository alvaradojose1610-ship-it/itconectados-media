// node shoot.js <hook|cat|prob|cart> <de> <a>  -> /tmp/w/f/<seg>/00000.jpg y toques.json
const L=require('./lib.js'),fs=require('fs');const[,,S,A0,A1]=process.argv;const FPS=30;const dir=`/tmp/w/f/${S}`;fs.mkdirSync(dir,{recursive:true});
const P='cmuwrpq6z0003js04jrtecaem',sm=(a,b,t)=>{t=Math.min(1,Math.max(0,(t-a)/(b-a)));return t*t*(3-2*t)};
const key=(ks,t)=>{let i=0;while(i<ks.length-1&&t>=ks[i+1][0])i++;if(i==ks.length-1)return ks[i][1];return ks[i][1]+(ks[i+1][1]-ks[i][1])*sm(ks[i][0],ks[i+1][0],t)};
const blink=(t,bs)=>Math.max(0,...bs.map(b=>1-Math.abs(t-b)/.09));
const base=(t,q)=>({pit:.02*Math.sin(t*1.7),rol:.03*Math.sin(t*1.1),dx:.004*Math.sin(t*.9),...q});
const hook=['cmuwrpq6z0003js04jrtecaem','cmxrny3lt000ljn08gzfa4weq','cmxahi25v0007l508dfcsv5yh','cmuvliesy0001kz04l8ofqb3u','cmxt222wp0001jq08auyumemd','cmv1ejemp0001jt04g2ipi831','cmqfhsct20001l404w6j0x007'];
const D={hook:4.4,cat:6.6,prob:12.2,cart:5};
const POSE={hook:t=>base(t,{yaw:key([[0,-.12],[1.1,.34],[2.2,-.3],[3.3,.22],[4.4,0]],t),son:key([[0,.3],[2,.6],[4,.75]],t),ceja:key([[0,.5],[1,.1]],t),par:blink(t,[1.1,2.2,3.35]),dist:1.02,dy:.1}),
prob:t=>base(t,{yaw:key([[0,0],[2.5,0],[3.4,.17],[4.6,-.12],[5.4,0],[6.3,.47],[7.5,-.47],[8.4,0],[9.2,.13],[10.2,-.15],[11.2,.04]],t),pit:.02*Math.sin(t*1.7)+key([[8.4,0],[9,.06],[10,-.04],[11,0]],t),son:key([[0,.2],[2,.25],[3,.5],[9,.55],[11,.85]],t),ceja:key([[1.6,0],[2.2,.5],[3,.1],[10.8,.1],[11.4,.5]],t),par:blink(t,[.9,3.1,4.9,6.9,8.35,10.3]),dy:.06,dist:1.12})};
(async()=>{const{b,p}=await L.abrir({h:780,k:2,fav:S=='cart'?['cmtsqmxxu000vjw04kpz3t809','cmxt23dxa000ejq08ktc4cnzi']:0});const toques=[];const N=Math.round(D[S]*FPS),n0=Math.round((A0||0)*FPS),n1=Math.min(N,Math.round((A1||99)*FPS));
const tap=async(sel,t)=>{const e=p.locator(sel).first();const r=await e.boundingBox();toques.push([t,r.x+r.width/2,r.y+r.height/2]);await e.evaluate(x=>x.click())};
await p.evaluate(()=>document.getElementById('tools').scrollIntoView());await p.addStyleTag({content:'#probador ~ x{}*{scroll-behavior:auto!important}*:focus{outline:none!important}'});
const y0=await p.evaluate(()=>{scrollBy(0,-66);return scrollY});
// que carguen las fotos
if(S=='cat')console.log(await p.evaluate(()=>[...document.querySelectorAll('#grid h2')].slice(0,24).map(e=>e.textContent+' '+Math.round(e.getBoundingClientRect().top)).join(' | ')));for(let y=0;y<4200;y+=350){await p.evaluate(y=>scrollTo(0,y),y0+y);await p.waitForTimeout(250)}await p.evaluate(y=>scrollTo(0,y),y0);await p.waitForTimeout(500);await p.waitForLoadState('networkidle');
const abre=async()=>{await p.evaluate(()=>{window.__gum=window.__cam});await tap(`#grid [data-pv="${P}"]`,1.05)};
const hecho=new Set,una=async(k,c,f)=>{if(c&&!hecho.has(k)){hecho.add(k);await f()}};
const listo=async q=>{for(let i=0;i<60;i++){if(await p.evaluate(async q=>{if(!window.__tr)return 0;await __paso(q);return document.getElementById('pv-aviso').hidden?1:0},q))return;await p.waitForTimeout(300)}throw'no listo'};
if(S=='hook'){await p.evaluate(P=>document.querySelector(`#grid [data-pv="${P}"]`).click(),P);await listo({});
 for(const h of hook){await p.evaluate(h=>{const b=document.querySelector('#pv-tiras button'),o=b.dataset.p;b.dataset.p=h;b.click();b.dataset.p=o},h);await p.waitForTimeout(400);await p.evaluate(()=>__paso({}))}}
if(S=='prob'){await p.evaluate(()=>{window.__cam0=window.__cam;window.__cam=()=>new Promise(r=>window.__da=async()=>r(await __cam0()))})
 if(n0>1.7*FPS){await p.evaluate(P=>document.querySelector(`#grid [data-pv="${P}"]`).click(),P);await p.waitForFunction(()=>window.__da);await p.evaluate(()=>__da());hecho.add('a').add('c').add('l');await listo(POSE.prob(n0/FPS))}}
if(S=='hook'||S=='prob'&&n0>1.7*FPS)for(let i=Math.max(0,n0-8);i<n0;i++)await p.evaluate(q=>__paso(q),POSE[S](i/FPS));
for(let n=n0;n<n1;n++){const t=n/FPS;
 if(S=='hook'){const k=Math.min(hook.length-1,Math.floor(t/.6));await una(k+'',1,()=>p.evaluate(h=>{const b=document.querySelector('#pv-tiras button'),o=b.dataset.p;b.dataset.p=h;b.click();b.dataset.p=o},hook[k]));const d=await p.evaluate(async q=>{await __paso(q);const v=document.getElementById('pv-vista'),c=window.__h??=Object.assign(document.createElement('canvas'),{width:1080,height:1920}),x=c.getContext('2d');const H=v.width*16/9;x.setTransform(-1,0,0,1,1080,0);x.drawImage(v,0,(v.height-H)/2,v.width,H,0,0,1080,1920);return c.toDataURL('image/jpeg',.93)},POSE.hook(t));fs.writeFileSync(`${dir}/${String(n).padStart(5,0)}.jpg`,Buffer.from(d.slice(23),'base64'));continue}
 if(S=='cat'){const y=key([[0,0],[.4,0],[3.4,1450],[3.7,1450],[5.4,0],[6.6,0]],t);await p.evaluate(y=>scrollTo(0,y),y0+y)}
 if(S=='prob'){await una('a',t>=1.05,abre);await una('c',t>=1.7,async()=>{await p.waitForFunction(()=>window.__da);await p.evaluate(()=>__da());await p.waitForTimeout(300)});await una('l',t>=2.05,()=>listo(POSE.prob(t)));
  const col=async(i,T)=>una('k'+i,t>=T,async()=>{await tap(`#pv-tiras button:nth-child(${i})`,T);await p.waitForTimeout(500)});await col(2,8.5);await col(3,9.3);await col(4,10.1);
  await una('z',t>=11.3,()=>tap('#pv-carrito',11.3));
  if(t>=2.05)await p.evaluate(q=>__paso(q),POSE.prob(t))}
 if(S=='cart'){await una('h',t>=.5,()=>tap('#hbtn',.5));if(t>1.4)await p.evaluate(u=>{const e=document.querySelector('#fav .in');e.scrollTop=u*(e.scrollHeight-e.clientHeight)},sm(1.5,2.8,t))}
 await p.screenshot({path:`${dir}/${String(n).padStart(5,0)}.jpg`,type:'jpeg',quality:94})}
fs.writeFileSync(`${dir}/toques-${n0}.json`,JSON.stringify(toques));console.log(S,n0,n1,'ok',JSON.stringify(toques));await b.close()})().catch(e=>{console.error('FALLO',e);process.exit(1)});
