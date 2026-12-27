// BUTTERCUP: plays the next second forward in its head, many ways, 60 times a second,
// and picks the move that still looks good against several kinds of opponent.
const DT = 1 / 60, KF = Math.exp(-1.4 * DT), KL = Math.exp(-3.5 * DT), C45 = Math.cos(Math.PI / 4);
const ringAt = t => t < 3 ? 10 : t > 13 ? 0.9 : 10 - 9.1 * (t - 3) / 10;
const clamp = v => v > 1 ? 1 : v < -1 ? -1 : (v === v ? v : 0);
const wrap = a => Math.atan2(Math.sin(a), Math.cos(a));
const copy = r => ({ x: r.x, y: r.y, h: r.heading, vx: r.vx, vy: r.vy, cool: r.dashCooldown });

// Movement styles
const ATTACK = 0, FLANK_L = 1, FLANK_R = 2, CENTRE = 3, HOLD = 4, BACK = 5, INSIDE = 6, DODGE_L = 7, DODGE_R = 8;
// Dash rules
const NEVER = 0, NEAR = 1, NOW = 2;

function driveTo(a, tx, ty, faceAng, out) {
  const dx = tx - a.x, dy = ty - a.y, r = Math.hypot(dx, dy);
  const c = Math.cos(a.h), s = Math.sin(a.h), f = a.vx * c + a.vy * s;
  if (r < 0.35) { // arrived: look at the foe and settle
    out.turn = clamp(wrap(faceAng - a.h) / (3.5 * DT));
    out.thrust = clamp(((dx * c + dy * s) * 5 - f) * 1.5);
    return;
  }
  let err = wrap(Math.atan2(dy, dx) - a.h), dir = 1;
  if (Math.abs(err) > Math.PI / 2) { dir = -1; err = wrap(err + Math.PI); }
  const want = dir * Math.min(12, Math.sqrt(24 * r)) * Math.max(0, Math.cos(err));
  out.turn = clamp(err / (3.5 * DT));
  out.thrust = clamp((want - f) * 1.5);
}

function act(mode, rule, first, a, b, out) {
  const dx = b.x - a.x, dy = b.y - a.y, D = Math.hypot(dx, dy) || 1e-9;
  const face = Math.atan2(dy, dx), gap = D - 2;
  const closing = ((a.vx - b.vx) * dx + (a.vy - b.vy) * dy) / D;
  const c = Math.cos(a.h), s = Math.sin(a.h);
  out.thrust = 0; out.turn = 0; out.dash = false;

  if (mode <= FLANK_R) {
    const lead = Math.min(0.45, Math.max(0, gap) / Math.max(5, closing));
    let ang = Math.atan2(dy + b.vy * lead, dx + b.vx * lead);
    if (gap > 0.4) {
      if (mode === FLANK_L) ang += 0.55;
      if (mode === FLANK_R) ang -= 0.55;
    }
    const err = wrap(ang - a.h);
    out.turn = clamp(err / (3.5 * DT));
    out.thrust = Math.cos(err) > 0.25 ? 1 : 0;
  } else if (mode === CENTRE) {
    driveTo(a, 0, 0, face, out);
  } else if (mode === HOLD) {
    out.turn = clamp(wrap(face - a.h) / (3.5 * DT));
    out.thrust = clamp((-(a.x * c + a.y * s) * 5 - (a.vx * c + a.vy * s)) * 1.5);
  } else if (mode === BACK) {
    out.turn = clamp(wrap(face - a.h) / (3.5 * DT));
    out.thrust = -1;
  } else if (mode === INSIDE) { // stand between the foe and the centre
    const fr = Math.hypot(b.x, b.y), k = fr > 2.1 ? (fr - 2.1) / fr : 0;
    driveTo(a, b.x * k, b.y * k, face, out);
  } else {
    const err = wrap(face + (mode === DODGE_L ? 1 : -1) * Math.PI / 2 - a.h);
    out.turn = clamp(err / (3.5 * DT));
    out.thrust = Math.cos(err) >= 0 ? 1 : -1;
  }

  if (rule === NOW) out.dash = first;
  else if (rule === NEAR) {
    out.dash = gap < 0.3 + Math.max(0, closing) * 0.05 && (c * dx + s * dy) / D > 0.85;
  }
}

function move(r, a) {
  r.h += a.turn * 3.5 * DT;
  const c = Math.cos(r.h), s = Math.sin(r.h);
  let f = r.vx * c + r.vy * s, l = -r.vx * s + r.vy * c;
  f += a.thrust * 14 * DT;
  r.cool -= DT;
  if (a.dash && r.cool <= 0) { f += 9; r.cool = 2.5; }
  f *= KF; l *= KL;
  r.vx = f * c - l * s; r.vy = f * s + l * c;
  r.x += r.vx * DT; r.y += r.vy * DT;
}

