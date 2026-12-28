import re
s=open('/home/claude/aisignaldaily.github.io/media/2026-12-27-moto/v6.html').read()
def R(a,b,n=1):
    global s
    assert s.count(a)>=1,('MISSING',a[:70]); s=s.replace(a,b) if n==0 else s.replace(a,b,n)
# ---------- page ----------
a=s.index('<title>');b=s.index('<script type="module">')
s=s[:a]+open('/home/claude/fightb/g2/head.html').read()+s[b:]
R("const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });\nconst PIXELS = Math.min(window.devicePixelRatio || 1, 2);",
"""const FILM = /[?&]film/.test(location.search), PHONE = matchMedia('(pointer: coarse)').matches;
const renderer = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: FILM, powerPreference: 'high-performance' });
// picture quality steps down by itself until the race runs smoothly
const LEVELS = [[2, 1, 1], [1.5, 1, 1], [1.2, 1, 0.8], [1, 1, 0.6], [0.85, 0, 0], [0.7, 0, 0]];   // pixels, shadows, mirror
let level = FILM ? 0 : PHONE ? 1 : 1, PIXELS = Math.min(window.devicePixelRatio || 1, LEVELS[level][0]);""")
R("type: THREE.HalfFloatType, samples: 4 }","type: THREE.HalfFloatType, samples: PHONE ? 2 : 4 }")
R("resize();\n\n// ---------- track","""resize();
function setLevel(n) {
  level = clamp(n, 0, LEVELS.length - 1);
  PIXELS = Math.min(window.devicePixelRatio || 1, LEVELS[level][0]);
  renderer.setPixelRatio(PIXELS); composer.setPixelRatio(PIXELS); resize();
  sun.castShadow = !!LEVELS[level][1];
  wetUniforms.uMirrorOn.value = zone === 'city' && LEVELS[level][2] ? 1 : 0;
}

// ---------- track""")
R("wetUniforms.uMirrorOn.value = night ? 1 : 0;","wetUniforms.uMirrorOn.value = night && LEVELS[level][2] ? 1 : 0;")
R("if (zone !== 'city') return;\n","if (zone !== 'city' || !LEVELS[level][2]) return;\n")
R("PIXELS * 0.5)), h =","PIXELS * 0.5 * LEVELS[level][2])), h ="); R("window.innerHeight * PIXELS * 0.5))","window.innerHeight * PIXELS * 0.5 * LEVELS[level][2]))")
# ---------- input ----------
a=s.index("let touchSteer = 0;");b=s.index("// ---------- the field: you in red")
s=s[:a]+open('/home/claude/fightb/g2/input.js').read()+"\n"+s[b:]
R("const game = { time: 0,","const START = -700, RACE_END = FINISH - 150;\nconst race = { kos: 0, state: 'menu', t: 0, clock: 0, crash: 0, safe: 0, draft: 0, tops: 0, crashes: 0, spin: 0, result: null, away: 0 };\nconst game = { time: 0,")
# ---------- driving ----------
R("if (Math.abs(r.x) > edge) { r.x = clamp(r.x, -edge, edge); r.heading *= Math.exp(-6 * dt); }",
"""if (Math.abs(r.x) > edge) {
    const hard = Math.sin(r.heading) * r.speed * Math.sign(r.x);
    r.x = clamp(r.x, -edge, edge);
    if (r === me && race.state === 'race') {
      if (hard > 6.5 && race.crash <= 0 && race.safe <= 0) crash(Math.sign(r.x)); else { r.speed -= 9 * dt; game.jolt = Math.max(game.jolt, 0.45); r.scraping = 0.15; }
    }
    r.heading *= Math.exp(-6 * dt);
  }""")
