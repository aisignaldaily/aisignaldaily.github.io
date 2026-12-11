// Render tools/explainer/law_firm_intake.html to JPEG frames in N parallel ranges, then encode (silent mp4).
// node media/2026-12-04-explainer/render.js <html> <secs> <out.mp4> [workers=6]
const {chromium}=require('playwright');const path=require('path'),fs=require('fs'),os=require('os'),{execFileSync}=require('child_process');
const [html,secs,out,wk]=process.argv.slice(2);const fps=30,n=Math.round(parseFloat(secs)*fps),W=parseInt(wk||'6');
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'fr_'));
(async()=>{const b=await chromium.launch();
await Promise.all([...Array(W).keys()].map(async w=>{const p=await b.newPage({viewport:{width:1080,height:1920}});
 await p.goto('file://'+path.resolve(html));await p.waitForFunction('window.READY===true');
 for(let i=w;i<n;i+=W){await p.evaluate(`seek(${i/fps})`);await p.screenshot({path:`${tmp}/f${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:92})}}));
await b.close();
execFileSync('ffmpeg',['-v','error','-y','-framerate',String(fps),'-i',`${tmp}/f%05d.jpg`,'-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-movflags','+faststart',out]);
fs.rmSync(tmp,{recursive:true});console.log('wrote',out,n,'frames')})();
