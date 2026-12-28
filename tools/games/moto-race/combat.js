// ---------- fighting: punch and kick, health, knock-offs ----------
const REACH = 2.7;
for (const r of racers) Object.assign(r, { hp: 1, vx: 0, wob: 0, hurt: 0, down: 0, safe: 0, act: null, wait: 1.5 + racers.indexOf(r) * 0.4, fall: null });
const slowmo = { left: 0 };
const isUp = r => r.down <= 0 && !(r === me && race.crash > 0);
function nearest(r, reach = REACH) {
  let best = null, d = 9;
  for (const o of racers) {
    if (o === r || !isUp(o) || o.safe > 0) continue;
    const along = Math.abs(o.dist - r.dist), side = Math.abs(o.x - r.x);
    if (along < 2.3 && side < reach && along * 0.6 + side < d) { best = o; d = along * 0.6 + side; }
  }
  return best;
}
// kind: 'punch' or 'kick'. The blow lands a moment after it starts, if the other rider is still there.
function swing(r, target, side) {
  if (r.act || !isUp(r)) return;
  const far = target ? Math.abs(target.x - r.x) > 1.15 : true;
  r.act = { t: 0, side, target, kind: far || (r.last === 'punch') ? 'kick' : 'punch', landed: false, windup: r === me ? 0.10 : 0.34 };
  r.last = r.act.kind;
  if (r === me) sound.swish();
}
function hitButton() {
  if (race.state !== 'race' || !isUp(me)) return;
  const t = nearest(me);
  swing(me, t, t ? Math.sign(t.x - me.x) || 1 : (touchSteer || (keys.ArrowLeft ? -1 : 1)));
}
function land(r) {
  const o = r.act.target, a = r.act;
  if (!o || !isUp(o) || Math.abs(o.dist - r.dist) > 2.8 || Math.abs(o.x - r.x) > REACH + 0.3) return;
  const side = Math.sign(o.x - r.x) || 1, mineHit = r === me;
  o.hp -= mineHit ? (a.kind === 'kick' ? 0.34 : 0.27) : 0.19;
  o.vx += side * (a.kind === 'kick' ? 6.0 : 3.0);
  r.vx -= side * 0.8;
  o.wob = side * 0.55; o.hurt = 0.5;
  o.speed *= 0.95;
  impact.copy(o.bike.position).setY(1.0).addScaledVector(rightOf(o.yaw, tmpB), -side * 0.35);
  for (let i = 0; i < 16; i++) spark(impact, o, -side);
  if (mineHit || o === me) { game.jolt = Math.max(game.jolt, o === me ? 1.1 : 0.7); sound.hit(a.kind); }
  if (o.hp <= 0) knock(o, r, side);
  else if (mineHit) note(a.kind === 'kick' ? 'KICK!' : 'PUNCH!', 0.45);
}
const impact = new THREE.Vector3();
function throwRider(r, side) {                             // the rider leaves the bike and tumbles down the road
  r.fall = { t: 0, side, p: r.bike.position.clone().setY(0.35), v: forwardOf(r.yaw, new THREE.Vector3()).multiplyScalar(r.speed * 0.72).addScaledVector(rightOf(r.yaw, tmpB), side * 2.6).setY(4.0), spin: 0, yaw: r.yaw };
  scene.add(r.rider);
}
function knock(o, by, side) {
  if (o === me) { crash(side, 'KNOCKED OFF!'); return; }
  o.hp = 0; o.down = 3.2; o.act = null; throwRider(o, side);
  if (by === me) { race.kos++; slowmo.left = 0.75; note(race.kos > 1 ? `${race.kos} RIDERS DOWN!` : 'KNOCKED OFF!', 1.3); }
  if (Math.abs(o.dist - me.dist) < 60) sound.crash();
}
function flyRider(r, dt) {
  const f = r.fall;
  if (!f) return;
  f.t += dt; f.v.y -= 11 * dt; f.p.addScaledVector(f.v, dt);
  const floor = -0.42;
  if (f.p.y < floor) { f.p.y = floor; f.v.y = Math.abs(f.v.y) * 0.32; f.v.x *= 0.93; f.v.z *= 0.93; }
  const flat = Math.hypot(f.v.x, f.v.z), drag = Math.exp(-(f.p.y < floor + 0.05 ? 1.7 : 0.2) * dt);
  f.v.x *= drag; f.v.z *= drag;
  f.spin += flat * 0.42 * dt;
  r.rider.position.copy(f.p);
  r.rider.rotation.set(-f.spin * 1.6, f.yaw + f.side * f.spin * 0.5, f.side * (0.5 + f.spin * 0.8), 'YXZ');
  // turn around the hips, not the wheels
  tmpA.set(0, 0.95, 0.3).applyEuler(r.rider.rotation); r.rider.position.sub(tmpA); r.rider.position.y += 1.05;
}
function getUp(r) { if (r.fall) { r.fall = null; r.bike.add(r.rider); r.rider.position.set(0, 0, 0); r.rider.rotation.set(0, 0, 0); } }
function lieDown(r, k) {                                   // the bike slides on its side
  const down = smooth(0, 0.3, k), s = r.fall ? r.fall.side : 1;
  r.bike.rotation.set(0, r.yaw + s * 5.5 * (1 - Math.exp(-1.3 * k)), -s * 1.42 * down);
  r.bike.position.y = 0.30 * down + 0.45 * Math.max(0, Math.sin(k * 8)) * Math.exp(-3 * k);
  if (k < 1.3 && r.speed > 3) for (let i = 0; i < 6; i++) { contact.copy(r.bike.position).setY(0.06); spark(contact, r, Math.random() < 0.5 ? -1 : 1); }
}
function fights(dt) {
  for (const r of racers) {
    r.safe = Math.max(0, r.safe - dt); r.hurt = Math.max(0, r.hurt - dt);
    r.wob *= Math.exp(-5 * dt); r.vx *= Math.exp(-4.5 * dt);
    if (isUp(r)) { r.x += r.vx * dt; if (race.state === 'race') r.hp = Math.min(1, r.hp + 0.022 * dt); }
    if (r.act) {
      r.act.t += dt;
      if (!r.act.landed && r.act.t > r.act.windup) { r.act.landed = true; land(r); }
      if (r.act && r.act.t > r.act.windup + 0.34) r.act = null;
    }
    // rivals fight back when somebody rides beside them
    if (r !== me && race.state === 'race' && isUp(r)) {
      r.wait -= dt;
      if (r.wait <= 0) {
        const t = nearest(r, 2.4), meleeOk = t && (t !== me || race.t > 9);
        if (meleeOk && Math.random() < (t === me ? 0.75 : 0.12)) swing(r, t, Math.sign(t.x - r.x) || 1);
        r.wait = t ? 1.1 + Math.random() * 1.3 : 0.4;
      }
      // a rival who is pushed into the barrier hard goes down too
      if (Math.abs(r.x) > ROAD_HALF + 0.05 && Math.abs(r.vx) > 2.6 && Math.sign(r.vx) === Math.sign(r.x)) knock(r, me, Math.sign(r.x));
    }
    if (r !== me && r.down > 0) {
      r.down -= dt; flyRider(r, dt); lieDown(r, 3.2 - r.down);
      if (r.down <= 0) { getUp(r); r.down = 0; r.hp = 1; r.safe = 2; r.speed = 16; r.heading = 0; r.x = clamp(r.x, -4, 4); r.aim = r.x; r.vx = 0; r.trail.length = 0; }
    }
  }
}
// bikes that touch: a gentle rub is fine, a hard one is a crash
function bikeContact(a, b, along, side) {
  const front = b.dist > a.dist ? b : a, back = front === b ? a : b, closing = back.speed - front.speed;
  const lone = race.safe > 0 && (a === me || b === me);
  if (lone || a.safe > 0 || b.safe > 0) return;
  if (!isUp(front) && isUp(back)) {                        // riding over a fallen bike
    if (Math.abs(side) < 0.75 && Math.abs(along) < 1.4) { if (back === me) crash(Math.sign(me.x - front.x) || 1, 'YOU HIT A BIKE!'); else back.x += (back.x > front.x ? 1 : -1) * 0.12; }
    return;
  }
  if (!isUp(a) || !isUp(b)) return;
  if (Math.abs(side) < 0.62 && Math.abs(along) > 0.9 && closing > 0.6) {
    if (back === me && closing > 5.5) { crash(Math.sign(me.x - front.x) || 1, 'YOU HIT A BIKE!'); front.wob = 0.5; front.speed += 2; return; }
    if (front === me && closing > 8) { knock(back, null, Math.sign(back.x - me.x) || 1); return; }
    back.speed = front.speed - 1; back.wob = 0.25; if (back === me || front === me) { game.jolt = 1; sound.bump(); }
  } else if (Math.abs(side) < 0.95) {
    const rub = Math.abs(Math.sin(a.heading) * a.speed + a.vx - Math.sin(b.heading) * b.speed - b.vx);
    if (rub > 4.2) {                                       // shoulder barge: whoever is slower into it gets the worst of it
      const hitter = Math.abs(Math.sin(a.heading) * a.speed + a.vx) > Math.abs(Math.sin(b.heading) * b.speed + b.vx) ? a : b, other = hitter === a ? b : a, s = Math.sign(other.x - hitter.x) || 1;
      if (other.hurt <= 0) {
        other.hp -= hitter === me ? 0.30 : 0.16; other.vx += s * 4.5; other.wob = s * 0.5; other.hurt = 0.6; hitter.vx -= s * 1.5;
        impact.copy(other.bike.position).setY(0.6); for (let i = 0; i < 14; i++) spark(impact, other, s);
        if (a === me || b === me) { game.jolt = 1.1; sound.bump(); }
        if (other.hp <= 0) knock(other, hitter, s); else if (hitter === me) note('RAMMED!', 0.45);
      }
    }
  }
}

