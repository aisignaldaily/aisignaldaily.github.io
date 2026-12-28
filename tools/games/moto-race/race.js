// ---------- the race: menu, grid, race, finish ----------
function place(r, dist, x, speed) {
  Object.assign(r, { dist, x, aim: x, speed, heading: 0, lean: 0, rise: 0, steer: 0 });
  r.trail.length = 0; sampleTrack(r.dist, r.here);
}
function toStart(grid) {
  const lanes = [1.9, -1.9];
  place(me, START, lanes[1], grid ? 0 : 34);
  rivals.forEach((r, i) => place(r, START + (grid ? 5 : 7) * (i + 1), lanes[i % 2], grid ? 0 : 34));
  for (const r of rivals) r.isAhead = true;
  Object.assign(game, { cityTime: 0, shotKey: -2, fadeIn: 0, camYaw: null, position: 6, flash: 0, time: 0, rush: grid ? 0 : 0.7 });
  for (const r of racers) { getUp(r); Object.assign(r, { hp: 1, vx: 0, wob: 0, hurt: 0, down: 0, safe: 0, act: null, wait: 2 }); }
  clearCars(); slowmo.left = 0; race.kos = 0;
  Object.assign(race, { clock: 0, crash: 0, safe: 0, draft: 0, tops: 0, crashes: 0, t: 0 });
}
function setState(s) {
  race.state = s; race.t = 0;
  if (s === 'grid') toStart(true);
  showState(s);
}
function holdGrid() { for (const r of racers) r.speed = 0; }
function raceClock(dt) {
  race.t += dt;
  race.safe = Math.max(0, race.safe - dt);
  if (race.state === 'grid' && race.t >= 3) { race.state = 'race'; race.t = 0; showState('race'); sound.go(); }
  else if (race.state === 'race') {
    race.clock += dt;
    if (me.dist >= RACE_END) {
      race.result = { time: race.clock - (me.dist - RACE_END) / Math.max(me.speed, 1), place: 1 + rivals.filter(r => r.dist > me.dist).length, crashes: race.crashes, top: race.tops, kos: race.kos };
      setState('done');
    }
  }
}
// five riders, five characters: some start fast, some save it for the city
const PACE = [[0.985, 1.0, 0.94], [0.97, 1.01, 0.965], [1.0, 0.975, 0.98], [0.955, 0.99, 1.0], [1.0, 1.0, 0.99]];
function rivalPace(r, safe) {
  if (race.state === 'grid') return 0;
  const i = rivals.indexOf(r), k = clamp((r.dist - START) / (RACE_END - START), 0, 0.999), part = PACE[i][Math.floor(k * 3)];
  const gap = r.dist - me.dist;                            // the pack never disappears, but it does not wait for you either
  return 1.025 * safe * part * (gap > 45 ? 0.93 : gap < -45 ? 1.03 : 1);
}
function crash(side = Math.sign(me.x) || 1, text = 'CRASH!') {
  if (race.crash > 0 || race.safe > 0 || race.state !== 'race') return;
  race.crash = 2.5; race.crashes++; me.act = null; throwRider(me, side);
  game.jolt = 1.8; me.heading *= 0.2; sound.crash(); note(text, 1.3);
}
function tumble(dt) {
  race.crash -= dt;
  flyRider(me, dt); lieDown(me, 2.5 - race.crash);
  if (race.crash <= 0) {
    race.crash = 0; race.safe = 2; game.fadeIn = 0; game.camYaw = null; me.hp = 1; me.vx = 0; me.wob = 0;
    getUp(me); place(me, me.dist, clamp(me.x, -3, 3) * 0.3 + 1.5, 17);
  }
}
