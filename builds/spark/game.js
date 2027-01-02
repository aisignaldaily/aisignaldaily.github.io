// SPARK: campfire to space. One thumb, one spark. Code by Claude Opus 5.6.
import * as THREE from 'three';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {ShaderPass} from 'three/addons/postprocessing/ShaderPass.js';
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
const Q=new URLSearchParams(location.search),FILM=Q.has('film'),$=i=>document.getElementById(i),PI=Math.PI;
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),lerp=(a,b,k)=>a+(b-a)*k,sm=(a,b,v)=>{v=cl((v-a)/(b-a));return v*v*(3-2*v)};
let sd=7;const R=()=>{sd=(sd*16807)%2147483647;return sd/2147483647},rr=(a,b)=>a+(b-a)*R();
// the climb, in scene units. Real height shown to the player grows much faster.
const Z={forest:13,air:58,rain:128,above:205,aurora:300,space:392,end:440};
const KEYS=[[0,0],[13,12],[58,900],[128,3200],[205,10500],[300,100000],[392,408000],[440,1000000]];
const real=y=>{for(let i=1;i<KEYS.length;i++)if(y<=KEYS[i][0]){const[a,A]=KEYS[i-1],[b,B]=KEYS[i],k=(y-a)/(b-a);return A+(B-A)*Math.pow(k,1.35)}return 1e6};
const NAMES=[[0,'Campfire'],[6,'Treetops'],[13,'Night air'],[58,'Rain clouds'],[128,'Above the clouds'],[205,'Northern lights'],[300,'Edge of space'],[392,'Space']];
const H=12.8,D=12,EYE=3.4;                              // visible height at the spark, camera distance
const low=!FILM&&(navigator.hardwareConcurrency||4)<=4;
const ren=new THREE.WebGLRenderer({antialias:false,powerPreference:'high-performance',preserveDrawingBuffer:FILM});document.body.prepend(ren.domElement);
ren.toneMapping=THREE.NoToneMapping;ren.outputColorSpace=THREE.LinearSRGBColorSpace;   // plates are already graded: work in display space
const sc=new THREE.Scene(),cam=new THREE.PerspectiveCamera(2*Math.atan(H/2/D)*180/PI,1,.1,400);cam.position.set(0,4.5,D);
const TL=new THREE.TextureLoader(),load=f=>new Promise(r=>TL.load('tex/'+f,t=>{t.colorSpace=THREE.NoColorSpace;t.generateMipmaps=true;t.minFilter=THREE.LinearMipmapLinearFilter;t.anisotropy=4;r(t)},0,()=>r(null)));
const NOISE=`float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*vn(p);p=p*2.03+17.1;a*=.5;}return s;}`;
const VS='varying vec2 u;varying vec3 w;void main(){u=uv;vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}';
const G={t:{value:0},spark:{value:new THREE.Vector3(0,1,0)},heat:{value:1},flash:{value:0},y:{value:0},fire:{value:1},asp:{value:.5}};
const quad=new THREE.PlaneGeometry(1,1);
const main=async()=>{
const[stars,camp,t0,t1,c1,c2,c3]=await Promise.all(['stars.jpg','camp.webp','tree0.webp','tree1.webp','c1.webp','c2.webp','c3.webp'].map(load));
stars.wrapS=stars.wrapT=THREE.MirroredRepeatWrapping;
// ---------- sky: photographed stars, moon, aurora, Earth's edge
const sky=new THREE.Mesh(new THREE.PlaneGeometry(2,2),new THREE.ShaderMaterial({depthTest:false,depthWrite:false,uniforms:{...G,st:{value:stars}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,1.,1.);}',fragmentShader:`varying vec2 u;uniform float t,y,flash,asp;uniform sampler2D st;${NOISE}
float S(float a,float b,float v){return smoothstep(a,b,v);}
void main(){vec2 p=vec2((u.x-.5)*asp,u.y-.5);
 float cloud=S(50.,70.,y)*(1.-S(118.,140.,y)),hi=S(125.,215.,y),sp=S(285.,392.,y);
 vec3 top=mix(vec3(.018,.040,.092),vec3(.008,.018,.055),hi),bot=mix(vec3(.060,.105,.185),vec3(.035,.085,.175),hi);top=mix(top,vec3(.001,.002,.006),sp);bot=mix(bot,vec3(.001,.002,.006),sp);
 top=mix(top,vec3(.045,.060,.095),cloud);bot=mix(bot,vec3(.060,.078,.118),cloud);
 vec3 c=mix(bot,top,S(-.5,.45,p.y));
 vec3 s=texture2D(st,vec2(u.x*asp*.92+.24,u.y*.62+.16+y*.00042)).rgb;float vis=mix(.42,1.,hi)*(1.-cloud);vis=mix(vis,1.15,sp);
 float tw=.85+.3*vn(p*240.+t*1.7);s=min(s,vec3(.82));c+=max(s-.03,0.)*s*1.25*vis*tw*mix(S(-.5,.1,p.y),1.,hi);
 // moon, high and to the left, slides away in the climb
 vec2 m=p-vec2(.085*min(1.,asp*2.),.250+y*.0010-hi*.08);float d=length(m),mr=.043;float mv=(1.-cloud*.85)*(1.-S(215.,260.,y));
 float cr=smoothstep(.28,.66,fbm(m*34.+5.2))*.62+.42*fbm(m*120.);float disc=S(mr,mr-.003,d);vec3 mc=vec3(.80,.79,.74)*(.34+.78*cr)*sqrt(max(0.,1.-d*d/(mr*mr)*.55));c=mix(c,mc,disc*mv);
 c+=mv*vec3(.50,.62,.85)*(.10*exp(-d*13.)+.055*exp(-d*4.2));
 // aurora
 float au=S(188.,225.,y)*(1.-S(330.,395.,y));if(au>.01){vec3 a=vec3(0.);for(int i=0;i<3;i++){float k=float(i);float x=p.x*(2.1+k*.7)+k*3.7;float b=.10-.14*k+.16*sin(x*1.5+t*.11+k)+.10*(fbm(vec2(x*1.3+t*.05,k))-.5)*2.+(260.-y)*.0016;
  float hgt=p.y-b;float ray=.45+.75*pow(vn(vec2(x*17.+sin(t*.2+x)*.7,t*.16+k)),1.5)+.25*vn(vec2(x*60.,t*.3));float e=S(-.012,.028,hgt)*exp(-max(hgt,0.)*(4.2+1.5*k));
  a+=e*ray*mix(vec3(.10,1.,.48),vec3(.62,.16,.85),S(.05,.36,hgt))*(1.-.24*k);}c+=a*au*.62;}
 // the Earth's edge
 float er=S(262.,400.,y);if(er>.001){vec2 q=p-vec2(0.,-2.02-.5+.30*er);float r=length(q),rd=2.;float l=r-rd;float in_=S(.002,-.002,l);vec2 g=q*7.+vec2(t*.01,0.);float land=S(.50,.56,fbm(g*.8+4.));float dens=S(.46,.72,fbm(g*3.))*land;float city=0.;for(int i=0;i<3;i++){vec2 gg=mat2(.8,.6,-.6,.8)*g*(38.+float(i)*31.)+float(i)*7.3;vec2 id=floor(gg),f=fract(gg)-.5-(vec2(h21(id),h21(id+9.))-.5)*.6;city+=step(.90-.55*dens,h21(id+3.3))*dens*exp(-dot(f,f)*26.);}city=city*1.5+dens*dens*.16;float cd=S(.48,.75,fbm(g*2.1+vec2(t*.012,9.)));
  vec3 e=mix(vec3(.006,.014,.034),vec3(.016,.020,.026),land)+vec3(1.,.66,.28)*city*(1.-cd)+vec3(.045,.06,.085)*cd;e+=vec3(.12,.38,.95)*exp(l*17.)*.45;c=mix(c,e,in_*er);
  c+=er*(1.-in_)*(vec3(.16,.48,1.)*exp(-l*34.)*.95+vec3(.10,.9,.45)*exp(-pow((l-.045)*60.,2.))*.10+vec3(.9,.95,1.)*exp(-l*160.)*.35);}
 c+=flash*vec3(.34,.40,.55)*(.5+.8*fbm(p*3.+t));
 gl_FragColor=vec4(c,1.);}`}));sky.frustumCulled=false;sky.renderOrder=-100;sc.add(sky);
// ---------- lit cut-outs: the spark really lights what it passes
const lit=(map,o={})=>new THREE.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{...G,map:{value:map},tint:{value:new THREE.Color(o.tint||'#fff')},warm:{value:o.warm??1},op:{value:o.op??1},rad:{value:o.rad??2.4},fireK:{value:o.fire??0},blur:{value:o.blur??0},low:{value:o.low??1}},vertexShader:VS,fragmentShader:`varying vec2 u;varying vec3 w;uniform sampler2D map;uniform vec3 tint,spark;uniform float warm,op,rad,heat,t,fireK,flash,blur,fire,low;void main(){vec4 c=texture2D(map,u,blur);if(c.a<.004)discard;
 float d=distance(w.xy,spark.xy)*1.+abs(w.z-spark.z)*.55;float g=warm*heat*heat/(1.+d*d*rad);float l=dot(c.rgb,vec3(.3,.5,.2));
 float fl=mix(1.,.80+.20*sin(t*11.)*sin(t*7.3+1.)+.10*sin(t*23.),fireK);vec3 b=c.rgb*tint*fl*mix(low,1.,smoothstep(0.,.3,u.y));b+=(c.rgb*1.6+l*.9+.02)*vec3(1.,.48,.16)*g*2.3;b+=flash*l*vec3(.7,.8,1.);b=b/(1.+max(b-.5,0.)*.95);gl_FragColor=vec4(b,c.a*op);}`});
const card=(m,x,y,z,w,h,ro=0)=>{const q=new THREE.Mesh(quad,m);q.position.set(x,y,z);q.scale.set(w,h,1);q.renderOrder=ro;sc.add(q);return q};
const world=[];{const g=new THREE.ShaderMaterial({transparent:true,depthWrite:false,uniforms:G,vertexShader:VS,fragmentShader:`varying vec2 u;varying vec3 w;void main(){float a=smoothstep(1.,.80,u.y);gl_FragColor=vec4(vec3(.030,.018,.010)*smoothstep(-.3,1.,u.y)*1.2,a);}`});const q=new THREE.Mesh(quad,g);q.position.set(0,-4.35,.03);q.scale.set(60,7.6,1);q.renderOrder=-9;sc.add(q);world.push(q)}const campQ=card(lit(camp,{fire:1,warm:.4,rad:1.3,tint:'#d8d2cc'}),0,4.5,0,7.2,12.8,-10);world.push(campQ);
// wider ground for big screens
for(const s of[-1,1]){const q=card(lit(camp,{fire:1,warm:.5,tint:'#8b93a8'}),s*7.15,4.5,-.02,-7.2,12.8,-11);world.push(q)}
if(t0){const T=[t0,t1];for(let i=0;i<9;i++){const s=rr(1.25,1.7),q=card(lit(T[i%2],{tint:i%2?'#7f94bd':'#6b80aa',low:.4,warm:.2}),(i-4)*3.1+rr(-.6,.6),5.2+rr(0,1.4),-7-R()*5,5.5*s*(R()<.5?-1:1),9.2*s,-20);world.push(q)}
 for(const[x,y,s,z]of[[-4.6,3.4,1.15,3.2],[4.9,4.2,1.25,3.6],[-5.4,10.6,1.0,2.6],[5.3,12.2,1.05,3]]){const q=card(lit(T[x<0?0:1],{tint:'#2a3550',warm:1.3,rad:1.3,blur:2.2}),x,y,z,5.5*s*(x<0?1:-1),9.2*s,20);world.push(q)}}
// ---------- flames on the fire
const flame=new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,uniforms:{...G},vertexShader:VS,fragmentShader:`varying vec2 u;uniform float t;${NOISE}void main(){vec2 p=vec2((u.x-.5)*2.,u.y);float n=fbm(vec2(p.x*2.6,p.y*2.2-t*2.3)),n2=fbm(vec2(p.x*6.+9.,p.y*4.6-t*4.1));p.x+=(n-.5)*.75*p.y;float w=mix(.52,.05,pow(p.y,.72))*(1.+.25*sin(t*3.));float f=smoothstep(w,w*.12,abs(p.x));f*=smoothstep(1.02,.25,p.y+n2*.62)*smoothstep(.0,.09,p.y);f=clamp(f*1.3,0.,1.);
 vec3 c=mix(vec3(.75,.11,.01),vec3(1.,.50,.10),smoothstep(.12,.55,f));c=mix(c,vec3(1.,.88,.55),smoothstep(.55,.98,f));gl_FragColor=vec4(c*f*1.25,f);}`});
const fl1=card(flame,0,1.02,.05,1.5,1.95,2),fl2=card(flame.clone(),.05,.86,.1,1.05,1.4,3);fl2.material.uniforms=flame.uniforms;world.push(fl1,fl2);
// ---------- clouds
const CL=[c1,c2,c3].filter(Boolean),clouds=[];if(CL.length)for(let i=0;i<34;i++){const inR=i<24,y=inR?rr(52,126):rr(120,150),z=inR?(R()<.28?rr(1.5,4.5):rr(-26,-2)):rr(-60,-12),s=inR?rr(6,13)*(1+Math.max(0,-z)*.05):rr(26,44);
 const q=card(lit(CL[i%3],{tint:z>0?'#434b5b':'#98a0ae',warm:2.2,rad:.55,op:z>0?.55:.9,blur:z>0?2:0}),rr(-9,9)*(1+Math.max(0,-z)*.05),y,z,s*(R()<.5?-1:1),s*.5,z>0?18:-30-z*.1);q.userData={vx:rr(-.25,.25)};clouds.push(q)}
// far cloud floor seen from above
const floorM=new THREE.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{...G},vertexShader:VS,fragmentShader:`varying vec2 u;varying vec3 w;uniform float t,y,flash;${NOISE}void main(){vec2 p=vec2(w.x*.060,w.z*.075);float n=fbm(p*1.6+t*.01),m=fbm(p*1.6+vec2(-.05,.10)+t*.01);float l=clamp(.40+(n-m)*6.5,0.,1.3)*smoothstep(.25,.62,n)*1.25;float far=smoothstep(-150.,-30.,w.z);vec3 c=mix(vec3(.10,.145,.235),vec3(.52,.60,.76),l*n*1.35);c=mix(vec3(.10,.15,.25),c,far);c+=flash*vec3(.5,.55,.8)*smoothstep(.55,.8,fbm(p*.9+7.));float a=smoothstep(126.,142.,y)*(1.-smoothstep(250.,300.,y))*smoothstep(-170.,-120.,w.z);gl_FragColor=vec4(c,a*.96);}`});
const floor=new THREE.Mesh(new THREE.PlaneGeometry(420,200),floorM);floor.rotation.x=-PI/2;floor.renderOrder=-35;sc.add(floor);
// ---------- soft glow points: trail, embers, rain of light
const PV=`attribute float s;attribute vec4 c;varying vec4 v;uniform float px;void main(){v=c;vec4 p=modelViewMatrix*vec4(position,1.);gl_PointSize=s*px/-p.z;gl_Position=projectionMatrix*p;}`;
const pool=n=>{const g=new THREE.BufferGeometry(),p=new Float32Array(n*3),s=new Float32Array(n),c=new Float32Array(n*4);g.setAttribute('position',new THREE.BufferAttribute(p,3));g.setAttribute('s',new THREE.BufferAttribute(s,1));g.setAttribute('c',new THREE.BufferAttribute(c,4));
 const m=new THREE.Points(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,depthTest:false,blending:THREE.AdditiveBlending,uniforms:{px:{value:900}},vertexShader:PV,fragmentShader:'varying vec4 v;void main(){float d=length(gl_PointCoord-.5)*2.;float a=exp(-d*d*5.)-.007;gl_FragColor=vec4(v.rgb*max(a,0.)*v.a,1.);}'}));m.frustumCulled=false;m.renderOrder=10;sc.add(m);
 const L=[];for(let i=0;i<n;i++)L.push({l:0});let k=0;return{m,L,add(o){L[k]=o;o.L=o.l;k=(k+1)%n},step(dt,wind){L.forEach((o,i)=>{if(o.l>0){o.l-=dt;o.vx+=(wind*.5-o.vx)*dt*.7;o.x+=(o.vx+Math.sin(G.t.value*3+i)*.25)*dt;o.y+=o.vy*dt;o.z+=(o.vz||0)*dt;o.vy*=1-dt*(o.drag||.4)}const q=o.l>0?o.l/o.L:0;p[i*3]=o.x||0;p[i*3+1]=o.l>0?o.y:-99;p[i*3+2]=o.z||0;s[i]=(o.s||0)*(.35+.65*q);const f=q*(o.fl?(.6+.4*Math.sin(G.t.value*30+i*7)):1);c.set([o.r||0,o.g||0,o.b||0,f],i*4)});for(const a of['position','s','c'])g.attributes[a].needsUpdate=true}}};
const P=pool(low?260:420);
// ---------- the spark: a hot core with a soft warm halo
const halo=new THREE.ShaderMaterial({transparent:true,depthWrite:false,depthTest:false,blending:THREE.AdditiveBlending,uniforms:{...G,end:{value:0}},vertexShader:VS,fragmentShader:`varying vec2 u;uniform float t,heat,end;${NOISE}void main(){vec2 p=(u-.5)*2.;float d=length(p),f=.9+.1*sin(t*31.)*sin(t*17.);float core=exp(-d*d*(950.-420.*heat));float h=exp(-d*13.)*.62+exp(-d*3.4)*.085-.0029;float a=atan(p.y,p.x);float st=end*(pow(abs(cos(a*2.)),90.)*exp(-d*3.)+pow(abs(sin(a*2.)),90.)*exp(-d*3.));vec3 c=vec3(1.,.90,.70)*core*2.6+mix(vec3(1.,.40,.09),vec3(.75,.86,1.),end)*max(h,0.)*f*(.25+.9*heat)+vec3(.85,.92,1.)*st*1.4;gl_FragColor=vec4(c,1.);}`});
const spk=card(halo,0,1,0,5,5,12);
// ---------- things in the air
const M={};
M.lantern=new THREE.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{...G},vertexShader:VS,fragmentShader:`varying vec2 u;uniform float t;${NOISE}void main(){vec2 p=(u-.5)*2.;float w=.50+.16*smoothstep(-.8,.35,p.y)-.30*smoothstep(.42,.86,p.y)*smoothstep(.42,.86,p.y);float b=smoothstep(w,w-.03,abs(p.x))*smoothstep(-.80,-.77,p.y)*smoothstep(.80,.76,p.y);float x=p.x/w;float shade=sqrt(max(0.,1.-x*x*.8));float fire=exp(-length((p-vec2(0.,-.62))*vec2(1.5,.95))*1.9);float rib=.90+.10*smoothstep(.0,.05,abs(fract(x*1.5+.5)-.5))-.05*vn(p*vec2(30.,9.));vec3 c=(vec3(.60,.16,.035)*.55+vec3(1.,.47,.12)*fire*1.75+vec3(1.,.85,.5)*pow(fire,3.)*1.0)*shade*rib;float rim=smoothstep(.05,.0,abs(p.y+.775))*step(abs(p.x),w);c=mix(c,vec3(.10,.035,.015),rim*.8);float g=exp(-length(p*vec2(1.,.85))*2.6)*.34;gl_FragColor=vec4(c*b+vec3(1.,.42,.10)*g*(1.-b*.7),max(b,g*.55));}`});
M.rain=new THREE.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{...G},vertexShader:VS,fragmentShader:`varying vec2 u;varying vec3 w;uniform vec3 spark;uniform float heat;void main(){vec2 p=vec2((u.x-.5)*2.,u.y*4.);vec2 q=vec2(p.x/.50,(p.y-.62)/.56);float d=length(q);float a=smoothstep(1.,.90,d);float rim=pow(min(d,1.),2.6);vec3 wm=vec3(1.,.52,.20)*heat/(1.+dot(w.xy-spark.xy,w.xy-spark.xy)*.30);vec2 l=normalize(spark.xy-w.xy+.001);
 vec3 c=mix(vec3(.05,.075,.12),vec3(.52,.66,.90),rim*(.45+.55*smoothstep(-.6,.9,q.y)));c+=vec3(.9,.95,1.)*smoothstep(.26,.08,length(q-vec2(-.34,.42)))*.9+vec3(.35,.45,.65)*smoothstep(.5,.0,length(q-vec2(.25,-.55)))*.5;c+=wm*(rim*1.6*max(0.,dot(l,normalize(q+.001)))+.9*smoothstep(.34,.0,length(q+l*-.5)));
 float st=exp(-p.x*p.x*16.)*smoothstep(4.,.9,p.y)*step(.62,p.y)*(1.-a);gl_FragColor=vec4(mix(vec3(.45,.58,.80)+wm*.8,c,a),max(a*.92,st*.30));}`});
M.bird=new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:2,uniforms:{...G,ph:{value:0}},vertexShader:VS,fragmentShader:`varying vec2 u;varying vec3 w;uniform vec3 spark;uniform float heat;${NOISE}void main(){float x=abs(u.x-.5)*2.,y=u.y;float up=.585+.13*sin(min(x*3.6,3.1))-.20*x*x+.05*x;float fin=.5+.5*cos(x*26.);float lo=.50-.13*sin(min(x*2.9,3.1))+.045*fin*smoothstep(.15,.5,x)+.10*x*x;float wing=smoothstep(.0,.02,up-y)*smoothstep(.0,.02,y-lo)*step(x,.97);float body=smoothstep(1.,.93,length(vec2((u.x-.5)/.046,(y-.52)/.17)));float head=smoothstep(1.,.92,length(vec2((u.x-.5)/.040,(y-.68)/.062)));float ear=step(abs(abs(u.x-.5)-.022),.012*(1.-smoothstep(.70,.77,y)))*step(.70,y)*step(y,.77);float a=max(max(wing,body),max(head,ear));float g=heat/(1.+dot(w.xy-spark.xy,w.xy-spark.xy)*.42);
 float mem=.7+.5*vn(vec2(x*9.,y*16.));float edge=smoothstep(.055,.0,up-y)*wing;vec3 c=vec3(.030,.038,.058)*mem+vec3(.30,.38,.54)*edge+vec3(.10,.13,.19)*(body+head)*smoothstep(.45,.75,y);c+=vec3(1.,.48,.16)*g*(.30+.55*smoothstep(.16,.0,y-lo))*mem;float eye=smoothstep(.0085,.004,length(vec2(abs(u.x-.5)-.016,(y-.69)*.62)));c+=eye*vec3(1.,.55,.15)*1.3;gl_FragColor=vec4(c,a);}`});
M.ice=new THREE.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{...G},vertexShader:VS,fragmentShader:`varying vec2 u;varying vec3 w;uniform vec3 spark;uniform float heat,t;${NOISE}void main(){vec2 p=(u-.5)*2.;float r=length(p),a=atan(p.y,p.x);float s=PI_/3.;a=mod(a+s*.5,s)-s*.5;vec2 q=vec2(cos(a),abs(sin(a)))*r;float l=smoothstep(.045,.015,q.y)*step(q.x,.94);for(int i=0;i<4;i++){float k=.28+.17*float(i);vec2 b=q-vec2(k,0.);float d=abs(b.y-b.x*1.1)*.67;l=max(l,smoothstep(.034,.010,d)*step(0.,b.x)*step(b.x,.24-.04*float(i)));}float hx=smoothstep(.24,.22,q.x);l=max(l,hx*.55);float g=exp(-r*2.7)*.22;float wm=heat/(1.+dot(w.xy-spark.xy,w.xy-spark.xy)*.6);vec3 c=mix(vec3(.55,.80,1.),vec3(1.,.72,.42),clamp(wm*1.4,0.,.8));gl_FragColor=vec4(c*(l+g)*(.8+.4*sin(t*3.+w.y)),clamp(l*.9+g,0.,1.));}`.replace('PI_','3.14159')});
M.sat=new THREE.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{...G},vertexShader:VS,fragmentShader:`varying vec2 u;varying vec3 w;uniform vec3 spark;uniform float heat,t;void main(){vec2 p=(u-.5)*vec2(4.,2.);float ax=abs(p.x);float pan=step(.52,ax)*step(ax,1.92)*step(abs(p.y),.36);vec2 g=abs(fract(vec2((ax-.52)/.28,(p.y+.36)/.24))-.5);float line=smoothstep(.44,.48,max(g.x,g.y));float bar=step(ax,.55)*step(abs(p.y),.045);float body=step(ax,.30)*step(abs(p.y),.44);float a=max(max(pan,bar),body);float wm=heat/(1.+dot(w.xy-spark.xy,w.xy-spark.xy)*.35);vec3 c=pan*mix(vec3(.035,.075,.20)+.10*smoothstep(.3,-.3,p.x*.3+p.y)*vec3(.4,.6,1.),vec3(.55,.6,.68)*.55,line);c=mix(c,vec3(.62,.50,.25)*(.45+.55*smoothstep(.3,-.3,p.x))*(.8+.2*sin(p.x*50.)*sin(p.y*44.)),body);c=mix(c,vec3(.5),bar*(1.-body)*(1.-pan));c+=a*vec3(1.,.5,.18)*wm*.55;float bl=step(.93,fract(t*.7))*exp(-length(p-vec2(.0,.5))*9.);c+=vec3(1.,.15,.1)*bl*2.;gl_FragColor=vec4(c,max(a,bl));}`});
const ents=[];const ent=(k,x,y,o={})=>{const S={ember:.3,lantern:1.45,rain:.5,bird:2.9,ice:.95,sat:3.0}[k]*(o.s||1);let q;if(k=='ember'){q={position:new THREE.Vector3(x,y,0),visible:true}}else{q=card(k=='bird'?M.bird.clone():M[k],x,y,0,S*(k=='sat'?1:k=='lantern'?.92:1),k=='sat'?S/2:k=='rain'?S*2:S,6);if(k=='bird')Object.assign(q.material.uniforms,G)}ents.push({k,q,x,y,x0:x,vx:0,vy:0,ph:rr(0,9),s:o.s||1,...o})};
const clear=()=>{for(const e of ents)if(e.q.isMesh)sc.remove(e.q);ents.length=0};
const half=()=>Math.min(3.05,H*cam.aspect/2-.35);
const build=()=>{clear();const W=half();let y=7,side=1;const put=(k,o)=>ent(k,rr(-W,W)*.92,y+rr(-.5,.5),o);
 while(y<Z.end-6){side=-side;
  if(y<Z.forest){put('ember');y+=2.5}
  else if(y<Z.air){if(R()<.52)put('ember');else if(R()<.30)put('lantern',{vx:rr(-.3,.3)});if(y>20&&R()<.34)ent('bird',side*(W+2),y+1.5,{fly:-side*rr(1.5,2.5)});y+=rr(2.3,3.3)}
  else if(y<Z.rain){const gap=rr(-W,W)*.7;for(let i=0;i<3;i++){const x=rr(-W,W);if(Math.abs(x-gap)>.95)ent('rain',x,y+rr(0,3),{fall:rr(2.2,3.6),s:rr(.8,1.35)})}if(R()<.52)ent(R()<.35?'lantern':'ember',gap,y);y+=rr(3.0,4.0)}
  else if(y<Z.above){if(R()<.5)put('lantern',{vx:rr(-.35,.35),s:rr(.85,1.15)});if(R()<.45)ent('bird',side*(W+2),y+2,{fly:-side*rr(2,3),s:1.15});if(R()<.35)put('ember');y+=rr(3.4,4.6)}
  else if(y<Z.aurora){const n=R()<.5?2:1;for(let i=0;i<n;i++)put('ice',{dr:rr(-.9,.9),s:rr(.8,1.5),fall:rr(.2,.9)});if(R()<.64)put('ember',{cool:1});y+=rr(3,4)}
  else{if(R()<.5)ent('sat',side*rr(.3,W),y+1,{dr:rr(-.5,.5),sp:rr(-.25,.25)});if(R()<.6)put('ember',{cool:1});if(R()<.3)put('ice',{dr:rr(-.6,.6),s:.8,fall:.3});y+=rr(3.6,4.8)}}};
// ---------- finishing: bloom, then grade, vignette, grain
const comp=new EffectComposer(ren,new THREE.WebGLRenderTarget(4,4,{type:THREE.HalfFloatType}));comp.addPass(new RenderPass(sc,cam));const bloom=new UnrealBloomPass(new THREE.Vector2(256,256),.55,.5,.74);comp.addPass(bloom);
const grade=new ShaderPass({uniforms:{tDiffuse:{value:null},t:G.t,asp:G.asp,hurt:{value:0},fade:{value:1}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:`varying vec2 u;uniform sampler2D tDiffuse;uniform float t,hurt,fade;${NOISE}void main(){vec2 p=u-.5;vec3 c=texture2D(tDiffuse,u).rgb;c.r=mix(c.r,texture2D(tDiffuse,u+p*.0022).r,.8);c.b=mix(c.b,texture2D(tDiffuse,u-p*.0022).b,.8);c=c/(1.+max(c-.72,0.)*.62);c=mix(c,c*c*(3.-2.*c),.22);float v=dot(p*vec2(.95,.78),p*vec2(.95,.78));c*=1.-v*1.05;c=mix(c,vec3(.10,.16,.28)*(.3+c),hurt*.55);c+=(h21(u*vec2(811.,1423.)+fract(t)*19.)-.5)*.022;gl_FragColor=vec4(c*fade,1.);}`});comp.addPass(grade);
const size=()=>{const w=innerWidth,h=innerHeight;ren.setPixelRatio(FILM?devicePixelRatio:Math.min(devicePixelRatio,low?1.25:1.75));ren.setSize(w,h,false);comp.setPixelRatio(ren.getPixelRatio());comp.setSize(w,h);cam.aspect=w/h;cam.updateProjectionMatrix();G.asp.value=w/h;P.m.material.uniforms.px.value=h*ren.getPixelRatio()/H*D};addEventListener('resize',size);size();
// ---------- sound: everything made in code, no music
let AC,snd=null,mute=false;try{mute=localStorage.sparkMute=='1'}catch{}
const audio=()=>{if(AC||FILM)return;try{AC=new(window.AudioContext||webkitAudioContext)()}catch{return}const n=AC.sampleRate*3,b=AC.createBuffer(1,n,AC.sampleRate),d=b.getChannelData(0);let l=0;for(let i=0;i<n;i++){l=l*.96+(Math.random()*2-1)*.04;d[i]=l*3+(Math.random()*2-1)*.18}
 const out=AC.createGain();out.gain.value=mute?0:.8;out.connect(AC.destination);const ch=(t,f,q)=>{const s=AC.createBufferSource();s.buffer=b;s.loop=true;const fl=AC.createBiquadFilter();fl.type=t;fl.frequency.value=f;fl.Q.value=q;const g=AC.createGain();g.gain.value=0;s.connect(fl);fl.connect(g);g.connect(out);s.start(Math.random()*0);return{g:g.gain,f:fl.frequency}};snd={out,b,wind:ch('bandpass',420,.6),rain:ch('highpass',2600,.3),fire:ch('lowpass',380,.4),air:ch('lowpass',120,.5)}};
const blip=(f,l,v,type='sine',f2)=>{if(!snd||mute)return;const o=AC.createOscillator(),g=AC.createGain(),t=AC.currentTime;o.type=type;o.frequency.setValueAtTime(f,t);if(f2)o.frequency.exponentialRampToValueAtTime(f2,t+l);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+.012);g.gain.exponentialRampToValueAtTime(.0004,t+l);o.connect(g);g.connect(snd.out);o.start(t);o.stop(t+l+.05)};
const hiss=(f,l,v)=>{if(!snd||mute)return;const s=AC.createBufferSource(),fl=AC.createBiquadFilter(),g=AC.createGain(),t=AC.currentTime;s.buffer=snd.b;fl.type='highpass';fl.frequency.value=f;g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.0004,t+l);s.connect(fl);fl.connect(g);g.connect(snd.out);s.start(t,Math.random()*2);s.stop(t+l)};
const buzz=n=>{try{navigator.vibrate&&navigator.vibrate(n)}catch{}};
// ---------- play
const S={mode:'start',x:0,y:1,vx:0,vy:0,heat:1,tx:0,wind:0,t:0,got:0,near:0,combo:0,hurt:0,zone:-1,end:0,shake:0};let best=0;try{best=+localStorage.sparkBest||0}catch{}
const fmt=m=>m>=1e6?['1,000','km']:m>=1000?[(m/1000).toFixed(m<1e4?1:0).replace(/\B(?=(\d{3})+$)/g,','),'km']:[String(Math.round(m)),'m'];
const note=(s,l=1.8)=>{$('note').textContent=s;$('note').style.opacity=1;S.nt=l};
const reset=(seed)=>{sd=seed||(1+Math.floor(Math.random()*2e9));Object.assign(S,{cm:0,x:0,y:1.15,vx:0,vy:0,heat:1,tx:0,wind:0,t:0,got:0,combo:0,hurt:0,zone:-1,end:0,shake:0,flashT:3});for(const o of P.L)o.l=0;build();halo.uniforms.end.value=0;grade.uniforms.fade.value=1};
const start=()=>{audio();AC&&AC.resume();reset();S.mode='play';$('start').hidden=$('end').hidden=true;$('hud').hidden=false;note('Slide to steer',2.4)};
const finish=win=>{S.mode=win?'win':'out';S.end=0;S.top=S.y;const r=real(S.y);if(win)best=1e6;else best=Math.max(best,Math.round(r));try{localStorage.sparkBest=best}catch{}if(!win){hiss(1800,1.3,.35);buzz([40,60,90]);for(let i=0;i<14;i++)P.add({x:S.x,y:S.y,z:0,vx:rr(-.6,.6),vy:rr(.2,1.3),l:rr(.8,2),s:.5,r:.20,g:.22,b:.26})}else{[523,784,1047,1568].forEach((f,i)=>setTimeout(()=>blip(f,2.2,.10),i*130));buzz(120)}};
const card2=()=>{const[a,b]=fmt(real(S.top)),win=S.mode=='win';$('big').textContent=win?'You are a star.':a+' '+b;const t=`${Math.floor(S.t/60)}:${String(Math.floor(S.t%60)).padStart(2,'0')}`;const z=NAMES.filter(n=>n[0]<=S.top).pop()[1];$('detail').textContent=win?`From a campfire to space in ${t}, and you never went out.`:`You went out at: ${z}. Best so far: ${fmt(best).join(' ')}.`;$('end').hidden=false;$('hud').hidden=true};
const hit=(e,a,msg)=>{if(S.inv>0)return;S.heat-=a;S.hurt=1;S.shake=.5;S.inv=.9;S.combo=0;hiss(2600,.5,.30);blip(190,.25,.12,'triangle',90);buzz(45);for(let i=0;i<16;i++)P.add({x:S.x,y:S.y,z:0,vx:rr(-2,2),vy:rr(-1.5,1.8),l:rr(.3,.9),s:.34,r:1,g:.45,b:.12,fl:1});if(!S[msg]){S[msg]=1;note(msg,1.6)}};
const step=dt=>{G.t.value+=dt;S.inv=Math.max(0,(S.inv||0)-dt);S.hurt=Math.max(0,S.hurt-dt*1.9);S.shake=Math.max(0,S.shake-dt*1.6);if(S.nt>0&&(S.nt-=dt)<=0)$('note').style.opacity=0;
 const t=G.t.value,play=S.mode=='play',W=half();
 if(S.mode=='start'){S.x=Math.sin(t*.9)*.4;S.y=3.1+Math.sin(t*1.3)*.25;S.heat=1}
 if(play){S.t+=dt;S.wind=Math.sin(t*.55)*.55+Math.sin(t*1.37+2)*.4;if(S.y>Z.air&&S.y<Z.rain)S.wind*=2.1;if(S.y>Z.aurora)S.wind*=.25;
  S.vx+=((S.tx-S.x)*26-S.vx*8.2+S.wind*2.2)*dt;S.x+=S.vx*dt;if(Math.abs(S.x)>W){S.x=Math.sign(S.x)*W;S.vx*=-.2}
  const v=(S.y<Z.forest?3.1:S.y<Z.air?4.3:S.y<Z.rain?4.5:5.3)*(.72+.28*S.heat)+(S.boost||0);S.boost=Math.max(0,(S.boost||0)-dt*2.6);S.vy+=(v-S.vy)*dt*2.2;S.y+=S.vy*dt;
  S.heat-=dt*(S.y<Z.forest?.028:S.y<Z.air?.050:S.y<Z.rain?.058:.062);
  for(const e of ents){if(e.dead)continue;const dy=e.y-S.y;if(dy>16)continue;if(dy<-9){e.dead=1;e.q.visible=false;continue}
   if(e.fall)e.y-=e.fall*dt;if(e.dr)e.x=e.x0+Math.sin(t*.7+e.ph)*e.dr;if(e.vx)e.x=e.x0+Math.sin(t*.4+e.ph)*e.vx*2.4;if(e.fly&&dy<9)e.x+=e.fly*dt;if(e.k=='lantern')e.y+=.55*dt;
   const r={ember:.62,lantern:.85,rain:.36,bird:.62,ice:.42,sat:.62}[e.k]*(e.s||1),d=Math.hypot((e.x-S.x)*(e.k=='sat'?.62:1),e.y-S.y);
   if(d<r){if(e.k=='ember'||e.k=='lantern'){e.dead=1;S.got++;S.combo++;const big=e.k=='lantern';S.heat=Math.min(1,S.heat+(big?.42:.20));S.boost=big?2.6:1.1;blip([392,440,523,587,659,784,880,1047][Math.min(7,S.combo-1)],.5,.13);blip([784,880,1047,1175,1319,1568,1760,2093][Math.min(7,S.combo-1)],.35,.05);buzz(12);if(big&&!S.L1){S.L1=1;note('Lanterns keep you hot',1.6)}for(let i=0;i<(big?26:12);i++)P.add({x:e.x,y:e.y,z:0,vx:rr(-1.8,1.8),vy:rr(-.6,2.6),l:rr(.4,1.3),s:rr(.18,.42),r:1,g:e.cool?.75:.55,b:e.cool?.55:.16,fl:1});if(!big)e.q.visible=false;else{e.gone=.4}}
    else if(!(S.inv>0)){const M_={rain:[.20,'Rain puts you out'],bird:[.22,'Watch the wings'],ice:[.22,'Ice steals your heat'],sat:[.34,'Mind the satellites']}[e.k];hit(e,...M_)}}}
  if(S.heat<=0){S.heat=0;finish(false)}else if(S.y>=Z.end)finish(true);
  const z=NAMES.filter(n=>n[0]<=S.y).length-1;if(z!=S.zone){if(S.zone>=0&&z>1)note(NAMES[z][1],1.9);S.zone=z;$('place').textContent=NAMES[z][1]}
  const[a,b]=fmt(real(S.y));$('an').textContent=a;$('au').textContent=b;$('heat').firstElementChild.style.width=100*S.heat+'%';$('heat').className=S.heat<.28?'low':''}
 if(S.mode=='out'){S.end+=dt;S.vy=lerp(S.vy,-.5,dt*2);S.y+=S.vy*dt;S.x+=S.wind*.2*dt;if(S.end>1.5&&$('end').hidden&&!FILM)card2()}
 if(S.mode=='win'){S.end+=dt;S.vy=lerp(S.vy,.25,dt*1.4);S.y+=S.vy*dt;S.x=lerp(S.x,0,dt);S.heat=1;halo.uniforms.end.value=sm(.1,1.8,S.end);if(S.end>3.4&&$('end').hidden&&!FILM)card2()}
 // storm light
 let fl=0;if(S.y>62&&S.y<135){S.flashT-=dt;if(S.flashT<0){S.flashT=rr(2.6,6);S.fl=.55;if(snd&&!mute){const g=S;setTimeout(()=>{blip(62,1.8,.26,'sawtooth',34);hiss(90,1.6,.20)},380)}}}S.fl=Math.max(0,(S.fl||0)-dt);fl=S.fl>0?(S.fl>.42||S.fl<.3&&S.fl>.16?1:.25)*S.fl*1.6:0;G.flash.value=fl;
 // trail
 if(S.heat>0&&S.mode!='out'){S.em=(S.em||0)+dt*(26+30*S.heat);while(S.em>1){S.em--;const q=R();P.add({x:S.x+rr(-.06,.06),y:S.y-rr(0,.12),z:rr(-.1,.1),vx:-S.vx*.12+rr(-.25,.25),vy:S.mode=='start'?rr(-.5,.1):S.vy*.42+rr(-.5,.2),drag:.9,l:rr(.35,1.15),s:rr(.10,.30)*(.5+.5*S.heat),r:1,g:lerp(.38,.72,q),b:lerp(.06,.28,q),fl:q>.5})}}
 if(S.y<22){S.fe=(S.fe||0)+dt*22;while(S.fe>1){S.fe--;P.add({x:rr(-.35,.35),y:rr(.5,1.1),z:rr(-.2,.5),vx:rr(-.3,.3),vy:rr(1.2,3.1),drag:.25,l:rr(1,3.4),s:rr(.05,.15),r:1,g:rr(.35,.6),b:.10,fl:1})}}
 P.step(dt,S.wind);
 if(snd){const k=AC.currentTime,y=S.y,set=(a,v)=>a.setTargetAtTime(v,k,.18);set(snd.wind.g,(.05+.022*Math.abs(S.vx)+.05*Math.abs(S.wind))*(1-sm(300,392,y)));set(snd.wind.f,320+90*Math.abs(S.vx)+y*.9);set(snd.rain.g,.09*sm(50,70,y)*(1-sm(118,136,y)));set(snd.fire.g,.55*(1-sm(3,20,y)));set(snd.air.g,.5*sm(290,380,y));if(y<14&&Math.random()<dt*7)hiss(1500+Math.random()*3500,.03+Math.random()*.04,.10*(1-y/14))}};
const draw=()=>{const t=G.t.value,k=S.mode=='start'?0:1;S.cm=S.mode=='start'?0:Math.min(1,(S.cm||0)+.02);const ty=lerp(.55,Math.max(3.9,S.y+EYE),sm(0,1,S.cm));cam.position.x=lerp(cam.position.x,S.x*.16,.12)+(Math.sin(t*61)*S.shake*.12);cam.position.y=(FILM&&S.cy!==undefined)?S.cy:ty+Math.sin(t*53)*S.shake*.10;cam.rotation.z=-S.vx*.0045;
 G.spark.value.set(S.x,S.y,0);G.heat.value=cl(S.heat);G.y.value=S.y;halo.uniforms;spk.position.set(S.x,S.y,0);const s=S.heat<=0?.001:(1.9+2.9*S.heat)*(1+1.5*halo.uniforms.end.value);spk.scale.set(s,s,1);
 floor.position.set(0,Math.min(S.y-7,lerp(118,S.y-60,sm(128,300,S.y))),-70);
 for(const q of world)q.visible=Math.abs(q.position.y-cam.position.y)<H*.5+Math.abs(q.scale.y)*.5+10;
 for(const q of clouds){q.position.x+=q.userData.vx*.016;q.visible=Math.abs(q.position.y-cam.position.y)<26&&S.y>30&&S.y<190}
 for(const e of ents){const on=!e.dead&&Math.abs(e.y-S.y)<15||e.gone>0;if(e.k=='ember'){if(on&&!e.dead){const f=.75+.25*Math.sin(t*5+e.ph);EM.push([e.x,e.y+Math.sin(t*1.6+e.ph)*.10,f,e.cool])}continue}e.q.visible=on;if(!on)continue;e.q.position.set(e.x,e.y,0);if(e.gone>0){e.gone-=.016;e.q.scale.multiplyScalar(1.03);if(e.gone<=0)e.q.visible=false}if(e.k=='lantern')e.q.rotation.z=Math.sin(t*.9+e.ph)*.07;if(e.k=='ice')e.q.rotation.z=t*.25+e.ph;if(e.k=='sat')e.q.rotation.z=e.ph+t*(e.sp||.1);if(e.k=='bird'){const f=Math.sin(t*9+e.ph);e.q.scale.y=2.9*e.s*(.55+.45*f*.9);e.q.scale.x=2.9*e.s*(.92+.08*f)*(e.fly<0?-1:1);e.q.rotation.z=-Math.sign(e.fly)*.10}}
 emb.set(EM);EM.length=0;grade.uniforms.hurt.value=S.hurt;comp.render()};
// embers to catch: one points object
const EM=[];const emb=(()=>{const n=24,g=new THREE.BufferGeometry(),p=new Float32Array(n*6),s=new Float32Array(n*2),c=new Float32Array(n*8);g.setAttribute('position',new THREE.BufferAttribute(p,3));g.setAttribute('s',new THREE.BufferAttribute(s,1));g.setAttribute('c',new THREE.BufferAttribute(c,4));const m=new THREE.Points(g,P.m.material);m.frustumCulled=false;m.renderOrder=9;sc.add(m);return{set(L){for(let i=0;i<n;i++){const e=L[i];for(let j=0;j<2;j++){const k=i*2+j;p[k*3]=e?e[0]:0;p[k*3+1]=e?e[1]:-99;p[k*3+2]=0;s[k]=e?(j?.34:1.5)*e[2]:0;c.set(e?(j?[1.6,1.35,1,1]:e[3]?[.55,.42,.62,.6]:[1,.42,.10,.62]):[0,0,0,0],k*4)}}for(const a of['position','s','c'])g.attributes[a].needsUpdate=true}}})();
// ---------- input: slide anywhere, or arrow keys
let pid=null,px=0,ptx=0;const perPx=()=>H*cam.aspect/innerWidth*1.35;
addEventListener('pointerdown',e=>{if(e.target.closest('button,a'))return;pid=e.pointerId;px=e.clientX;ptx=S.tx});addEventListener('pointermove',e=>{if(e.pointerId!==pid)return;S.tx=cl(ptx+(e.clientX-px)*perPx(),-half(),half())});const up=e=>{if(e.pointerId===pid)pid=null};addEventListener('pointerup',up);addEventListener('pointercancel',up);
const K={};addEventListener('keydown',e=>{K[e.key]=1;if((e.key==' '||e.key=='Enter')&&S.mode!='play'&&(!$('start').hidden||!$('end').hidden)&&!e.repeat&&e.target.tagName!='BUTTON'){e.preventDefault();start()}});addEventListener('keyup',e=>{K[e.key]=0});
const wave=()=>{$('waves').style.opacity=mute?.15:1};wave();$('sound').onclick=()=>{audio();mute=!mute;if(snd)snd.out.gain.value=mute?0:.8;wave();try{localStorage.sparkMute=mute?1:0}catch{}};
$('play').onclick=$('again').onclick=start;$('share').onclick=async()=>{const u=location.origin+location.pathname,tx=S.mode=='win'?"I flew a spark from a campfire to space and never went out. Your turn:":`My spark made it to ${fmt(best).join(' ')}. Can you stay lit longer?`;try{if(navigator.share)await navigator.share({text:tx,url:u});else{await navigator.clipboard.writeText(tx+' '+u);$('share').textContent='Link copied'}}catch{}};
if(best)$('best').textContent='Your best: '+(best>=1e6?'you became a star':fmt(best).join(' '));
document.addEventListener('visibilitychange',()=>{if(AC)document.hidden?AC.suspend():AC.resume()});
reset(7);S.y=3.1;cam.position.y=.55;window.GAME={S,Z,step,draw,start,reset,ents,P,G,half,cam,halo,bloom,build,finish,cl};$('loading').remove();
if(!FILM){let l=0,acc=0,slow=0,n=0;const loop=now=>{requestAnimationFrame(loop);const dt=Math.min(.05,(now-l)/1000||0);l=now;if(K.ArrowLeft||K.a)S.tx=cl(S.tx-dt*6.5,-half(),half());if(K.ArrowRight||K.d)S.tx=cl(S.tx+dt*6.5,-half(),half());for(let r=dt;r>0;r-=1/60)step(Math.min(r,1/60));draw();
 n++;if(dt>.026)slow++;if(n==90){if(slow>45&&ren.getPixelRatio()>.8){const p=ren.getPixelRatio()*.8;ren.setPixelRatio(p);comp.setPixelRatio(p);P.m.material.uniforms.px.value=innerHeight*p/H*D;comp.setSize(innerWidth,innerHeight)}n=slow=0}};requestAnimationFrame(loop)}
window.READY=1};
main();
