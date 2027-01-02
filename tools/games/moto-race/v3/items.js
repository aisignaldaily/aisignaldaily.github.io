// ---------- things to grab: a chain, a loose tyre and a nitro bottle ----------
const STEEL_LINK = new THREE.MeshStandardMaterial({ color: 0xd6dae0, metalness: 0.9, roughness: 0.34 }), RUBBER = new THREE.MeshStandardMaterial({ color: 0x17171a, roughness: 0.82 });
const LINK = new THREE.TorusGeometry(0.046, 0.0125, 8, 16).scale(0.72, 1.25, 1);
const ITEM_MODEL = {
  chain: () => { const parts = []; for (let i = 0; i < 34; i++) { const a = i * 0.42, r = 0.30 - i * 0.0035, m = new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(i % 2 ? 0.5 : 2.0, 0, 0)).premultiply(new THREE.Matrix4().makeRotationZ(a)).setPosition(Math.cos(a) * r, Math.sin(a) * r, (i - 17) * 0.0045); parts.push(LINK.clone().applyMatrix4(m)); } const g = mergeGeometries(parts); const o = new THREE.Group(); o.add(new THREE.Mesh(g, STEEL_LINK)); return o; },
  tyre: () => { const o = new THREE.Group(); o.add(new THREE.Mesh(TYRE_SHAPE, RUBBER)); return o; },
  nitro: () => { const o = new THREE.Group(), pts = [[0, -0.34], [0.10, -0.335], [0.135, -0.30], [0.14, -0.26], [0.14, 0.16], [0.12, 0.235], [0.07, 0.285], [0.045, 0.30], [0.045, 0.34], [0, 0.34]].map(p => new THREE.Vector2(...p));
    const paint = new THREE.MeshPhysicalMaterial({ color: 0x0b4fd0, metalness: 0.5, roughness: 0.28, clearcoat: 1, clearcoatRoughness: 0.08 });
    const c = document.createElement('canvas'); c.width = 512; c.height = 128; const x = c.getContext('2d'); x.fillStyle = '#eef1f4'; x.fillRect(0, 0, 512, 128); x.fillStyle = '#0b2f7c'; x.font = '900 86px Arial'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('NITRO', 128, 68); x.fillText('NITRO', 384, 68);
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
    o.add(new THREE.Mesh(new THREE.LatheGeometry(pts, 32), paint), new THREE.Mesh(new THREE.CylinderGeometry(0.1415, 0.1415, 0.21, 32, 1, true), new THREE.MeshStandardMaterial({ map: t, roughness: 0.45 })));
    const v = new THREE.Mesh(new THREE.CylinderGeometry(0.028, 0.034, 0.10, 12), STEEL_LINK); v.position.y = 0.37; const k = new THREE.Mesh(new THREE.CylinderGeometry(0.055, 0.055, 0.024, 16), new THREE.MeshStandardMaterial({ color: 0xb5121d, roughness: 0.5 })); k.position.y = 0.43; o.add(v, k); return o; }
};
const TYRE_SHAPE = (() => {                                // a real cross-section with tread blocks
  const P = [[0.19, -0.075], [0.215, -0.10], [0.27, -0.108], [0.318, -0.092], [0.338, -0.055], [0.343, 0], [0.338, 0.055], [0.318, 0.092], [0.27, 0.108], [0.215, 0.10], [0.19, 0.075], [0.20, 0.05], [0.26, 0.07], [0.29, 0], [0.26, -0.07], [0.20, -0.05], [0.19, -0.075]].map(p => new THREE.Vector2(...p));
  const g = new THREE.LatheGeometry(P, 96), p = g.attributes.position;
  for (let i = 0; i < p.count; i++) { const row = i % P.length, seg = Math.floor(i / P.length); if (row >= 3 && row <= 7 && (seg + (row > 5 ? 1 : 0)) % 4 === 0) { p.setX(i, p.getX(i) * 0.962); p.setZ(i, p.getZ(i) * 0.962); } }
  g.computeVertexNormals(); return g.rotateZ(Math.PI / 2);
})();
const ringMaterial = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { uTime: TIME }, vertexShader: 'varying vec2 vUv; void main(){ vUv = uv * 2.0 - 1.0; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
  fragmentShader: 'uniform float uTime; varying vec2 vUv; void main(){ float r = length(vUv), w = 0.72 + 0.05 * sin(uTime * 4.0); float a = exp(-pow((r - w) / 0.045, 2.0)) + 0.30 * (1.0 - smoothstep(0.0, 0.8, r)); gl_FragColor = vec4(vec3(0.24, 0.96, 0.78) * a * 0.9, 1.0); }' });