a=s.index("  const steerKey = clamp(");b=s.index("  if (Math.abs(me.x) > ROAD_HALF && me.speed > 14)")
s=s[:a]+open('/home/claude/fightb/g2/drive.js').read()+s[b:]
R("  advance(me, turn, mine, dt);\n","  advance(me, turn, mine, dt);\n  if (race.crash > 0) tumble(dt);\n")
R("      : safe * 0.98 + clamp(error * 0.25, -4, 3);","      : rivalPace(r, safe);")
R("    const push = (side < 0 ? -1 : 1) * room * (1 - Math.exp(-10 * dt)) * 0.5;","    if (race.state === 'race') bikeContact(a, b, b.dist - a.dist, side);\n    if (race.safe > 0 && a === me || !isUp(a) || !isUp(b)) continue;\n    const push = (side < 0 ? -1 : 1) * room * (1 - Math.exp(-10 * dt)) * 0.5;")
R("if (!auto || t <= 0) return ['chase', 0, 1, -1];","if (race.state === 'done') return ['front', Math.min(race.t, 3.4) , 3.4, 77];\n  if (!auto || t <= 0) return ['chase', 0, 1, -1];")
R("  if (me.dist >= FINISH) restart();","  if (me.dist >= FINISH && race.state === 'menu') toStart();")
R("(1 - smooth(FINISH - 30, FINISH, me.dist))","(race.state === 'menu' ? 1 - smooth(FINISH - 30, FINISH, me.dist) : race.crash > 0 ? smooth(0, 0.3, race.crash) : 1)")
# restart -> toStart
a=s.index("// back to the coast for another run");b=s.index("function update(dt) {")
s=s[:a]+open('/home/claude/fightb/g2/race.js').read()+"\n"+s[b:]
# ---------- hud + loop ----------
a=s.index("// ---------- small race display ----------")
s=s[:a]+open('/home/claude/fightb/g2/ui.js').read()+"\n</script>\n</body>\n</html>\n"
open('/home/claude/aisignaldaily.github.io/builds/moto-race/index.html','w').write(s)
s=open('/home/claude/aisignaldaily.github.io/builds/moto-race/index.html').read()
# play camera: a bit further back and higher, stays behind the bike, calmer blur and shake
R("const back = 3.35 - 0.75 * rush, off = 0.34 - me.lean * 0.45;","const back = 4.7 - 0.7 * rush, off = 0.10 - me.lean * 0.18;")
R("camera.position.set(at.x - fx * back + rx * off, 1.02 - 0.12 * rush, at.z - fz * back + rz * off);\n    camera.lookAt(at.x + fx * 7, 0.98, at.z + fz * 7);\n    camera.rotateZ(-me.lean * 0.26);",
"camera.position.set(at.x - fx * back + rx * off, 1.72 - 0.12 * rush, at.z - fz * back + rz * off);\n    camera.lookAt(at.x + fx * 9, 1.0, at.z + fz * 9);\n    camera.rotateZ(-me.lean * 0.17);\n    calm = 0.5; blur *= 0.42;")
R("(portrait ? 66 : 52) + 28 * rush","(portrait ? 70 : 54) + 17 * rush")
R("game.camYaw += diff * (1 - Math.exp(-4 * dt));","game.camYaw += diff * (1 - Math.exp(-(race.crash > 0 ? 1.5 : 7) * dt));")
R("    r.speed += clamp((target - r.speed) * 2.5, -16, 13) * dt;","    const park = race.state === 'done' && r.dist > RACE_END + 62 + 9 * rivals.indexOf(r);\n    r.speed += clamp(((race.state === 'grid' || park ? 0 : target) - r.speed) * 2.5, park ? -40 : -16, race.state === 'race' && race.t < 4 ? 11 : 13) * dt;")
open('/home/claude/aisignaldaily.github.io/builds/moto-race/index.html','w').write(s)
# ===== version 2: fighting, crashes between bikes, traffic, realistic bike =====
s=open('/home/claude/aisignaldaily.github.io/builds/moto-race/index.html').read()
R("// ---------- film cameras ----------",open('/home/claude/fightb/g2/combat.js').read()+"\n// ---------- film cameras ----------")
R("function update(dt) {\n","function update(dt) {\n  if (slowmo.left > 0) { slowmo.left -= dt; dt *= 0.3; }\n")
R("    const before = r.speed, p = r.plan,","    if (r.down > 0) { const was = r.speed; r.speed *= Math.exp(-1.15 * dt); advance(r, r.here.curve * r.speed, was, dt); continue; }\n    const before = r.speed, p = r.plan,")
R("  // race position; half a metre","  traffic(dt);\n  fights(dt);\n\n  // race position; half a metre")
R("r.aim += (clamp(goal, -4.9, 4.9) - r.aim) * (1 - Math.exp(-2.2 * dt));","const around = race.state === 'race' ? dodge(r) : 0;\n  r.aim += (clamp(goal + around, -4.9, 4.9) - r.aim) * (1 - Math.exp(-(around ? 5 : 2.2) * dt));")
R("const wanted = clamp((r.aim - r.x) * 0.045, -0.085, 0.085);","const wanted = clamp((r.aim - r.x) * 0.045, around ? -0.15 : -0.085, around ? 0.15 : 0.085);")
R("r.bike.rotation.set(0, r.yaw, -r.lean);","r.bike.rotation.set(0, r.yaw, -r.lean - (r.wob || 0));")
R("r.poseRider(clamp(r.lean / 0.8, -1, 1), r.rise);","r.poseRider(clamp(r.lean / 0.8, -1, 1), r.rise, r);")
# rider on his own group, hands and feet can move
i=s.index("// ----- rider: "); j=s.index("bike.traverse(o => { if (o.material === SCREEN)")
q=s[i:j]
q=q.replace("const HIP = V(0, 0.95, 0.42);","const rider = new THREE.Group();\nbike.add(rider);\nconst HIP = V(0, 0.95, 0.42);").replace("bike.add(upper);","rider.add(upper);").replace("limb(bike,","limb(rider,").replace("rod(bike,","rod(rider,")
q=q.replace("function poseRider(lean, rise) {","function poseRider(lean, rise, r) {\n  const act = r && r.act, limp = r && r.fall ? Math.min(1, r.fall.t * 5) : 0;\n  const reach = act ? Math.sin(Math.PI * clamp(act.t < act.windup ? act.t / act.windup * 0.5 : 0.5 + (act.t - act.windup) / 0.34 * 0.5, 0, 1)) : 0;")
q=q.replace("upper.updateMatrix();","if (act) { upper.rotation.z += -act.side * reach * (act.kind === 'kick' ? -0.30 : 0.22); upper.rotation.y += -act.side * reach * 0.25; }\n  if (limp) upper.rotation.x += limp * 0.7;\n  upper.updateMatrix();")
q=q.replace("const wrist = V(a.s * 0.29, 0.885, -0.375);\n    const elbow = mid(shoulder, wrist, 0.45).add(V(a.s * (0.085 + inside * 0.04), -0.055 + rise * 0.03, 0.075));",
"""const wrist = V(a.s * 0.29, 0.885, -0.375);
    const elbow = mid(shoulder, wrist, 0.45).add(V(a.s * (0.085 + inside * 0.04), -0.055 + rise * 0.03, 0.075));
    if (act && act.kind === 'punch' && a.s === act.side) { wrist.lerp(V(a.s * 1.02, 1.22, -0.22), reach); elbow.lerp(V(a.s * 0.60, 1.22, -0.08), reach); }
    if (limp) { wrist.lerp(V(a.s * 0.72, 1.35 + a.s * 0.12, -0.35), limp); elbow.lerp(V(a.s * 0.48, 1.25, -0.2), limp); }
    pose(a.hand, wrist.clone().add(V(-a.s * 0.035, -0.006, -0.02)), wrist.clone().add(V(a.s * 0.045, -0.014, -0.006)));""")
