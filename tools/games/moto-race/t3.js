(async()=>{const {b,p}=await require('./gt.js')('?film',{width:540,height:960});await p.evaluate(require('./bot2.js'));
await p.addStyleTag({content:'.layer{display:none!important}'});
await p.evaluate(()=>{const G=GAME;G.setState('grid');for(let i=0;i<150;i++)G.step(1/60);});
const V=[[2.2,.9,.2],[0,1.1,2.6],[-1.6,1.3,-1.8],[1.5,.8,1.7]];for(let i=0;i<V.length;i++){await p.evaluate(v=>{const G=GAME,q=G.me.bike.position,f=new G.THREE.Vector3(v[0],0,v[2]).applyAxisAngle(new G.THREE.Vector3(0,1,0),G.me.yaw);G.camera.fov=50;G.camera.position.set(q.x+f.x,v[1],q.z+f.z);G.camera.lookAt(q.x,.65,q.z);G.camera.updateProjectionMatrix();G.camera.updateMatrixWorld();G.renderer.setRenderTarget(null);G.renderer.render(G.scene,G.camera)},V[i]);await p.screenshot({path:`/home/claude/fightb/b_${i}.png`})}
console.log(await p.evaluate(()=>[!!GAME.me.real,JSON.stringify(GAME.renderer.info.render)]));
await b.close()})();
