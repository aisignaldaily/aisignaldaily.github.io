// the AI driver: steers with the same left / right / brake inputs a player has. Seeded, so a run can be replayed.
module.exports=`(()=>{let s=11;Math.random=()=>{s=(s*16807)%2147483647;return s/2147483647};
window.DRIVE=(o={})=>{const G=GAME,me=G.me;let lane=me.x;if(G.race.state==='race'&&!(G.race.crash>0)){
 let goal=0,near=null;for(const r of G.rivals){const g=r.dist-me.dist;if(g>1&&g<16&&(!near||g<near.dist-me.dist))near=r}
 if(near)goal=near.x>0?near.x-2.3:near.x+2.3;goal=Math.max(-4.6,Math.min(4.6,goal));
 const w=o.hold?(o.hold):((goal-me.x)*.9-me.heading*7);G.keys.ArrowLeft=w<-.22;G.keys.ArrowRight=w>.22;G.keys.ArrowDown=!o.hold&&me.speed>G.safeSpeed(me.dist)*(o.brake||1.16)}
 else{G.keys.ArrowLeft=G.keys.ArrowRight=G.keys.ArrowDown=false}G.step(1/60)}})()`;
