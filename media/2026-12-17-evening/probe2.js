const { chromium } = require('playwright');
const V=JSON.parse(require('fs').readFileSync(process.argv[2]));
(async()=>{const br=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});const pg=await br.newPage({viewport:{width:540,height:960}});
await pg.goto('http://localhost:8766/builds/old-house/index.html?rec=1');await pg.waitForFunction('window.APP&&APP.ready',{timeout:60000});
for(const k in V){await pg.evaluate(v=>{const A=APP;A.setRoof(!!v.r);A.setDoors(v.d??1);A.setLights(1);const c=A.camera;c.fov=v.f;c.near=.3;c.far=600;c.aspect=9/16;c.position.copy(A.toWorld(...v.p));c.up.set(0,1,0);c.lookAt(A.toWorld(...v.l));c.updateProjectionMatrix();A.render()},V[k]);await pg.screenshot({path:`/tmp/q_${k}.jpg`,type:'jpeg',quality:85})}
await br.close()})()
