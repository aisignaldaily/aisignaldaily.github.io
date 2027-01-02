exec(open('/home/claude/g3/p1.py').read().split("open('/home/claude/g3/p1.html'")[0])
# ===== the human rider =====
R("function buildBike(look) {",open('/home/claude/g3/human.js').read()+"\nfunction buildBike(look) {")
R("// lean: -1 (left) .. 1 (right); rise","""const human = HUMAN ? makeHuman(look, rider) : null, hands = [V(-0.29, 0.885, -0.375), V(0.29, 0.885, -0.375)];
if (human) {                                               // the simple tube body stays only as a fallback
  for (const c of [...chest.children]) if (c !== head) chest.remove(c);
  for (const a of arms) for (const k of ['top', 'cuff', 'low', 'glove', 'elbow', 'hand']) rider.remove(a[k]);
  for (const l of legs) for (const k of ['thigh', 'stripe', 'shin', 'boot', 'foot']) rider.remove(l[k]);
}
const acrossX = new THREE.Vector3(1, 0, 0);
function poseHuman(place, lean, rise, r, act, reach, limp) {
  const at = human.at, t = r ? game.time + (r.lane || 0) * 3 : 0, speed = r ? r.speed : 0, L = REST.len;
  const breathe = Math.sin(t * 2.3) * 0.004, buzz = (Math.sin(t * 31) + Math.sin(t * 47.3)) * 0.0012 * clamp(speed / 30, 0, 1);
  const side = new THREE.Vector3(1, 0, 0).transformDirection(upper.matrix), hang = V(lean * 0.05, 0, 0);
  const p0 = place(V(0, 0.985, 0.43)).add(hang), p1 = place(V(0, 1.10 + rise * 0.02, 0.325)).add(hang), p2 = place(V(0, 1.195 + breathe + rise * 0.03, 0.14)), p3 = place(V(0, 1.245 + breathe + buzz, -0.075)), p4 = place(V(0, 1.30, -0.235));
  const spine = (b, a, c) => boneFrame(a, c.clone().sub(a), side, a.distanceTo(c) / L[b], at[b]);
  spine('pelvis', p0, p1); spine('spine', p1, p2); spine('chest', p2, p3); spine('neck', p3, p4);
  for (const s of [-1, 1]) {
    const S = s < 0 ? 'L' : 'R', inside = Math.max(0, s * lean), mine = act && s === act.side;
    const sh = place(V(s * 0.186, 1.185 + breathe, 0.005)).add(mine ? V(s * 0.05 * reach, 0.02 * reach, -0.03 * reach) : V(0, 0, 0));
    const fwd = V(s * -0.06, -0.34, -1).normalize(), lat = V(s, -0.08, 0.16);
    const hold = boneFrame(V(0, 0, 0), fwd, lat); let wr = V(s * 0.303, 0.868, -0.400).sub(REST.grip[S].clone().applyMatrix4(hold));
    let free = 0; const target = V(0, 0, 0);
    if (mine && act.kind === 'punch') { free = reach; target.set(s * 0.86, 1.24, -0.20); }
    if (mine && act.kind === 'chain') { free = Math.min(1, reach * 1.6); const k = clamp(act.t / (act.windup + 0.34), 0, 1), b = -1.9 + 2.9 * smooth(0, 0.85, k); target.set(s * (0.50 + 0.28 * Math.cos(b)), 1.42 - 0.16 * k, -0.05 - 0.42 * Math.sin(b)); }
    if (mine && act.kind === 'grab') { free = Math.min(1, reach * 1.25); target.set(s * 0.70, 0.98, -0.36); }
    if (limp) { free = limp; const w = Math.sin(t * 9 + s * 2) * 0.16; target.set(s * 0.62, 1.34 + s * 0.14 + w, -0.28 + w); }
    wr.lerp(target, free);
    const el = joint(sh, wr, L['ua' + S], L['la' + S], V(s * (0.62 + inside * 0.25), 0.80 - rise * 0.05 + free * 0.35, 0.20));
    const ua = el.clone().sub(sh), la = wr.clone().sub(el), hinge = ua.clone().cross(la);
    boneFrame(sh, ua, hinge, ua.length() / L['ua' + S], at['ua' + S]); boneFrame(el, la, hinge, la.length() / L['la' + S], at['la' + S]);
    boneFrame(wr, fwd.clone().lerp(la.clone().normalize(), free), lat, 1, at['ha' + S]); hands[s < 0 ? 0 : 1].copy(wr).addScaledVector(la.normalize(), 0.08);
    // legs: knees on the tank, the inside knee opens towards the road, boots on the pegs
    const hp = place(V(s * 0.108, 0.975, 0.415)).add(hang), an = V(s * 0.205, 0.475, 0.455), toe = V(s * 0.225, 0.405, 0.295), kneeTo = V(s * (0.34 + inside * 0.85), 0.86 - inside * 0.12, -0.30 + inside * 0.20);
    if (mine && act.kind === 'kick') { an.lerp(V(s * 0.92, 0.86, 0.16), reach); toe.lerp(V(s * 1.02, 0.99, 0.06), reach); kneeTo.lerp(V(s * 0.6, 1.3, -0.1), reach); }
    if (limp) { const w = Math.sin(t * 8 + s) * 0.12; an.lerp(V(s * 0.38, 0.42 + s * 0.14 + w, 0.55), limp); toe.lerp(V(s * 0.44, 0.34 + s * 0.14 + w, 0.42), limp); }
    const kn = joint(hp, an, L['th' + S], L['sh' + S], kneeTo), th = kn.clone().sub(hp), sn = an.clone().sub(kn), h2 = th.clone().cross(sn); if (h2.x < 0) h2.negate(); h2.lerp(V(1, 0, 0), 0.15);
    boneFrame(hp, th, h2, th.length() / L['th' + S], at['th' + S]); boneFrame(kn, sn, h2, sn.length() / L['sh' + S], at['sh' + S]); boneFrame(an, toe.clone().sub(an), acrossX, 1, at['fo' + S]);
    const l = legs[s < 0 ? 0 : 1], o = V(s, -0.1, -0.35).normalize(); pose(l.puck, kn.clone().addScaledVector(o, 0.060).add(V(0, 0.03, 0)), kn.clone().addScaledVector(o, 0.066).add(V(0, -0.03, 0.01)));
  }
}
// lean: -1 (left) .. 1 (right); rise""")
R("  for (const a of arms) {\n    const inside = Math.max(0, a.s * lean);","""  if (human) {
    const g = r ? r.gaze || 0 : 0;                         // he looks into the bend, and over at whoever is beside him
    head.rotation.set(0.10 - rise * 0.2 + Math.abs(g) * 0.10, -lean * 0.28 - g, lean * 0.38);
    if (limp) head.rotation.set(0.5 * limp, 0.5 * limp, 0.4 * limp);
    poseHuman(place, lean, rise, r, act, reach, limp); return;
  }
  for (const a of arms) {
    const inside = Math.max(0, a.s * lean);""")
