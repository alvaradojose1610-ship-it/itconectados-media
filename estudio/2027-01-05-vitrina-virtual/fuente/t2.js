const L=require('./lib.js');(async()=>{const{b,p}=await L.abrir();await p.waitForTimeout(2500);await p.screenshot({path:'/tmp/w/b0.png'});
await p.evaluate(()=>document.getElementById('tools').scrollIntoView());await p.waitForTimeout(4000);await p.screenshot({path:'/tmp/w/b1.png'});
await p.evaluate(()=>{location.hash='cmuwrpq6z0003js04jrtecaem'});await p.waitForTimeout(1500);await p.screenshot({path:'/tmp/w/b2.png'});
await p.evaluate(()=>document.querySelector('#det [data-pv]').click());
for(let i=0;i<60;i++){await p.waitForTimeout(700);const r=await p.evaluate(async()=>{if(!window.__tr)return'sin camara';await __paso({});return document.getElementById('pv-aviso').hidden?'ok':document.getElementById('pv-avisoT').textContent});if(i%5==0||r=='ok')console.log(i,r);if(r=='ok')break}
let n=3;for(const q of[{},{yaw:.45,son:.5},{yaw:-.4,pit:.1,son:.4}]){const z=Date.now();for(let i=0;i<5;i++)await p.evaluate(q=>__paso(q),q);console.log((Date.now()-z)/5,'ms/paso');await p.screenshot({path:`/tmp/w/b${n++}.png`})}
await b.close()})()
