// Node port of tools/explainer/render_frames.py (sandbox has node playwright, not python). Usage: node render.js reel.html 14.3 out.mp4
const { chromium } = require('playwright'); const { execSync } = require('child_process'); const fs=require('fs'); const path=require('path');
(async()=>{const [html,secs,out]=process.argv.slice(2);const fps=30;const tmp=fs.mkdtempSync('/tmp/fr_');
const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
await pg.goto('file://'+path.resolve(html));await pg.waitForFunction('window.READY===true',{timeout:30000});
const n=Math.round(secs*fps);for(let i=0;i<n;i++){await pg.evaluate(`seek(${i/fps})`);await pg.screenshot({path:`${tmp}/f${String(i).padStart(4,'0')}.png`});}
await b.close();execSync(`ffmpeg -v error -y -framerate ${fps} -i ${tmp}/f%04d.png -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p ${out}`);
fs.rmSync(tmp,{recursive:true});console.log('wrote',out);})();