q=q.replace("const ankle = V(l.s * 0.215, 0.455, 0.41);","""const ankle = V(l.s * 0.215, 0.455, 0.41);
    const toe = V(l.s * 0.225, 0.40, 0.20);
    if (act && act.kind === 'kick' && l.s === act.side) { knee.lerp(V(l.s * 0.58, 0.93, 0.10), reach); ankle.lerp(V(l.s * 1.06, 0.88, 0.12), reach); toe.lerp(V(l.s * 1.13, 1.06, 0.02), reach); }
    if (limp) { knee.lerp(V(l.s * 0.34, 0.72, 0.12), limp); ankle.lerp(V(l.s * 0.42, 0.42 + l.s * 0.14, 0.35), limp); toe.lerp(V(l.s * 0.46, 0.30 + l.s * 0.14, 0.24), limp); }
    pose(l.foot, ankle.clone().add(V(0, -0.04, 0.01)), toe);""")
assert q.count('reach')>5 and 'a.hand, wrist' in q and 'l.foot, ankle' in q
s=s[:i]+q+s[j:]
R("joinBike([bike, front,","const mesh = joinBike([bike, front,")
R("[a.top, a.cuff, a.low, a.glove, a.elbow])","[a.top, a.cuff, a.low, a.glove, a.elbow, a.hand])"); R("[l.thigh, l.stripe, l.shin, l.boot, l.puck])","[l.thigh, l.stripe, l.shin, l.boot, l.puck, l.foot])")
R("  mesh.castShadow = mesh.receiveShadow = true;\n  scene.add(mesh);\n","  mesh.castShadow = mesh.receiveShadow = true;\n  scene.add(mesh);\n  return mesh;\n")
R("return { bike, front, rearWheel,","return { mesh, rider, bike, front, rearWheel,")
open('/home/claude/aisignaldaily.github.io/builds/moto-race/index.html','w').write(s)

