(async()=>{const{b,p}=await require('./gt.js')('?film',{width:540,height:960});await p.addStyleTag({content:'.layer,#sound{display:none!important}'});
await p.evaluate(()=>{let sd=3;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};const G=GAME;G.setState('grid');for(let i=0;i<60*3.2;i++)G.step(1/60);G.me.dist=-90;G.me.speed=38;G.me.x=-1;const m=G.me;for(const r of G.rivals){r.dist=m.dist+40}const r=G.rivals[0];m.x=-1.6;m.heading=0;r.x=1.6;r.aim=1.6;r.dist=m.dist+.6;r.speed=m.speed;G.grab(m,'chain');
window.V={};for(let i=0;i<20;i++)G.step(1/60)});
const sh=async n=>{await p.evaluate(()=>GAME.draw());await p.screenshot({path:`/tmp/h_${n}.jpg`,type:'jpeg',quality:92})};
await p.evaluate(()=>{window.CAM=(c,at,fx,fz,rx,rz)=>{const q=a=>[at.x+rx*a[0]+fx*a[2],a[1],at.z+rz*a[0]+fz*a[2]];c.position.set(...q([-.95,1.4,1.5]));c.lookAt(...q([0,1.2,.1]));c.fov=34};GAME.step(1/60)});await sh(0);
await p.evaluate(()=>{window.CAM=null;const G=GAME,r=G.rivals[0];r.dist=G.me.dist+.5;r.x=G.me.x+2.6;G.step(1/60)});await sh(1);
await p.evaluate(()=>GAME.hit());for(let k=2;k<7;k++){await p.evaluate(()=>{for(let i=0;i<5;i++)GAME.step(1/60)});await sh(k)}
await b.close()})()
