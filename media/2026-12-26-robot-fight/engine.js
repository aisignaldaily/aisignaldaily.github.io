// Robot sumo. Same engine for both robots. Deterministic: same brains + same seed = same fight.
const DT=1/60, RAD=1, R0=10, R1=4, SHRINK0=10, SHRINK1=25, TMAX=30;
const arenaR=t=>t<SHRINK0?R0:t>SHRINK1?R1:R0+(R1-R0)*(t-SHRINK0)/(SHRINK1-SHRINK0);
const clamp=v=>Number.isFinite(+v)?Math.max(-1,Math.min(1,+v)):0;
function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function fight(brainA,brainB,seed=1,record=false){
  const rnd=rng(seed), a0=rnd()*Math.PI*2, d=5;               // start opposite each other, 5 m from the centre
  const mk=(ang)=>({x:Math.cos(ang)*d,y:Math.sin(ang)*d,heading:ang+Math.PI+(rnd()-.5)*1.6,vx:0,vy:0,cool:0,out:false});
  const B=[mk(a0),mk(a0+Math.PI)], mem=[{},{}], brains=[brainA,brainB], log=[], hits=[], errs=[0,0];
  for(let n=0;n*DT<TMAX;n++){
    const t=n*DT, R=arenaR(t);
    const view=r=>({x:r.x,y:r.y,heading:r.heading,vx:r.vx,vy:r.vy,dashReady:r.cool<=0,dashCooldown:Math.max(0,r.cool)});
    const act=[0,1].map(i=>{let a;try{a=brains[i]({t,arenaR:R,me:view(B[i]),foe:view(B[1-i]),memory:mem[i]})||{}}catch(e){errs[i]++;a={}}return{thrust:clamp(a.thrust),turn:clamp(a.turn),dash:!!a.dash}});
    B.forEach((r,i)=>{const a=act[i]; r.heading+=a.turn*3.5*DT; const c=Math.cos(r.heading),s=Math.sin(r.heading);
      let f=r.vx*c+r.vy*s, l=-r.vx*s+r.vy*c; f+=a.thrust*14*DT; r.cool-=DT; r.dashed=false;
      if(a.dash&&r.cool<=0){f+=9;r.cool=2.5;r.dashed=true}
      f*=Math.exp(-1.4*DT); l*=Math.exp(-3.5*DT); r.vx=f*c-l*s; r.vy=f*s+l*c; r.x+=r.vx*DT; r.y+=r.vy*DT;});
    const [p,q]=B, dx=q.x-p.x, dy=q.y-p.y, D=Math.hypot(dx,dy)||1e-9;
    if(D<2*RAD){const nx=dx/D,ny=dy/D, push=(2*RAD-D)/2; p.x-=nx*push;p.y-=ny*push;q.x+=nx*push;q.y+=ny*push;
      const vn=(p.vx-q.vx)*nx+(p.vy-q.vy)*ny;
      if(vn>0){ // the front plow absorbs half of the knock; being hit on the side or back hurts most
        const front=(r,sx)=>(Math.cos(r.heading)*nx+Math.sin(r.heading)*ny)*sx>Math.cos(Math.PI/4)?.5:1.25;
        const j=vn*.95, jp=j*front(p,1), jq=j*front(q,-1); p.vx-=jp*nx;p.vy-=jp*ny;q.vx+=jq*nx;q.vy+=jq*ny;
        if(vn>2)hits.push([+t.toFixed(3),+vn.toFixed(2)]);}}
    B.forEach(r=>{if(Math.hypot(r.x,r.y)>R)r.out=true});
    if(record)log.push([R,...B.flatMap((r,i)=>[r.x,r.y,r.heading,r.dashed?1:0,act[i].thrust])].map(v=>+(+v).toFixed(3)));
    if(p.out||q.out)return{winner:p.out&&q.out?-1:p.out?1:0,t:+t.toFixed(2),lastHit:hits.length?hits[hits.length-1][0]:null,hits,log,errs};
  }
  const e=B.map(r=>Math.hypot(r.x,r.y)); return{winner:-1,t:TMAX,hits,log,errs};
}
if(typeof module!=='undefined')module.exports={fight,arenaR};
