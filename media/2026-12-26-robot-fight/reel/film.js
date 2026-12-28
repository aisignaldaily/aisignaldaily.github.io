// node film.js <clips|all> [every]  : renders the fight clips to mf/<clip>_NNNN.jpg + mf/<clip>.json (label positions)
const {chromium}=require('/opt/npm-tools/node_modules/playwright'),fs=require('fs'),path=require('path'),NM='/home/claude/ovs/node_modules/three';
const L=(a,b,u)=>a+(b-a)*u,ez=u=>u<.5?2*u*u:1-2*(1-u)*(1-u);
const orb=(cx,cz,d,h,a,ly=.9)=>[cx+Math.cos(a)*d,h,cz+Math.sin(a)*d,cx,ly,cz];
const C={
 a:[79,78,i=>{const u=i/30;return u<.5?.52+u*.32:.68+(u-.5)*.34},(i)=>({cam:orb(-.95,.4,14.6-Math.min(i,18)*.19,3.6,1.42+i*.005,1)})],
 b:[79,111,i=>4.95+i/30*1.25,i=>({cam:orb(-.55,.35,12.2,5.6,1.25+i*.004,.9)})],
 c:[79,120,i=>.0,i=>{const u=ez(Math.min(1,i/100));return{trail:Math.max(0,Math.min(1,(i-10)/72)),cam:[L(8.6,8.8,u),L(3.2,11.5,u),L(5.2,8.2,u),L(4.3,3.0,u),L(1.2,.2,u),L(-1,-.7,u)]}}],
 d:[79,69,i=>.0,i=>{const u=i/68;return{beam:ez(Math.min(1,Math.max(0,(i-14)/24))),cam:[L(-9.6,-9.4,u),L(4.2,6.4,u),L(6.2,7.4,u),L(-4.2,-3.2,u),.9,L(.8,.5,u)]}}],
 e:[79,81,i=>5.2+i/30*1.9,i=>({cam:orb(0,.3,17-i*.03,9,1.05+i*.006,.9)})],
 f:[79,117,i=>10.3+i/30,i=>({cam:orb(-.2,-.3,11.6,5.4,.75+i*.004,i>50?L(.6,1.2,ez(Math.min(1,(i-50)/25))):.6)})],
 g:[3,105,i=>8.0+i/30,i=>({cam:orb(-.1,.5,15.5,8,3.45+i*.006,2.3)})],
 h:[79,87,i=>12.05+i/30*.4,i=>({cam:orb(.9,-.5,8.4,3.4,.95-i*.004,L(2.1,1.2,ez(Math.min(1,i/70))))})],
 i:[79,96,i=>14.3+i/30,i=>({cam:orb(-.7,-.4,10.2,4.2,.4+i*.007,1.35)})]};
(async()=>{const which=process.argv[2]=='all'?Object.keys(C):process.argv[2].split(','),ev=+process.argv[3]||1;
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
for(const k of which){const[seed,n,ft,vw]=C[k],p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.route('**/*',r=>{const u=r.request().url(),m=u.match(/three@0\.160\.0\/(.*)$/);if(m)return r.fulfill({path:path.join(NM,m[1]),contentType:'text/javascript',headers:{'access-control-allow-origin':'*'}});if(u.startsWith('http://s.local/')){const f=`/home/claude/fightb/s${seed}/`+u.slice(15);return fs.existsSync(f)?r.fulfill({path:f,contentType:f.endsWith('.js')?'text/javascript':'text/html'}):r.abort()}return r.abort()});
await p.addInitScript(()=>{let s=7;Math.random=()=>{s=(s*16807)%2147483647;return s/2147483647}});
await p.goto('http://s.local/arena.html');await p.waitForFunction(()=>window.READY,{timeout:60000});const lb=[];const T0=Date.now();
for(let i=0;i<n;i+=ev){const[d,l]=await p.evaluate(([t,v])=>[seekFight(t,v),LB],[ft(i),vw(i)]);fs.writeFileSync(`${__dirname}/${ev>1?'test':'mf'}/${k}_${String(i).padStart(4,'0')}.jpg`,Buffer.from(d.split(',')[1],'base64'));lb.push(l)}
if(ev==1)fs.writeFileSync(`${__dirname}/mf/${k}.json`,JSON.stringify(lb));console.log(k,n,Math.round((Date.now()-T0)/1000)+'s');await p.close()}await b.close()})();
