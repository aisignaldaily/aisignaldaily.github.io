// Strategy: own the centre, always show the front plow, and save the dash for the instant of impact.
const DT = 1 / 60;
const clamp = v => Math.max(-1, Math.min(1, v));
const wrap = a => Math.atan2(Math.sin(a), Math.cos(a));

function brain(state) {
  const { t, arenaR, me, foe } = state;
  const hx = Math.cos(me.heading), hy = Math.sin(me.heading);
  const steer = ang => clamp(wrap(ang - me.heading) / (3.5 * DT) * 0.8);

  // Geometry between the robots
  const dx = foe.x - me.x, dy = foe.y - me.y;
  const dist = Math.hypot(dx, dy) || 1e-6;
  const nx = dx / dist, ny = dy / dist;
  const gap = Math.max(0, dist - 2);
  const wx = me.vx - foe.vx, wy = me.vy - foe.vy;
  const closing = wx * nx + wy * ny;
  const foeClosing = -(foe.vx * nx + foe.vy * ny);
  const facing = hx * nx + hy * ny;
  const vf = me.vx * hx + me.vy * hy;
  const speed = Math.hypot(me.vx, me.vy);
  const myC = Math.hypot(me.x, me.y);

  // The rim, slightly in the future because it shrinks
  const shrinking = t > 2.6 && t < 13;
  const rim = Math.max(0.9, arenaR - (shrinking ? 0.35 : 0));

  // Will I slide out if I brake now?
  let toEdge = 99, ux = 0, uy = 0;
  if (speed > 0.3) {
    ux = me.vx / speed; uy = me.vy / speed;
    const b = me.x * ux + me.y * uy;
    toEdge = -b + Math.sqrt(Math.max(0, b * b - myC * myC + rim * rim));
  }
  const brakeDist = speed * speed / (2 * (14 + 0.7 * speed)) + speed * 0.03;
  const sliding = speed > 1 && brakeDist + 0.25 > toEdge;

  // Is a solid hit about to happen?
  const w = Math.hypot(wx, wy) || 1e-6;
  const miss = Math.abs(dx * wy - dy * wx) / w;
  const hitting = facing > 0.7 &&
    (gap < 0.15 || (closing > 1 && miss < 1.2 && gap < Math.max(1, closing * 0.3)));

  // 1. Emergency: about to slide over the rim with nobody in front to absorb it
  if (sliding) {
    const back = -(hx * ux + hy * uy); // 1 = facing back into the ring
    if (back > 0.7 && me.dashReady && speed > 3) {
      return { thrust: 1, turn: steer(gap < 2 ? Math.atan2(dy, dx) : Math.atan2(-me.y, -me.x)), dash: true };
    }
    if (!hitting) {
      const inward = Math.atan2(-uy, -ux);
      const turnTo = back >= 0 ? inward : inward + Math.PI;
      return { thrust: back >= 0 ? 1 : -1, turn: steer(turnTo), dash: false };
    }
  }

  // 2. Attack when the foe is in range (or charging)
  let range = arenaR < 3.5 ? 3.2 : 4.5;
  if (foeClosing > 4) range += 2;
  if (dist < range) {
    const lead = gap < 0.5 ? 0 : Math.min(0.35, gap / Math.max(closing, 6));
    const mvl = -me.vx * ny + me.vy * nx;
    const fvl = -foe.vx * ny + foe.vy * nx;
    const side = (fvl - mvl) * lead;
    const aim = Math.atan2(dy + nx * side, dx - ny * side);

    // Dash only on the doorstep, so all of its speed lands in the hit
    const dashVx = wx + 9 * hx, dashVy = wy + 9 * hy;
    const dashMiss = Math.abs(dx * dashVy - dy * dashVx) / (Math.hypot(dashVx, dashVy) || 1e-6);
    const doorstep = gap <= (Math.max(0, closing) + 9) * DT * 2;
    const dash = me.dashReady && doorstep && facing > 0.85 && dashMiss < 1.1 && closing > -3;

    let thrust = facing > 0.5 ? 1 : facing > 0 ? 0.3 : 0;
    // Do not creep over the rim while still turning round
    if (facing <= 0.5 && myC > rim - 1) {
      thrust = (hx * -me.x + hy * -me.y) >= 0 ? 1 : -1;
    }
    return { thrust, turn: steer(aim), dash };
  }

  // 3. Otherwise hold the middle, on the foe's side of it, and face the foe
  const k = arenaR < 4 ? 0 : 0.3;
  const px = foe.x * k - me.x, py = foe.y * k - me.y;
  const pd = Math.hypot(px, py);
  if (pd < 0.8) {
    const along = px * hx + py * hy;
    return { thrust: clamp(2 * along - 0.5 * vf), turn: steer(Math.atan2(dy, dx)), dash: false };
  }
  // Back up if the spot is behind me while I face the foe, otherwise drive there forwards
  const reverse = (px * nx + py * ny) / pd < -0.3;
  const go = Math.atan2(py, px) + (reverse ? Math.PI : 0);
  const good = Math.cos(wrap(go - me.heading));
  const want = (reverse ? -1 : 1) * Math.min(10, 3 * pd) * Math.max(0, good);
  return { thrust: clamp((want - vf) * 0.7), turn: steer(go), dash: false };
}

module.exports = { name: "DOORSTOP", taunt: "This ring has one seat. Mine.", brain };
