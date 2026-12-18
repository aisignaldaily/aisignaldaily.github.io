const { chromium } = require('playwright');
const V={
iso:{p:[18,-38,44],l:[18,10,2],f:42,roof:0},isoR:{p:[6,-44,16],l:[16,6,7],f:40,roof:1},top:{p:[18,12.9,75],l:[18,13,0],f:45,roof:0},
door:{p:[9.5,-11,6.6],l:[9.5,4,6],f:60,roof:1},liv:{p:[9.5,1.5,6.6],l:[1,8,4.2],f:70,roof:1},livk:{p:[3,9.5,7],l:[28,5,4],f:70,roof:1},
kit:{p:[19,3,6.8],l:[30,9,4],f:70,roof:1},bunk:{p:[10.5,17,6.6],l:[1.5,22.5,4.5],f:70,roof:1},mom:{p:[21,17,6.6],l:[30,23,3.5],f:70,roof:1},bath:{p:[17.5,17,6.8],l:[13.5,23,3],f:75,roof:1},tree:{p:[30,-16,8],l:[43,2,8],f:60,roof:1},dog:{p:[-14,-9,7],l:[-6,6,3],f:55,roof:1}};
(async()=>{const br=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});const pg=await br.newPage({viewport:{width:540,height:960}});pg.on('pageerror',e=>console.log('ERR',e.message));
await pg.goto('http://localhost:8766/builds/old-house/index.html?rec=1');await pg.waitForFunction('window.APP&&APP.ready',{timeout:60000});
for(const k in V){const t0=Date.now();await pg.evaluate(v=>{const A=APP;A.setRoof(!!v.roof);A.setDoors(1);A.setLights(1);const c=A.camera;c.fov=v.f;c.near=.3;c.far=600;c.aspect=9/16;c.position.copy(A.toWorld(...v.p));c.up.set(0,1,0);c.lookAt(A.toWorld(...v.l));c.updateProjectionMatrix();A.render()},V[k]);await pg.screenshot({path:`/tmp/p_${k}.jpg`,type:'jpeg',quality:80});console.log(k,Date.now()-t0)}
await br.close()})()
