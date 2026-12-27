// Seeds 1..100. In even seeds the robots swap start sides, so neither gets a side advantage.
const {fight}=require('./engine.js'),A=require('./robot_a.js'),B=require('./robot_b.js');
const w=[0,0];let draw=0;const rows=[];
for(let s=1;s<=100;s++){const sw=s%2===0;const r=sw?fight(B.brain,A.brain,s):fight(A.brain,B.brain,s);
 const win=r.winner<0?-1:sw?1-r.winner:r.winner; win<0?draw++:w[win]++; rows.push({seed:s,swap:sw,win:win<0?'draw':[A,B][win].name,t:r.t,hits:r.hits.length,big:Math.max(0,...r.hits.map(h=>h[1])),errs:r.errs.join()});}
console.log(A.name,w[0],B.name,w[1],'draw',draw);
require('fs').writeFileSync('results.json',JSON.stringify(rows));
const ts=rows.map(r=>r.t).sort((a,b)=>a-b);console.log('time',ts[0],ts[50],ts[99],'errs',rows.filter(r=>r.errs!=='0,0').length);
let run=[0,0],o='';rows.forEach(r=>o+=r.win[0]);console.log(o);
console.log(rows.filter(r=>r.t<9).map(r=>[r.seed,r.win,r.t,r.hits,r.big].join(' ')).join('\n'));
