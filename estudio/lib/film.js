// Filma una página que expone window.DUR, window.ready (promesa) y window.frame(t) -> canvas|void.
// uso: NODE_PATH=$(npm root -g) node lib/film.js <pieza/index.html> <salida.mp4> [--stills 0,1.5,3 --out dir] [--fps 30] [--jobs 3]
const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');const {spawn,execFileSync}=require('child_process');
const ROOT=path.resolve(__dirname,'..');const a=process.argv.slice(2);const opt=(k,d)=>{const i=a.indexOf('--'+k);return i<0?d:a[i+1]};
const T={'.html':'text/html','.js':'text/javascript','.jpg':'image/jpeg','.png':'image/png','.ttf':'font/ttf','.webp':'image/webp','.json':'application/json'};
const srv=http.createServer((q,r)=>{const f=path.join(ROOT,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':T[path.extname(f)]||'application/octet-stream'});r.end(d)})});
srv.listen(0,async()=>{const url=`http://localhost:${srv.address().port}/${a[0]}`;const fps=+opt('fps',30);
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const open=async()=>{const p=await b.newPage({viewport:{width:+opt('w',1080),height:+opt('h',1920)}});p.on('pageerror',e=>console.error('ERR',e.message));p.on('console',m=>{if(m.type()=='error')console.error('LOG',m.text())});await p.goto(url);await p.evaluate(()=>window.ready);return p};
const grab=async(p,t)=>{const s=await p.evaluate(t=>{const c=window.frame(t);return c?c.toDataURL('image/jpeg',.93):null},t);return s?Buffer.from(s.slice(23),'base64'):p.screenshot({type:'jpeg',quality:93})};
try{if(opt('stills')){const p=await open();const o=opt('out','/tmp/stills');fs.mkdirSync(o,{recursive:true});for(const t of opt('stills').split(',')){const z=Date.now();fs.writeFileSync(`${o}/${t}.jpg`,await grab(p,+t));console.log(t,Date.now()-z,'ms')}}
else{const J=+opt('jobs',3);const p0=await open();const dur=await p0.evaluate(()=>window.DUR);await p0.close();const N=Math.round(dur*fps),segs=[];
await Promise.all([...Array(J)].map(async(_,j)=>{const s=Math.floor(N*j/J),e=Math.floor(N*(j+1)/J),f=`${a[1]}.${j}.ts`;segs[j]=f;const p=await open();
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r',fps,'-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-vf','scale=in_range=full:out_range=tv','-color_range','tv','-bf','0','-f','mpegts',f],{stdio:['pipe','inherit','inherit']});
for(let i=s;i<e;i++){const d=await grab(p,i/fps);if(!ff.stdin.write(d))await new Promise(r=>ff.stdin.once('drain',r))}ff.stdin.end();await new Promise(r=>ff.on('close',r));await p.close()}));
const wav=opt('audio');execFileSync('ffmpeg',['-y','-loglevel','error','-r',fps,'-i','concat:'+segs.join('|'),...(wav?['-i',wav]:[]),'-c:v','libx264','-preset','medium','-crf','19','-r',fps,'-pix_fmt','yuv420p',...(wav?['-c:a','aac','-b:a','192k','-shortest']:[]),'-movflags','+faststart',a[1]]);segs.forEach(f=>fs.unlinkSync(f));console.log('ok',a[1],N,'cuadros')}}finally{await b.close();srv.close()}});