// ---------- traffic ----------
const CARS = 7, PAINTS = [0xc8ccd2, 0x1c2733, 0x7d1420, 0x2a4a72, 0xe8e4da, 0x3b4a3c, 0xb8862b];
const carShape = (() => {                                  // one closed body from cross-sections, plus glass, wheels and lights
  const V2 = (x, y) => new THREE.Vector2(x, y);
  const slab = (pts, w, bevel) => { const g = new THREE.ExtrudeGeometry(new THREE.Shape(pts), { depth: w - bevel * 2, bevelEnabled: true, bevelSize: bevel, bevelThickness: bevel, bevelSegments: 4, curveSegments: 10 }); g.translate(0, 0, -(w - bevel * 2) / 2).rotateY(Math.PI / 2); return g; };
  const curve = pts => new THREE.SplineCurve(pts).getPoints(46);
  const body = slab([...curve([V2(-2.12, 0.42), V2(-2.16, 0.62), V2(-2.0, 0.80), V2(-1.3, 0.88), V2(-0.6, 0.93), V2(0.6, 0.95), V2(1.6, 0.98), V2(2.08, 0.93), V2(2.16, 0.70), V2(2.10, 0.42)]), V2(1.75, 0.27), V2(-1.75, 0.27)], 1.80, 0.10);
  const roof = slab(curve([V2(-0.95, 0.88), V2(-0.45, 1.20), V2(-0.05, 1.38), V2(0.55, 1.41), V2(1.15, 1.33), V2(1.80, 0.95)]), 1.46, 0.13);
  return { body, roof };
})();
const cars = Array.from({ length: CARS }, (_, i) => {
  const g = new THREE.Group(), M = (o) => new THREE.MeshPhysicalMaterial({ clearcoat: 1, clearcoatRoughness: 0.06, metalness: 0.35, roughness: 0.32, ...o });
  const put = (geo, mat, x = 0, y = 0, z = 0) => { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; g.add(m); return m; };
  put(carShape.body, M({ color: PAINTS[i] }));
  put(carShape.roof, new THREE.MeshPhysicalMaterial({ color: 0x0b1016, metalness: 0.6, roughness: 0.08, clearcoat: 1 }));
  const top = put(new THREE.BoxGeometry(1.22, 0.03, 0.95), M({ color: PAINTS[i] }), 0, 1.525, 0.45); top.scale.y = 0.8;
  const tyre = new THREE.CylinderGeometry(0.33, 0.33, 0.24, 26).rotateZ(Math.PI / 2), hub = new THREE.CylinderGeometry(0.21, 0.21, 0.25, 10).rotateZ(Math.PI / 2);
  for (const x of [-0.80, 0.80]) for (const z of [-1.32, 1.34]) { put(tyre, new THREE.MeshStandardMaterial({ color: 0x101012, roughness: 0.9 }), x, 0.33, z); put(hub, new THREE.MeshStandardMaterial({ color: 0xa9adb4, metalness: 1, roughness: 0.3 }), x, 0.33, z); }
  const lamp = (c, k) => new THREE.MeshStandardMaterial({ color: c, emissive: c, emissiveIntensity: k });
  for (const s of [-1, 1]) { put(new THREE.BoxGeometry(0.42, 0.10, 0.06), lamp(0xeaf4ff, 5), s * 0.62, 0.70, -2.20); put(new THREE.BoxGeometry(0.46, 0.09, 0.06), lamp(0xff2015, 3.2), s * 0.60, 0.80, 2.20); }
  put(new THREE.BoxGeometry(0.5, 0.12, 0.03), new THREE.MeshStandardMaterial({ color: 0xd8dade, roughness: 0.6 }), 0, 0.58, 2.24);
  scene.add(g); g.visible = false;
  return { g, dist: -1e6, x: 0, dir: 1, speed: 0, here: point(), hitCool: 0 };
});
let nextCarAt = 0, carTurn = 0;
function clearCars() { nextCarAt = START + 330; carTurn = 0; for (const c of cars) { c.dist = -1e6; c.g.visible = false; } }
function traffic(dt) {
  if (race.state === 'race') while (me.dist + 230 > nextCarAt && nextCarAt < RACE_END - 260) {
    const c = cars[carTurn++ % CARS], oncoming = carTurn % 3 === 0;
    Object.assign(c, { dir: oncoming ? -1 : 1, x: oncoming ? -3.3 : 3.3, dist: nextCarAt + (oncoming ? 90 : 0), speed: oncoming ? 15 : 17, hitCool: 0 });
    c.g.visible = true;
    nextCarAt += 105 + hash(carTurn, 7) * 95;
  }
  for (const c of cars) {
    if (!c.g.visible) continue;
    c.dist += c.dir * c.speed * dt; c.hitCool -= dt;
    if (c.dist < me.dist - 45 || race.state === 'menu') { c.g.visible = false; continue; }
    const h = sampleTrack(c.dist, c.here);
    c.g.position.copy(h.pos).addScaledVector(h.right, c.x).setY(0.03);
    c.g.rotation.y = Math.atan2(-h.tan.x, -h.tan.z) + (c.dir < 0 ? Math.PI : 0);
    for (const r of racers) {
      if (!isUp(r) || r.safe > 0 || (r === me && race.safe > 0)) continue;
      const along = Math.abs(c.dist - r.dist), side = r.x - c.x;
      if (along < 2.75 && Math.abs(side) < 1.22) {
        if (r === me) {
          crash(Math.sign(side) || 1, 'YOU HIT A CAR!');
          me.fall.v.y = 6.2; me.speed *= c.dir > 0 ? 0.42 : 0.22; me.dist = Math.min(me.dist, c.dist - 2.9); c.speed = c.dir > 0 ? c.speed * 1.15 : 0;
        } else if (Math.abs(r.vx) > 0.8 || along < 2.4) knock(r, Math.abs(r.vx) > 0.8 ? me : null, Math.sign(side) || 1);
      }
    }
  }
}
// where a rider should go to get around cars and fallen bikes
function dodge(r) {
  let push = 0;
  for (const c of cars) {
    if (!c.g.visible) continue;
    const gap = c.dist - r.dist, look = c.dir < 0 ? 75 : 42;
    if (gap > -4 && gap < look && Math.abs(r.x - c.x) < 2.3) push += (r.x >= c.x ? 1 : -1) * (2.6 - Math.abs(r.x - c.x)) * 2.4 * (c.x > 0 && r.x > c.x + 0.4 ? 1 : 1);
  }
  for (const o of racers) { const gap = o.dist - r.dist; if (o !== r && !isUp(o) && gap > 0 && gap < 30 && Math.abs(r.x - o.x) < 1.3) push += (r.x >= o.x ? 1 : -1) * 3; }
  return push;
}