R("const mesh = joinBike([bike, front, rearWheel, frontWheel, chest, head,\n  ...arms.flatMap(a => [a.top, a.cuff, a.low, a.glove, a.elbow, a.hand]),\n  ...legs.flatMap(l => [l.thigh, l.stripe, l.shin, l.boot, l.puck, l.foot])], lights);",
"const mesh = joinBike(human ? [bike, front, rearWheel, frontWheel, head, ...legs.map(l => l.puck)] : [bike, front, rearWheel, frontWheel, chest, head,\n  ...arms.flatMap(a => [a.top, a.cuff, a.low, a.glove, a.elbow, a.hand]),\n  ...legs.flatMap(l => [l.thigh, l.stripe, l.shin, l.boot, l.puck, l.foot])], lights);")
R("return { mesh, real, seat","return { mesh, real, human, hands, seat")
R("  for (const r of racers) if (r.real) r.real.visible = r.mesh.visible;","  for (const r of racers) { if (r.real) r.real.visible = r.mesh.visible; if (r.human) r.human.mesh.visible = r.mesh.visible; }")
R("  traffic(dt);\n  fights(dt);","""  traffic(dt);
  fights(dt);
  items(dt);
  for (const r of racers) {                                // where is he looking
    let want = clamp(-r.here.curve * 9, -0.12, 0.12), near = 7;
    for (const o of racers) { const g = o.dist - r.dist, d = Math.hypot(g, o.x - r.x); if (o !== r && isUp(o) && g > -4.5 && g < 3 && d < near && Math.sin(game.time * 0.9 + r.lane * 2) > -0.35) { near = d; want = clamp(Math.sign(o.x - r.x) * (0.75 - g * 0.12), -1.15, 1.15); } }
    r.gaze = (r.gaze || 0) + (want - (r.gaze || 0)) * (1 - Math.exp(-6 * dt));
  }""")
