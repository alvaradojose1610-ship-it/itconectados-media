// Requiere Pedidos ITC corriendo en localhost:3111 con db:seed, y la carpeta /tmp/cap creada. comida-delivery.js: argumentos "Enviar esta ubicaci" "T:Luis" "T:04141234567" "^Efectivo"
const {open}=require('./lib');const fs=require('fs');(async()=>{const o=await open('modabella');const{p,tap,shot,log}=o;await shot('m0');
await tap(p.getByLabel('Ver Blusa de lino').first(),'m1');
await tap(p.getByRole('button',{name:'M',exact:true}),'m2');await tap(p.getByRole('button',{name:'Beige',exact:true}),'m3');
await tap(p.locator('.fixed button').last(),'m4');console.log(JSON.stringify(log));fs.writeFileSync('/tmp/cap/m.json',JSON.stringify(log));
await o.b.close()})().catch(e=>{console.error(e);process.exit(1)})