const KINDS = ['chain', 'nitro', 'tyre'], ITEM_TEXT = { chain: 'CHAIN', nitro: 'NITRO', tyre: 'THROW' };
const pickups = [];
for (let d = START + 120, i = 0; d < RACE_END - 120; d += 92 + (i % 3) * 26, i++) {
  const kind = KINDS[[0, 1, 2, 0, 2, 1, 0][i % 7]], g = new THREE.Group(), model = ITEM_MODEL[kind](), ring = new THREE.Mesh(new THREE.PlaneGeometry(1.9, 1.9).rotateX(-Math.PI / 2), ringMaterial);
  ring.position.y = 0.06; model.position.y = 0.72; model.scale.setScalar(kind === 'nitro' ? 1.25 : kind === 'chain' ? 2.0 : 1.35); model.traverse(o => { o.castShadow = true; });
  ring.layers.set(RAIN_LAYER); g.add(model, ring); g.visible = false; scene.add(g);
  const x = [-2.6, 2.7, 0.2, -1.2, 3.2, 1.4, -3.4][i % 7], h = sampleTrack(d, point());
  g.position.copy(h.pos).addScaledVector(h.right, x).setY(0.02);
  pickups.push({ kind, d, x, g, model, taken: 0 });
}
const loose = Array.from({ length: 3 }, () => { const g = ITEM_MODEL.tyre(); g.visible = false; g.children[0].castShadow = true; scene.add(g); return { g, t: 0, d: 0, x: 0, vx: 0, v: 0, y: 0, vy: 0, roll: 0, by: null, here: point() }; });
const chainMesh = new THREE.InstancedMesh(LINK, STEEL_LINK, 20 * 6); chainMesh.frustumCulled = false; chainMesh.castShadow = true; scene.add(chainMesh);
for (const r of racers) Object.assign(r, { item: null, uses: 0, boost: 0, whip: 0 });
function clearItems() { for (const p of pickups) p.taken = 0; for (const t of loose) { t.t = 0; t.g.visible = false; } for (const r of racers) Object.assign(r, { item: null, uses: 0, boost: 0 }); }
function grab(r, kind) { r.item = kind; r.uses = kind === 'chain' ? 2 : 1; if (r === me) { sound.grab(); note(kind === 'chain' ? 'CHAIN!' : kind === 'nitro' ? 'NITRO!' : 'TIRE!', 0.9); } }
function useItem(r) {
  const k = r.item;
  if (k === 'nitro') { r.boost = 2.6; r.item = null; r.pop = 1; if (r === me) { sound.nitro(); game.jolt = Math.max(game.jolt, 0.6); } return true; }
  if (k === 'tyre') {
    const t = loose.find(t => t.t <= 0) || loose[0];
    Object.assign(t, { t: 3.2, d: r.dist + 1.6, x: r.x, v: r.speed + 21, y: 0.9, vy: 1.2, by: r, vx: 0 });
    const aim = racers.filter(o => o !== r && isUp(o) && o.dist > r.dist + 1 && o.dist < r.dist + 70).sort((a, b) => a.dist - b.dist)[0];
    if (aim) t.vx = clamp((aim.x - t.x) / Math.max(0.25, (aim.dist - t.d) / Math.max(6, t.v - aim.speed)), -5, 5);
    t.g.visible = true; r.item = null; r.act = { t: 0, side: 1, target: null, kind: 'punch', landed: true, windup: 0.08 };
    if (r === me) { sound.swish(); sound.bump(); }
    return true;
  }
  return false;                                            // the chain is swung like a punch, see swing()
}
const linkAt = new THREE.Vector3(), linkDir = new THREE.Vector3(), linkM = new THREE.Matrix4(), linkQ = new THREE.Quaternion(), handAt = new THREE.Vector3();
function drawChains(dt) {
  let n = 0;
  racers.forEach(r => {
    const swinging = r.act && r.act.kind === 'chain';
    if (!(r.item === 'chain' || swinging) || !isUp(r) || Math.abs(r.dist - me.dist) > 80) return;
    const s = swinging ? r.act.side : 1;
    r.rider.updateWorldMatrix(true, false);
    handAt.copy(r.hands[s < 0 ? 0 : 1]).applyMatrix4(r.rider.matrixWorld);
    const f = forwardOf(r.yaw, new THREE.Vector3()), q = rightOf(r.yaw, new THREE.Vector3());
    const k = swinging ? clamp(r.act.t / (r.act.windup + 0.34), 0, 1) : 0, a = swinging ? -2.5 + 3.9 * smooth(0.0, 0.85, k) : 0, full = swinging ? Math.sin(Math.PI * clamp(k * 1.1, 0, 1)) : 0;
    linkAt.copy(handAt);
    for (let i = 0; i < 20; i++) {
      const u = i / 19;
      if (swinging) {                                      // the tip lags behind the hand, then cracks forward
        const b = a - (1 - k) * u * 1.3;
        linkDir.copy(q).multiplyScalar(s * Math.cos(b * 0.6)).addScaledVector(f, Math.sin(b) * 0.9); linkDir.y = 0.10 - 0.55 * u * (1 - full);
      } else { const sw = Math.sin(game.time * 7 + i * 0.35 + r.lane) * 0.12; linkDir.copy(f).multiplyScalar(-0.25 - u * clamp(r.speed / 34, 0, 1.5)).addScaledVector(q, 0.10 + sw); linkDir.y = -1; }
      linkDir.normalize();
      const step = swinging ? 0.098 : 0.040;               // idle: doubled up in the fist
      linkAt.addScaledVector(linkDir, step);
      if (linkAt.y < 0.05) linkAt.y = 0.05;
      linkQ.setFromUnitVectors(UP, linkDir).multiply(new THREE.Quaternion().setFromAxisAngle(UP, i % 2 ? Math.PI / 2 : 0));
      chainMesh.setMatrixAt(n++, linkM.compose(linkAt, linkQ, dummy.scale.setScalar(1)));
    }
  });
  chainMesh.count = n; chainMesh.instanceMatrix.needsUpdate = true;
}
function items(dt) {
  const on = race.state === 'race' || race.state === 'grid';
  for (const p of pickups) {
    if (p.taken > 0) p.taken = Math.max(0, p.taken - dt);
    const gap = p.d - me.dist; p.g.visible = on && !p.taken && gap > -12 && gap < 190;
    if (!p.g.visible) continue;
    p.model.rotation.y = game.time * 1.9 + p.d; p.model.position.y = 0.74 + 0.07 * Math.sin(game.time * 2.6 + p.d);
    for (const r of racers) { const to = p.d - r.dist, side = p.x - r.x; if (!p.taken && !r.item && !r.act && isUp(r) && to > 0.5 && to < 6.5 && Math.abs(side) < 1.25 && (r === me || p.kind === 'chain')) r.act = { t: 0, side: Math.sign(side) || 1, target: null, kind: 'grab', landed: true, windup: 0.17 }; }   // he reaches out for it
    for (const r of racers) if (!p.taken && !r.item && isUp(r) && Math.abs(r.dist - p.d) < 1.5 && Math.abs(r.x - p.x) < 1.25) { if (r !== me && (p.kind !== 'chain' || hash(p.d, r.lane) > 0.5)) continue; p.taken = 30; grab(r, p.kind); }
  }
  for (const r of racers) {
    r.boost = Math.max(0, r.boost - dt);
    if (r.boost > 0) { r.heat = 1; r.pop = Math.max(r.pop, 0.55 + 0.3 * Math.sin(game.time * 60)); }
  }
  for (const t of loose) {
    if (t.t <= 0) continue;
    t.t -= dt; t.d += t.v * dt; t.x += t.vx * dt; t.vy -= 12 * dt; t.y += t.vy * dt; t.v *= Math.exp(-0.10 * dt);
    if (t.y < 0.36) { t.y = 0.36; t.vy = Math.abs(t.vy) > 1.2 ? Math.abs(t.vy) * 0.5 : hash(t.d, 3) > 0.9 ? 1.5 : 0; }
    if (Math.abs(t.x) > ROAD_HALF + 0.6) t.vx *= -0.7;
    const h = sampleTrack(t.d, t.here); t.roll -= t.v / 0.36 * dt;
    t.g.position.copy(h.pos).addScaledVector(h.right, t.x).setY(t.y); t.g.rotation.set(t.roll, Math.atan2(-h.tan.x, -h.tan.z), 0, 'YXZ');
    for (const o of racers) if (o !== t.by && isUp(o) && o.safe <= 0 && Math.abs(o.dist - t.d) < 1.5 && Math.abs(o.x - t.x) < 0.95) {
      impact.copy(o.bike.position).setY(0.5); for (let i = 0; i < 24; i++) spark(impact, o, i % 2 ? 1 : -1);
      knock(o, t.by, Math.sign(o.x - t.x) || 1); t.vy = 5.5; t.y += 0.3; t.v *= 0.7; t.by = o; if (t.t > 0) sound.hit('kick');
    }
    for (const c of cars) if (c.g.visible && Math.abs(c.dist - t.d) < 2.4 && Math.abs(c.x - t.x) < 1.2) { t.vy = 6.5; t.v *= 0.55; t.vx = (Math.random() - 0.5) * 6; t.d = c.dist - 2.5 * Math.sign(t.v); sound.bump(); }
    if (t.t <= 0 || t.d < me.dist - 25) { t.t = 0; t.g.visible = false; }
  }
  drawChains(dt);
}