# ===== items =====
R("// ---------- film cameras ----------",open('/home/claude/g3/items.js').read()+"\n// ---------- film cameras ----------")
R("  clearCars(); slowmo.left = 0;","  clearCars(); clearItems(); slowmo.left = 0;")
R("  const t = nearest(me);\n  swing(","  if (me.item && me.item !== 'chain' && useItem(me)) return;\n  const t = nearest(me, me.item === 'chain' ? 4.3 : REACH);\n  swing(")
R("if (along < 2.3 && side < reach","if (along < (reach > 4 ? 5 : 2.3) && side < reach")
R("  r.last = r.act.kind;","  if (r.item === 'chain') { Object.assign(r.act, { kind: 'chain', windup: r === me ? 0.20 : 0.42 }); if (--r.uses <= 0) r.item = null; }\n  r.last = r.act.kind;")
R("if (!o || !isUp(o) || Math.abs(o.dist - r.dist) > 2.8 || Math.abs(o.x - r.x) > REACH + 0.3) return;","const long = r.act.kind === 'chain';\n  if (!o || !isUp(o) || Math.abs(o.dist - r.dist) > (long ? 5.6 : 2.8) || Math.abs(o.x - r.x) > (long ? 4.7 : REACH + 0.3)) return;")
R("  o.hp -= mineHit ? (a.kind === 'kick' ? 0.34 : 0.27) : 0.19;","  o.hp -= long ? (mineHit ? 1.2 : 0.5) : mineHit ? (a.kind === 'kick' ? 0.34 : 0.27) : 0.19;")
R("note(a.kind === 'kick' ? 'KICK!' : 'PUNCH!', 0.45)","note(a.kind === 'kick' ? 'KICK!' : long ? 'CHAIN!' : 'PUNCH!', 0.45)")
R("const top = 45 + 7 * race.draft;","const top = 45 + 7 * race.draft + (me.boost > 0 ? 15 : 0);")
R("15 * (1 - me.speed / top))","(me.boost > 0 ? 30 : 15) * (1 - me.speed / top))")
R("(portrait ? 70 : 54) + 17 * rush;","(portrait ? 70 : 54) + 17 * rush + (game.zip = (game.zip || 0) + ((me.boost > 0 ? 11 : 0) - (game.zip || 0)) * (1 - Math.exp(-5 * dt)));")
R("calm = 0.5; blur *= 0.42;","calm = 0.5; blur *= 0.34 + 0.03 * game.zip;")
R("swish: () =>","grab: () => { beep(660, 0.09, 0.16); setTimeout(() => beep(990, 0.14, 0.16), 70); }, nitro: () => { burst(2.2, 3200, 0.30); burst(0.5, 260, 0.6); }, swish: () =>")
R("  $('hit').className = me.act ? 'on' : foe ? 'near' : '';","  $('hit').className = (me.act && me.act.kind !== 'grab' ? 'on' : foe || me.item ? 'near' : '') + (me.item ? ' item' : ''); const word = me.item ? ITEM_TEXT[me.item] : 'HIT'; if ($('hit').textContent !== word) $('hit').textContent = word;")
R("nearest(me, 3.2)","nearest(me, me.item === 'chain' ? 4.3 : 3.2)")
R("  #hit.on {","  #hit.item { font-size: 21px; background: #3DF5C8; color: #07131a; border-color: #fff; box-shadow: 0 0 0 7px rgba(61, 245, 200, .30); }\n  #hit.on {")
R("Ride beside a rival and tap HIT to knock them off.","Ride beside a rival and tap HIT to knock them off. Ride over a chain, a tire or a nitro bottle to grab it, then tap the same button to use it.")
# ===== film look: one finishing step that behaves like a camera =====
R("composer.addPass(new OutputPass());","""const finish = new ShaderPass({
  uniforms: { tDiffuse: { value: null }, toneMappingExposure: { value: 1 }, uGrade: LOOK.grade, uTime: { value: 0 }, uNight: { value: 0 } },
  vertexShader: `varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
  fragmentShader: `uniform sampler2D tDiffuse; uniform float uGrade, uTime, uNight; varying vec2 vUv;
    #include <tonemapping_pars_fragment>
    void main(){
      vec2 q = vUv - 0.5; float r2 = dot(q, q);
      vec3 c = texture2D(tDiffuse, vUv).rgb;
      c.r = mix(c.r, texture2D(tDiffuse, 0.5 + q * (1.0 + 0.0035 * r2 * 4.0)).r, uGrade); c.b = mix(c.b, texture2D(tDiffuse, 0.5 + q * (1.0 - 0.0035 * r2 * 4.0)).b, uGrade);
      vec3 plain = pow(clamp(c * 0.9, 0.0, 1.0), vec3(0.4545));
      vec3 f = pow(clamp(ACESFilmicToneMapping(c), 0.0, 1.0), vec3(0.4545));
      float l = dot(f, vec3(0.2126, 0.7152, 0.0722));
      f = mix(vec3(l), f, mix(0.90, 0.84, uNight));                                         // a little less colour than a game
      f = mix(f, f * f * (3.0 - 2.0 * f), 0.30);                                            // contrast
      f += mix(vec3(-0.004, 0.006, 0.012), vec3(0.012, 0.004, -0.014), smoothstep(0.1, 0.8, l));   // cool shadows, warm light
      f *= 1.0 - 0.55 * r2;
      float n = fract(sin(dot(gl_FragCoord.xy + fract(uTime) * 91.0, vec2(12.9898, 78.233))) * 43758.5453);
      f += (n - 0.5) * 0.030 * (1.0 - l * 0.6);
      gl_FragColor = vec4(mix(plain, f, uGrade), 1.0);
    }`
});
finish.material.toneMapped = false;
composer.addPass(finish);""")
R("renderer.toneMappingExposure = 1 + 0.12 * smooth(TUNNEL_AT, TUNNEL_AT + 60, me.dist) + 0.45 * glare;","renderer.toneMappingExposure = finish.uniforms.toneMappingExposure.value = 0.80 + 0.25 * smooth(TUNNEL_AT, TUNNEL_AT + 60, me.dist) + 0.35 * glare; finish.uniforms.uTime.value = game.time; finish.uniforms.uNight.value = smooth(TUNNEL_AT, TUNNEL_AT + 30, me.dist);")
R("sum += texture2D(tDiffuse, uv + dir * amount * (float(i) + jitter) / 18.0).rgb;","sum += min(texture2D(tDiffuse, uv + dir * amount * (float(i) + jitter) / 18.0).rgb, vec3(7.0));")
R("new THREE.Vector2(256, 256), 0.38, 0.7, 1.0)","new THREE.Vector2(256, 256), 0.16, 0.6, 1.5)")
R("bloom.strength = night ? 0.52 : 0.38;","bloom.strength = night ? 0.20 : 0.16;")
R("vec3(1.25, 1.16, 0.98), pow(s, 5.0))","vec3(0.86, 0.84, 0.76), pow(s, 5.0))")
R("windMaterial.opacity = (zone === 'city' ? 0.10 : 0.34) * rush;","windMaterial.opacity = (zone === 'city' ? 0.03 : 0.05) * rush;")
R("const a = (k * TRAIL + j) * 2, fade = (1 - j / (TRAIL - 1)) ** 1.5;","const a = (k * TRAIL + j) * 2, fade = 0.16 * (1 - j / (TRAIL - 1)) ** 2.5;")
R("const t = (0.10 + 0.42 * night) * (1 + r.rise);","const t = (0.05 + 0.20 * night) * (1 + r.rise);")
R("r.haloPower = clamp(0.22 + 0.34 * r.heat * flicker + r.pop * 0.6, 0, 1);","r.haloPower = clamp(0.03 + 0.06 * r.heat * flicker + r.pop * 0.45, 0, 1);")
# soft dark patch under every bike, where the sky light cannot reach
R("let nextDust = 0;","""const under = new THREE.InstancedMesh(new THREE.PlaneGeometry(1.5, 2.9).rotateX(-Math.PI / 2), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4,
  vertexShader: 'varying vec2 vQ; void main(){ vQ = uv * 2.0 - 1.0; gl_Position = projectionMatrix * modelViewMatrix * instanceMatrix * vec4(position, 1.0); }',
  fragmentShader: 'varying vec2 vQ; void main(){ float a = exp(-dot(vQ * vec2(3.0, 1.25), vQ * vec2(3.0, 1.25))) * 0.62 + exp(-dot((abs(vQ) - vec2(0.0, 0.50)) * vec2(9.0, 5.0), (abs(vQ) - vec2(0.0, 0.50)) * vec2(9.0, 5.0))) * 0.5; gl_FragColor = vec4(0.0, 0.0, 0.0, min(a, 0.85)); }' }), 6);
under.frustumCulled = false; under.renderOrder = 2; scene.add(under);
let nextDust = 0;""")
R("  dustMaterial.uniforms.uScale.value = window","  racers.forEach((r, k) => { dummy.position.copy(r.bike.position).setY(0.05); dummy.rotation.set(0, r.yaw, 0); dummy.scale.set(1, 1, 1); dummy.updateMatrix(); under.setMatrixAt(k, dummy.matrix); }); under.instanceMatrix.needsUpdate = true;\n  dustMaterial.uniforms.uScale.value = window")
# a start gantry that looks like printed cloth on a truss
R("x.fillStyle = '#3DF5C8'; x.font = '900 104px Arial'","x.fillStyle = '#f2f4f5'; x.font = '900 104px Arial'")
R("const sign = new THREE.Mesh(new THREE.PlaneGeometry(13.6, 1.7), new THREE.MeshBasicMaterial({ map }));","const sign = new THREE.Mesh(new THREE.PlaneGeometry(13.6, 1.7), new THREE.MeshStandardMaterial({ map, roughness: 0.85, emissive: 0xffffff, emissiveMap: map, emissiveIntensity: parent === city ? 0.7 : 0.05 })); sign.castShadow = true;")
R("const steel = new THREE.MeshStandardMaterial({ color: 0x3DF5C8, emissive: 0x3DF5C8, emissiveIntensity: 0.55, roughness: 0.4 });","const steel = new THREE.MeshStandardMaterial({ color: 0x8f959c, metalness: 0.9, roughness: 0.4 });")
R("window.GAME = { hit: hitButton,","window.GAME = { LOOK, PLANTS, sun, hemi, fill, bloom, pickups, grab, loose, useItem, hit: hitButton,")

