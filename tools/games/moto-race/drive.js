  const steerKey = clamp((keys.ArrowRight ? 1 : 0) - (keys.ArrowLeft ? 1 : 0) + touchSteer, -1, 1);
  const braking = keys.ArrowDown || touchBrake;
  const auto = race.state === 'menu' || race.state === 'done';
  raceClock(dt);
  if (race.state === 'grid') { holdGrid(); }

  // you
  const mine = me.speed;
  let turn;                                                // how fast the bike turns, positive = right
  if (race.state === 'grid') { turn = 0; me.speed = 0; }
  else if (race.crash > 0) { turn = me.here.curve * me.speed; me.speed *= Math.exp(-1.15 * dt); }
  else if (auto) {
    me.steer = 0;
    turn = autoTurn(me, dt);
    const want = race.state === 'done' ? (me.dist > RACE_END + 50 ? 0 : 15) : safeSpeed(me.dist);
    me.speed += clamp((want - me.speed) * 1.5, -14, 9) * dt;
  } else {
    me.aim = me.x;
    me.steer += (steerKey - me.steer) * (1 - Math.exp(-9 * dt));
    const grip = clamp(me.speed / 12, 0, 1), pull = me.here.curve * me.speed * me.speed;
    const over = Math.max(0, Math.abs(pull) - 13);         // too fast for the bend: the bike runs wide
    turn = me.here.curve * me.speed * 0.72 - Math.sign(pull) * over / Math.max(me.speed, 8) * 0.55 + me.steer * 0.92 * grip - me.heading * 1.25;
    // slipstream: tuck in behind a rival and get pulled along
    let tow = 0;
    for (const r of rivals) { const g = r.dist - me.dist; if (g > 2 && g < 26 && Math.abs(r.x - me.x) < 1.3) tow = Math.max(tow, 1 - g / 32); }
    race.draft += (tow - race.draft) * (1 - Math.exp(-(tow > race.draft ? 3 : 0.9) * dt));
    const top = 45 + 7 * race.draft;
    me.speed += (braking ? -24 : 15 * (1 - me.speed / top)) * dt - over * 0.34 * dt;
    race.tops = Math.max(race.tops, me.speed);
  }