function collide(p, q) {
  const dx = q.x - p.x, dy = q.y - p.y, D = Math.hypot(dx, dy) || 1e-9;
  if (D >= 2) return;
  const nx = dx / D, ny = dy / D, push = (2 - D) / 2;
  p.x -= nx * push; p.y -= ny * push; q.x += nx * push; q.y += ny * push;
  const vn = (p.vx - q.vx) * nx + (p.vy - q.vy) * ny;
  if (vn <= 0) return;
  const jp = vn * 0.95 * (Math.cos(p.h) * nx + Math.sin(p.h) * ny > C45 ? 0.7 : 1.7);
  const jq = vn * 0.95 * (-(Math.cos(q.h) * nx + Math.sin(q.h) * ny) > C45 ? 0.7 : 1.7);
  p.vx -= jp * nx; p.vy -= jp * ny; q.vx += jq * nx; q.vy += jq * ny;
}

const oa = { thrust: 0, turn: 0, dash: false }, ob = { thrust: 0, turn: 0, dash: false };

function rollout(state, mode, rule, foeMode, foeRule, steps) {
  const a = copy(state.me), b = copy(state.foe);
  for (let k = 0; k < steps; k++) {
    act(mode, rule, k === 0, a, b, oa);
    act(foeMode, foeRule, k === 0, b, a, ob);
    move(a, oa); move(b, ob);
    collide(a, b);
    const R = ringAt(state.t + k * DT);
    const ao = Math.hypot(a.x, a.y) > R, bo = Math.hypot(b.x, b.y) > R;
    if (ao && bo) return -20;
    if (ao) return -90 + k * 0.1;
    if (bo) return 60 + (steps - k) * 0.1;
  }
  // Nobody fell: judge where both are drifting, relative to the ring that is coming
  const R = ringAt(state.t + steps * DT + 0.4);
  const da = Math.hypot(a.x + a.vx * 0.35, a.y + a.vy * 0.35);
  const db = Math.hypot(b.x + b.vx * 0.35, b.y + b.vy * 0.35);
  const w = Math.min(4, 0.6 + 7 / R);
  const edge = d => 3 / (Math.max(0, R - d) + 0.3);
  const dx = b.x - a.x, dy = b.y - a.y, D = Math.hypot(dx, dy) || 1e-9;
  const myFace = (Math.cos(a.h) * dx + Math.sin(a.h) * dy) / D;
  const foeFace = -(Math.cos(b.h) * dx + Math.sin(b.h) * dy) / D;
  return w * (db - da) - edge(da) + edge(db)
    + 0.8 * (Math.max(0, b.cool) - Math.max(0, a.cool))
    + 0.8 * (myFace - foeFace);
}

const FOES = [[ATTACK, NEAR], [HOLD, NEAR], [ATTACK, NOW]];

function plan(state, mem) {
  const steps = state.t > 8 ? 70 : 60, ready = state.me.dashCooldown <= DT;
  let best = -Infinity, bm = HOLD, br = NEVER;
  for (let mode = 0; mode <= 8; mode++) {
    for (let rule = NEVER; rule <= NOW; rule++) {
      if (rule !== NEVER && !ready) break;
      if (rule === NEAR && mode > FLANK_R && mode !== HOLD) continue;
      if (rule === NOW && mode === BACK) continue;
      let min = Infinity, sum = 0;
      for (const [fm, fr] of FOES) {
        const v = rollout(state, mode, rule, fm, fr, steps);
        sum += v; if (v < min) min = v;
      }
      let score = 0.45 * min + 0.55 * sum / FOES.length;
      if (mode === mem.mode) score += 0.15; // do not dither between equal ideas
      if (score > best) { best = score; bm = mode; br = rule; }
    }
  }
  mem.mode = bm; mem.rule = br;
}

function brain(state) {
  const mem = state.memory, out = { thrust: 0, turn: 0, dash: false };
  const a = copy(state.me), b = copy(state.foe);
  try {
    mem.n = (mem.n || 0) + 1;
    const gap = Math.hypot(b.x - a.x, b.y - a.y) - 2;
    const fresh = mem.mode === undefined || gap < 3 || mem.n % 3 === 1;
    if (fresh) plan(state, mem);
    act(mem.mode, mem.rule, fresh, a, b, out);
  } catch (e) {
    act(HOLD, NEAR, false, a, b, out);
  }
  return { thrust: out.thrust, turn: out.turn, dash: out.dash };
}

module.exports = { name: "BUTTERCUP", taunt: "I packed snacks for your trip down.", brain };