R("(track.n - i) * track.step < 500","(track.n - i) * track.step < 1150")
exec(open('/home/claude/g3/city.py').read())
R("puck: limb(rider, SUIT_WHITE, 0.040, 0.036, 0.05)","puck: limb(rider, HUMAN ? GLOVE : SUIT_WHITE, 0.033, 0.030, 0.04)")
R("color: 0xc98a1e, roughness: 0.6","color: 0xa8741c, roughness: 0.75"); R("color: 0xc9c6bd, roughness: 0.6","color: 0xb4b1a8, roughness: 0.75")
R("float keep = smoothstep(0.02, 0.16, g * 1.4 + 0.10 - (0.20 - big) * 0.5);","float crack = texture2D(tA, vWp.xz * 0.31).g, chip = vn3(vWp * vec3(7.0, 1.0, 7.0)) * 0.6 + vn3(vWp * vec3(1.3, 1.0, 1.3)) * 0.6; float keep = smoothstep(0.34, 0.62, chip + (crack - 0.12) * 2.4);")
R("diffuseColor.rgb *= mix(1.0, 0.72 + g * 1.5, uPhoto); diffuseColor.a = mix(1.0, 0.45 + 0.5 * keep, uPhoto);","diffuseColor.rgb *= mix(1.0, 0.55 + g * 2.2, uPhoto); diffuseColor.a = mix(1.0, 0.28 + 0.66 * keep, uPhoto);")
R("  camera.position.x += wobble(47, 83, 1)","  if (window.CAM) CAM(camera, at, fx, fz, rx, rz, dt);\n  camera.position.x += wobble(47, 83, 1)")
R("new THREE.BoxGeometry(0.011, 0.011, 1)","new THREE.BoxGeometry(0.006, 0.006, 0.55)")
R("light += vec3(2.4, 0.10, 0.06) * b.w","light += vec3(1.0, 0.045, 0.03) * b.w")
R("const acrossX = new THREE.Vector3(1, 0, 0);","if (human) rod(chest, GLOVE, V(0, 1.345, -0.225), V(0, 1.215, -0.045), 0.066, 0.080);\nconst acrossX = new THREE.Vector3(1, 0, 0);")
R("human ? [bike, front, rearWheel, frontWheel, head,","human ? [bike, front, rearWheel, frontWheel, chest, head,")
R("for (const [geo, mat] of ROCKS) scatter(geo, mat, 30, i => {","for (const [geo, mat] of ROCKS) sow(geo, mat, 22, i => {")
R("window.GAME = { LOOK,","window.GAME = { LOOK, under, dustPoints, streaks,")
R("const HUMAN = await (async () => {","const HUMAN = /nohuman/.test(location.search) ? null : await (async () => {")
R("  sun.castShadow = !!LEVELS[level][1];\n","  sun.castShadow = !!LEVELS[level][1];\n  for (const m of PLANTS) { m.userData.all ??= m.count; m.count = level < 3 ? m.userData.all : Math.ceil(m.userData.all * (level < 4 ? 0.6 : 0.3)); m.castShadow = m.castShadow && level < 3; }\n")
R('  <p class="small">Every line of code by AI (Claude Opus 5.6), using the free Three.js library. Made by AI Signal Daily.</p>','  <p class="small"><a href="./coast-to-neon-game.zip" download>Get the whole game, free</a> (all the code, the prompts and how to put it online)</p>\n  <p class="small">Every line of code by AI (Claude Opus 5.6), using the free Three.js library. Sky, road, rocks and plants: free photos and scans from Poly Haven. Rider shape: MakeHuman. Made by AI Signal Daily.</p>')
R('  <a id="page" href="https://www.instagram','  <a class="get" href="./coast-to-neon-game.zip" download>Get the whole game, free</a>\n  <a id="page" href="https://www.instagram')
R("  #page { pointer-events","  .small a, a.get { pointer-events: auto; color: #3DF5C8; font-weight: 800; } a.get { font-size: 17px; margin-top: 16px; padding: 6px 0; }\n  #page { pointer-events")
R("  if (r.act || !isUp(r)) return;\n  const far","  if (r.act && r.act.kind !== 'grab' || !isUp(r)) return;\n  const far")
open('/home/claude/g3/p2.html','w').write(s)
open('/home/claude/aisignaldaily.github.io/builds/moto-race/index.html','w').write(s)
