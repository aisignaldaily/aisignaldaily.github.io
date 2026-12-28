// node render.js [t1,t2,..] : stills, or no args = full 30 fps silent.mp4
const {chromium}=require('/opt/npm-tools/node_modules/playwright'),{spawn}=require('child_process'),fs=require('fs');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log(e.message));
await p.goto('file://'+__dirname+'/reel.html');await p.evaluate(()=>READY);const shot=async t=>{await p.evaluate(t=>seek(t),t);return p.screenshot({type:'jpeg',quality:94})};
const a=process.argv[2];if(a){for(const t of a.split(','))fs.writeFileSync(`/home/claude/fightb/look/still_${(+t).toFixed(2).padStart(5,'0')}.jpg`,await shot(+t));}
else{const d=await p.evaluate(()=>T.dur),n=Math.round(d*30);const f=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-vf','scale=out_range=tv',__dirname+'/silent.mp4']);
for(let i=0;i<n;i++){const o=await shot(i/30);if(!f.stdin.write(o))await new Promise(r=>f.stdin.once('drain',r))}f.stdin.end();await new Promise(r=>f.on('close',r));console.log('frames',n)}
await b.close()})();
