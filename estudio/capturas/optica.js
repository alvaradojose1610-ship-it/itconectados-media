// Capturas nítidas de Óptica 2.0 corriendo local (zip en optica-2.0/, Postgres, `prisma db push`, seed.mjs, seed-demo-optica.mjs, `next dev -p 3222`).
// uso: NODE_PATH=$(npm root -g) node optica.js /tmp/out  (usuario demo: premium / optica123)
const {chromium}=require('playwright');const o=process.argv[2]||'/tmp/out';require('fs').mkdirSync(o,{recursive:true});
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:4,isMobile:true,hasTouch:true,timezoneId:'America/Caracas',locale:'es-VE'});const p=await c.newPage();const U='http://localhost:3222';
await p.goto(U+'/login',{waitUntil:'networkidle'});const i=p.locator('input:visible');await i.nth(0).fill('premium');await i.nth(1).fill('optica123');await p.locator('button[type=submit]').first().click();await p.waitForURL(u=>!u.pathname.includes('login'),{timeout:60000});
for(const[n,r]of[['inicio','/'],['ventas','/ventas'],['monturas','/monturas'],['pacientes','/pacientes'],['deudas','/deudas']]){await p.goto(U+r,{waitUntil:'networkidle'});await p.addStyleTag({content:'nextjs-portal{display:none!important}'});await p.waitForTimeout(500);await p.screenshot({path:`${o}/${n}.png`});console.log(n,await p.title())}
await b.close()})().catch(e=>{console.error(e);process.exit(1)});
