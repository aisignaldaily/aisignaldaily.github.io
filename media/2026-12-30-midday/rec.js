// node rec.js <model> : deterministic 30 fps capture via Playwright fake clock -> frames/<model>.mp4
const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{const m=process.argv[2];const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:560}});
await p.clock.install({time:new Date('2026-12-31T23:59:00')});
await p.goto('file://'+__dirname+'/runs/'+m+'.html');
const f=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','16','-preset','fast','-pix_fmt','yuv420p',__dirname+'/frames/'+m+'.mp4']);
const N=30*40;for(let i=0;i<N;i++){await p.clock.runFor(1000/30);const o=await p.screenshot({type:'jpeg',quality:92});if(!f.stdin.write(o))await new Promise(r=>f.stdin.once('drain',r));}
f.stdin.end();await new Promise(r=>f.on('close',r));console.log(m,'done');await b.close();})();
