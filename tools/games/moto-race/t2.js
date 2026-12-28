// find and picture the key moments of run 1
(async()=>{const {b,p}=await require('./gt.js')('?film',{width:390,height:844});const S=async n=>{await p.evaluate(()=>GAME.draw());await p.screenshot({path:`/home/claude/fightb/h_${n}.png`})};
await p.evaluate(require('./bot2.js'));
const go=n=>p.evaluate(n=>{for(let i=0;i<n;i++)BOT()},n);
await p.evaluate(()=>GAME.setState('grid'));await go(Math.round(5.3*60));for(let i=0;i<8;i++){await S('k'+i);await go(9)}
await go(60*9);for(let i=0;i<4;i++){await S('m'+i);await go(40)}
// crash into the next car on purpose
await p.evaluate(()=>{const G=GAME;for(let i=0;i<4000;i++){const c=G.cars.find(c=>c.g.visible&&c.dir>0&&c.dist>G.me.dist);if(G.race.crash>0)break;if(c&&c.dist-G.me.dist<60){const w=(c.x-G.me.x)*.9-G.me.heading*7;G.keys.ArrowLeft=w<-.2;G.keys.ArrowRight=w>.2;G.keys.ArrowDown=false;G.step(1/60)}else BOT()}});
for(let i=0;i<4;i++){await S('c'+i);await go(16)}await b.close()})();