# crash camera, real textures
s=open('/home/claude/aisignaldaily.github.io/builds/moto-race/index.html').read()
R("const back = 4.7 - 0.7 * rush,","game.pull = (game.pull || 0) + ((race.crash > 0 ? 1 : 0) - (game.pull || 0)) * (1 - Math.exp(-3 * dt));\n    const back = 4.7 - 0.7 * rush + 2.6 * game.pull,")
R("1.72 - 0.12 * rush, at.z","1.72 - 0.12 * rush + 1.1 * game.pull, at.z")
R("function earthy(material, scale, tint, bump) {","""// real photos of asphalt and rock (Poly Haven, CC0), used as brightness and relief
const photo = file => { const t = new THREE.TextureLoader().load('./tex/' + file); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 4; return t; };
const PHOTO = { road: photo('road.jpg'), roadN: photo('road_n.jpg'), rock: photo('rock.jpg') };
function photoreal(material, kind) {
  const before = material.onBeforeCompile;
  material.onBeforeCompile = (sh, r) => {
    before(sh, r);
    sh.uniforms.tPhoto = { value: kind === 'road' ? PHOTO.road : PHOTO.rock }; sh.uniforms.tRelief = { value: PHOTO.roadN };
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\\nuniform sampler2D tPhoto, tRelief;');
    sh.fragmentShader = kind === 'road'
      ? sh.fragmentShader.replace('#include <roughnessmap_fragment>', `{ float a = texture2D(tPhoto, vWp.xz * 0.31).r, b = texture2D(tPhoto, vWp.xz * 0.043 + 0.3).r; diffuseColor.rgb *= 0.30 + 0.95 * a + 0.75 * b; }
          #include <roughnessmap_fragment>
          roughnessFactor = clamp(roughnessFactor + 0.12, 0.0, 1.0);`).replace('#include <lights_physical_fragment>', `{ vec3 q = texture2D(tRelief, vWp.xz * 0.31).xyz * 2.0 - 1.0; float k = 0.9 / (1.0 + length(vWp - cameraPosition) * 0.06); normal = normalize(normal + (viewMatrix * vec4(q.x * k, 0.0, -q.y * k, 0.0)).xyz); }
          #include <lights_physical_fragment>`)
      : sh.fragmentShader.replace('#include <lights_lambert_fragment>', `{ vec3 g = abs(normalize(cross(dFdx(vWp), dFdy(vWp)))); vec2 uv = g.x > g.z ? vWp.zy : vWp.xy; float steep = 1.0 - smoothstep(0.45, 0.8, g.y);
          float a = texture2D(tPhoto, uv * 0.11).r * 0.65 + texture2D(tPhoto, uv * 0.029 + 0.4).r * 0.5; diffuseColor.rgb *= mix(1.0, 0.18 + 1.75 * a, steep); }
          #include <lights_lambert_fragment>`);
  };
  const key = material.customProgramCacheKey; material.customProgramCacheKey = () => key.call(material) + kind;
  return material;
}
function earthy(material, scale, tint, bump) {""")
R("const LAND = earthy(new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide }), 'vec3(0.55, 1.5, 0.55)', 0.55, 0.55);","const LAND = photoreal(earthy(new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide }), 'vec3(0.55, 1.5, 0.55)', 0.40, 0.45), 'rock');")
R("  earthy(new THREE.MeshStandardMaterial({ color: 0x4b484c, roughness: 0.6, metalness: 0, side: THREE.DoubleSide }), 'vec3(4.0)', 0.28, 0.10));","  photoreal(earthy(new THREE.MeshStandardMaterial({ color: 0x4b484c, roughness: 0.6, metalness: 0, side: THREE.DoubleSide }), 'vec3(4.0)', 0.14, 0.04), 'road'));")
open('/home/claude/aisignaldaily.github.io/builds/moto-race/index.html','w').write(s)

