// node look.js outprefix [t1,t2..] [query]: stills from a bot run
(async()=>{const T=(process.argv[3]||'2,9,20,38,60').split(',').map(Number),{b,p}=await require('./gt.js')(process.argv[4]||'?film',{width:540,height:960});
await p.evaluate(require('./bot2.js').replace(/let s=11;Math\.random=\(\)=>\{.*?\};/,'window.SD=3;Math.random=()=>{SD=(SD*16807)%2147483647;return SD/2147483647};'));
await p.evaluate(()=>{GAME.setState('grid');window.N=0});
for(const t of T){await p.evaluate(t=>{const n=Math.round((t+3)*60);while(N<n){BOT();N++}},t);const a=Date.now();await p.evaluate(()=>GAME.draw());const i=await p.evaluate(()=>{const r=GAME.draw&&document.querySelector('canvas');return [GAME.me.dist|0,GAME.race.state]});await p.screenshot({path:process.argv[2]+'_'+t+'.jpg',type:'jpeg',quality:92});console.log(t,i,Date.now()-a,'ms')}
await b.close()})();
