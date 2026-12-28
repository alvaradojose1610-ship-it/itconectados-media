// Requiere Pedidos ITC corriendo en localhost:3111 con db:seed, y la carpeta /tmp/cap creada. comida-delivery.js: argumentos "Enviar esta ubicaci" "T:Luis" "T:04141234567" "^Efectivo"
const {open}=require('./lib');const D='/tmp/cap/';(async()=>{const o=await open('burgerlab');const{p}=o;
const S=(q,n)=>q.screenshot({path:D+n+'.jpg',type:'jpeg',quality:93});
const btns=()=>p.$$eval('.fixed button',e=>e.slice(-10).map(x=>x.innerText).join(' ; '));
const T=async(re)=>{await p.locator('.fixed button').filter({hasText:re}).last().click({timeout:8000});await p.waitForTimeout(1300)};const W=async(t)=>{const i=p.locator('.fixed input[placeholder^="Escribe"],.fixed textarea').last();await i.fill(t);await i.press('Enter');await p.waitForTimeout(1400)};
await p.getByLabel('Agregar Doble Bacon').first().click();await p.waitForTimeout(400);await p.getByLabel('Agregar Papas fritas').first().click();await p.waitForTimeout(400);
await T(/Ver pedido/);await T(/Hacer pedido/);await T(/^🛵 Delivery/);console.log(await btns());
await T(/Usar mi ubicaci/);await p.waitForTimeout(1500);console.log((await p.innerText('body')).slice(-350).replace(/\n+/g,' | '),'\nB',await btns());await S(p,'x1');
if(process.argv[2]){for(const r of process.argv.slice(2)){if(r.startsWith('T:'))await W(r.slice(2));else await T(new RegExp(r));console.log('>',r,(await p.innerText('body')).slice(-260).replace(/\n+/g,' | '))}}
await S(p,'c1');const bb=await p.locator('.fixed button').filter({hasText:/^Confirmar pedido/}).last().boundingBox().catch(()=>null);console.log('CONF',bb);
if(bb){await T(/^Confirmar pedido/);await p.waitForTimeout(1300);await S(p,'c2');
const w=await open('login');const q=w.p;const i=await q.$$('input');await i[0].fill('burger');await i[1].fill('123456');await q.keyboard.press('Enter');await q.waitForURL('**/panel',{timeout:60000});await q.waitForTimeout(3500);
await q.evaluate(()=>{const x=[...document.querySelectorAll('*')].filter(e=>e.children.length==0&&e.textContent.trim()=='Tu link para clientes')[0];x.parentElement.style.display='none'});await S(q,'p5');
await q.getByRole('button',{name:/Pedidos/}).last().click();await q.waitForTimeout(6500);await S(q,'p2');console.log((await q.innerText('body')).slice(0,700).replace(/\n+/g,' | '));console.log(await q.locator('button').filter({hasText:/Aceptar/}).first().boundingBox());await w.b.close()}
await o.b.close()})().catch(e=>{console.error(e.message.slice(0,500));process.exit(1)})