# ===== the realistic bike body (3D model made with Higgsfield) =====
s=open('/home/claude/aisignaldaily.github.io/builds/moto-race/index.html').read()
R("import { mergeGeometries }","import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';\nimport { mergeGeometries }")
R("function buildBike(look) {","""// the body is one 3D model shared by all six bikes; every rider gets his own paint. Without it the code-made bike is used.
const REAL = await Promise.race([
  new GLTFLoader().loadAsync('./tex/bike.glb').then(g => { let m; g.scene.updateMatrixWorld(true); g.scene.traverse(o => { if (o.isMesh) m = o; }); return m; }).catch(() => null),
  new Promise(done => setTimeout(() => done(null), 25000))
]);
function realBody(look) {
  const m = new THREE.Mesh(REAL.geometry, REAL.material.clone()), S = 2.07;
  m.matrixAutoUpdate = false;
  m.matrix.makeScale(S, S, S).setPosition(0, 0.272 * S, 0).multiply(REAL.matrixWorld);
  m.castShadow = m.receiveShadow = true;
  const paint = { value: new THREE.Color(look.paint) }, second = { value: new THREE.Color(look.second) };
  m.material.envMapIntensity = 1.15;
  m.material.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, { uPaint: paint, uSecond: second, uWet: WETNESS });
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\\nuniform vec3 uPaint, uSecond; uniform float uWet; float isPaint = 0.0;')
      .replace('#include <map_fragment>', `#include <map_fragment>
        { vec3 c = diffuseColor.rgb; float top = max(c.r, max(c.g, c.b)), low = min(c.r, min(c.g, c.b));
          float red = smoothstep(0.35, 0.62, (c.r - max(c.g, c.b)) / max(top, 0.001)) * smoothstep(0.03, 0.10, c.r), white = smoothstep(0.42, 0.62, low);
          c = mix(c, uPaint * clamp(c.r * 1.9, 0.25, 1.35), red); c = mix(c, uSecond * clamp(top * 1.15, 0.0, 1.2), white * 0.9);
          diffuseColor.rgb = c; isPaint = max(red, white); }`)
      .replace('#include <roughnessmap_fragment>', `#include <roughnessmap_fragment>
        roughnessFactor = mix(roughnessFactor * (1.0 - 0.3 * uWet), 0.17, isPaint);`)
      .replace('#include <metalnessmap_fragment>', `#include <metalnessmap_fragment>
        metalnessFactor = mix(metalnessFactor, 0.12, isPaint);`);
  };
  m.material.customProgramCacheKey = () => 'real-bike';
  return m;
}
function buildBike(look) {""")
i=s.index("const rearWheel = wheel(bike"); j=s.index("// ----- rider: ")
q=s[i:j]
q=q.replace("wheel(bike,","WHEEL_B(").replace("bike.add(front)","ADD_FRONT").replace("wheel(front,","WHEEL_F(")
q=q.replace("(bike,","(body,").replace("bike.add(can)","body.add(can)").replace("(front,","(fork,")
q=q.replace("WHEEL_B(","wheel(bike,").replace("ADD_FRONT","bike.add(front);\nconst fork = REAL ? new THREE.Group() : front").replace("WHEEL_F(","wheel(front,")
q="const body = REAL ? new THREE.Group() : bike;               // parts the model already has are built but not shown\n"+q
q+="""if (REAL) {
  for (const s of [-1, 1]) {
    const l = add(bike, new THREE.SphereGeometry(1, 16, 10), TAIL_LIGHT, s * 0.035, 0.955, 0.845); l.scale.set(0.040, 0.012, 0.014);
    const h = add(bike, new THREE.SphereGeometry(1, 16, 10), HEAD_LIGHT, s * 0.060, 0.80, -0.775); h.scale.set(0.030, 0.022, 0.02);
  }
}
"""
s=s[:i]+q+s[j:]
R("const mesh = joinBike([bike, front,","const real = REAL ? realBody(look) : null;\nif (real) rider.position.set(0, -0.045, -0.045);\nconst mesh = joinBike([bike, front,")
R("poseRider(0, 0);\nconst pipe","poseRider(0, 0);\nif (real) bike.add(real);\nconst pipe")
R("applyQuaternion(pipe.quaternion));\nbike.add(pipe);","applyQuaternion(pipe.quaternion));\nif (REAL) pipe.position.set(0.215, 0.40, 0.53);\nbike.add(pipe);")
R("return { mesh, rider,","return { mesh, real, seat: rider.position.clone(), rider,")
R("r.rider.position.set(0, 0, 0); r.rider.rotation.set(0, 0, 0);","r.rider.position.copy(r.seat); r.rider.rotation.set(0, 0, 0);")
R("  for (const r of rivals) r.mesh.visible = r.safe <= 0 || Math.floor(r.safe * 9) % 2 === 0;","  for (const r of rivals) r.mesh.visible = r.safe <= 0 || Math.floor(r.safe * 9) % 2 === 0;\n  for (const r of racers) if (r.real) r.real.visible = r.mesh.visible;")
open('/home/claude/aisignaldaily.github.io/builds/moto-race/index.html','w').write(s)
