// node r.js html outprefix W H t0 t1 fps [step] : steps a fake clock, saves frames in [t0,t1)
const { chromium } = require('/opt/npm-tools/node_modules/playwright'); const fs=require('fs'),path=require('path');
const [,, file,out,W,H,t0,t1,fps,shard='0/1'] = process.argv; const [si,sn]=shard.split('/').map(Number);
(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
  const p=await b.newPage({viewport:{width:+W,height:+H},deviceScaleFactor:1});
  await p.route('**/*',r=>{const u=r.request().url();const m=u.match(/three@0\.160\.0\/(.*)$/);
    if(m) return r.fulfill({path:path.join(__dirname,'node_modules/three',m[1].split('?')[0]),contentType:'text/javascript',headers:{'access-control-allow-origin':'*'}});
    if(u.startsWith('http://s.local')) return r.fulfill({path:file,contentType:'text/html'}); return r.abort();});
  await p.addInitScript(()=>{let T=0,q=[],id=0,s=12345;Math.random=()=>{s=(s*1664525+1013904223)>>>0;return s/4294967296};
    performance.now=()=>T;Date.now=()=>1798000000000+T;window.requestAnimationFrame=cb=>{q.push(cb);return ++id};window.cancelAnimationFrame=()=>{};
    window.__step=(ms,grab)=>{T+=ms;const c=q;q=[];for(const f of c)f(T);if(!grab)return null;const cs=[...document.querySelectorAll('canvas')].sort((a,b)=>b.width*b.height-a.width*a.height);return [cs[0].width,cs[0].height,cs[0].toDataURL('image/jpeg',0.92)]};});
  p.on('pageerror',e=>console.log('ERR',e.message)); p.on('console',m=>{if(m.type()=='error')console.log('CON',m.text().slice(0,200))});
  await p.goto('http://s.local/x.html'); await p.waitForTimeout(1500);
  const F=+fps,N=Math.round(t1*F),S=Math.round(t0*F); const lead=Math.round(+t0*20); if(lead){await p.setViewportSize({width:90,height:160});await p.waitForTimeout(150);for(let j=0;j<lead;j++) await p.evaluate(()=>window.__step(50,false));await p.setViewportSize({width:+W,height:+H});await p.waitForTimeout(300);} const hud=[]; const st=Date.now(); let n=0;
  for(let i=S;i<N;i++){const k=i>=S&&((i-S)%sn===si); const need=i>=S?k:(i%5===0);
    const r=await p.evaluate(([d,g])=>window.__step(d,g),[1000/F,k]);
    if(k)hud.push(await p.evaluate(()=>document.body.innerText.replace(/\s+/g,' ').trim().slice(0,80)));if(r){fs.writeFileSync(`${out}_${String(i-S).padStart(4,'0')}.jpg`,Buffer.from(r[2].split(',')[1],'base64'));if(n++==0)console.log(file,r[0],r[1]);}}
  console.log('ms/frame',((Date.now()-st)/N).toFixed(0)); fs.writeFileSync(out+'_hud.json',JSON.stringify(hud));await b.close();
})();
