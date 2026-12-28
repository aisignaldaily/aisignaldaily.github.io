(async()=>{const {b,p}=await require('./gt.js')('?film',{width:360,height:640});
console.log(await p.evaluate(()=>{const G=GAME,o=[];G.setState('grid');for(let i=0;i<120;i++)G.step(1/60);const R=[G.me,...G.rivals];
const c=()=>{G.renderer.setRenderTarget(null);G.renderer.render(G.scene,G.camera);return G.renderer.info.render.triangles};o.push('all',c());for(const r of R)r.real&&(r.real.visible=false);o.push('no real',c());for(const r of R)r.mesh.visible=false;o.push('no bikes',c());return o.join(' ')}));await b.close()})();
