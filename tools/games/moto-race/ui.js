// ---------- start and finish arches ----------
function gate(dist, parent, word) {
  const p = sampleTrack(dist, point()), g = new THREE.Group(), c = document.createElement('canvas');
  c.width = 1024; c.height = 128;
  const x = c.getContext('2d');
  x.fillStyle = '#07131a'; x.fillRect(0, 0, 1024, 128);
  for (let i = 0; i < 32; i++) for (let j = 0; j < 4; j++) if (i < 9 || i > 22) { x.fillStyle = (i + j) % 2 ? '#fff' : '#111'; x.fillRect(i * 32, j * 32, 32, 32); }
  x.fillStyle = '#3DF5C8'; x.font = '900 104px Arial'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(word, 512, 70);
  const map = new THREE.CanvasTexture(c); map.colorSpace = THREE.SRGBColorSpace;
  const sign = new THREE.Mesh(new THREE.PlaneGeometry(13.6, 1.7), new THREE.MeshBasicMaterial({ map }));
  sign.position.y = 5.6; g.add(sign);
  const back = sign.clone(); back.rotation.y = Math.PI; back.position.z = -0.03; g.add(back);
  const steel = new THREE.MeshStandardMaterial({ color: 0x3DF5C8, emissive: 0x3DF5C8, emissiveIntensity: 0.55, roughness: 0.4 });
  for (const s of [-1, 1]) { const m = new THREE.Mesh(new THREE.CylinderGeometry(0.12, 0.12, 6.4, 10), steel); m.position.set(s * 6.85, 3.2, 0.08); g.add(m); }
  g.position.copy(p.pos); g.rotation.y = Math.atan2(-p.tan.x, -p.tan.z);
  parent.add(g);
}
gate(START + 34, coast, 'START'); gate(RACE_END, city, 'FINISH');

// ---------- sound: engine, wind and hits, all synthesised. No music, no files. ----------
const sound = (() => {
  let ac = null, on = true, gain, low, high, tone1, windGain, noiseBuf;
  const wake = () => {
    if (ac) { ac.resume && ac.resume(); return; }
    const A = window.AudioContext || window.webkitAudioContext;
    if (!A) return;
    ac = new A(); gain = ac.createGain(); gain.gain.value = 0; gain.connect(ac.destination);
    tone1 = ac.createBiquadFilter(); tone1.type = 'lowpass'; tone1.frequency.value = 700; tone1.connect(gain);
    low = ac.createOscillator(); low.type = 'sawtooth'; high = ac.createOscillator(); high.type = 'square';
    const a = ac.createGain(), b = ac.createGain(); a.gain.value = 0.5; b.gain.value = 0.16; low.connect(a).connect(tone1); high.connect(b).connect(tone1); low.start(); high.start();
    noiseBuf = ac.createBuffer(1, ac.sampleRate, ac.sampleRate); const d = noiseBuf.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
    const n = ac.createBufferSource(); n.buffer = noiseBuf; n.loop = true; const f = ac.createBiquadFilter(); f.type = 'bandpass'; f.frequency.value = 900; f.Q.value = 0.4; windGain = ac.createGain(); windGain.gain.value = 0; n.connect(f).connect(windGain).connect(gain); n.start();
  };
  const burst = (len, freq, vol) => { if (!ac || !on) return; const n = ac.createBufferSource(), f = ac.createBiquadFilter(), g = ac.createGain(); n.buffer = noiseBuf; f.type = 'lowpass'; f.frequency.value = freq; g.gain.setValueAtTime(vol, ac.currentTime); g.gain.exponentialRampToValueAtTime(0.001, ac.currentTime + len); n.connect(f).connect(g).connect(ac.destination); n.start(); n.stop(ac.currentTime + len); };
  const beep = (hz, len, vol) => { if (!ac || !on) return; const o = ac.createOscillator(), g = ac.createGain(); o.frequency.value = hz; g.gain.setValueAtTime(vol, ac.currentTime); g.gain.exponentialRampToValueAtTime(0.001, ac.currentTime + len); o.connect(g).connect(ac.destination); o.start(); o.stop(ac.currentTime + len); };
  return { wake, toggle() { on = !on; return on; }, crash: () => burst(1.1, 900, 0.7), bump: () => burst(0.18, 500, 0.4), swish: () => burst(0.14, 2600, 0.16), hit: k => { burst(k === 'kick' ? 0.24 : 0.14, k === 'kick' ? 420 : 900, 0.75); beep(k === 'kick' ? 82 : 128, 0.16, 0.4); }, tick: () => beep(440, 0.16, 0.18), go: () => beep(880, 0.5, 0.2),
    step() {
      if (!ac) return;
      const t = ac.currentTime, playing = on && (race.state === 'race' || race.state === 'grid') && !document.hidden, v = me.speed, gear = Math.min(5, Math.floor(v / 8.5)), f = race.state === 'grid' ? 62 + 10 * Math.sin(race.t * 7) : 60 + (v - gear * 8.5) * 9 + gear * 13;
      gain.gain.setTargetAtTime(playing ? 0.16 : 0, t, 0.08); low.frequency.setTargetAtTime(f, t, 0.04); high.frequency.setTargetAtTime(f * 1.5, t, 0.04); tone1.frequency.setTargetAtTime(420 + v * 26, t, 0.05); windGain.gain.setTargetAtTime((v / 50) ** 2 * 0.9, t, 0.1);
    } };
})();

// ---------- screens ----------
const $ = id => document.getElementById(id);
const clockText = s => `${Math.floor(s / 60)}:${(s % 60).toFixed(1).padStart(4, '0')}`;
const ending = n => ['st', 'nd', 'rd'][n - 1] || 'th';
const store = { get() { try { return +localStorage.getItem('coastToNeonBest2') || 0; } catch { return 0; } }, set(v) { try { localStorage.setItem('coastToNeonBest2', v); } catch { /* private mode */ } } };
const rivalTime = +new URLSearchParams(location.search).get('beat') || 0;    // a friend's time from a shared link
let noteUntil = 0;
function note(text, sec = 1.1) { $('note').textContent = text; $('note').style.opacity = 1; noteUntil = performance.now() + sec * 1000; }
const dots = racers.map((r, i) => { const d = document.createElement('i'); d.style.background = i ? '#' + rivals[i - 1].trailColor.clone().getHexString() : '#fff'; if (!i) d.style.zIndex = 2; $('bar').append(d); return d; });
function showState(s) {
  $('hud').hidden = s === 'menu' || s === 'done'; $('menu').hidden = s !== 'menu'; $('done').hidden = s !== 'done';
  if (s === 'menu') {
    const best = store.get();
    if (!PHONE) $('how').textContent = 'Arrows to steer and brake, space bar to hit. Ride beside a rival and knock them off.';
    if (rivalTime > 20 && rivalTime < 600) $('bestLine').textContent = `Your friend finished in ${clockText(rivalTime)}. Beat that.`;
    else $('bestLine').textContent = best ? `Your best: ${clockText(best)}` : 'Five rivals who hit back. Traffic. About a minute and a half.';
  }
  if (s === 'done') {
    const r = race.result, best = store.get(), record = !best || r.time < best;
    if (record) store.set(r.time);
    $('verdict').textContent = `${r.place}${ending(r.place)} of 6${record && best ? '. New best!' : ''}`;
    $('big').textContent = clockText(r.time);
    let line = `Top speed ${Math.round(r.top * 3.6)} km/h. ${r.crashes ? r.crashes + (r.crashes > 1 ? ' crashes.' : ' crash.') : 'No crashes.'}`;
    if (r.kos) line = `${r.kos} ${r.kos > 1 ? 'rivals' : 'rival'} knocked off. ` + line;
    if (rivalTime > 20 && rivalTime < 600) line += r.time < rivalTime ? ` You beat your friend by ${(rivalTime - r.time).toFixed(1)} seconds.` : ` Your friend is still ${(r.time - rivalTime).toFixed(1)} seconds faster.`;
    else if (!record) line += ` Your best is ${clockText(best)}.`;
    $('detail').textContent = line; $('share').textContent = 'Challenge a friend';
  }
}
$('hit').addEventListener('pointerdown', e => { e.preventDefault(); sound.wake(); hitButton(); });
const begin = () => { sound.wake(); setState('grid'); lastTick = -1; };
$('play').onclick = begin; $('again').onclick = begin;
$('sound').onclick = () => { sound.wake(); const on = sound.toggle(); $('waves').style.display = on ? '' : 'none'; $('cross').style.display = on ? 'none' : ''; };
$('share').onclick = async () => {
  const r = race.result, url = `${location.origin}${location.pathname}?beat=${r.time.toFixed(1)}`, text = `I finished ${r.place}${ending(r.place)} in ${clockText(r.time)} ${r.kos ? `and knocked off ${r.kos} ` : ''}in a race AI built. Beat me:`;
  try { if (navigator.share) { await navigator.share({ text, url }); return; } } catch (e) { if (e.name === 'AbortError') return; }
  try { await navigator.clipboard.writeText(`${text} ${url}`); $('share').textContent = 'Copied. Paste it to a friend.'; } catch { $('share').textContent = url; }
};
window.addEventListener('keydown', e => { if ((e.key === 'Enter' || e.key === ' ') && (race.state === 'menu' || (race.state === 'done' && race.t > 0.8)) && !onUi(e)) begin(); });

let lastTick = -1, lastPlace = 6;
function drawHud() {
  const s = race.state;
  if (s === 'menu' || s === 'done') return;
  $('place').textContent = game.position; $('ordinal').textContent = ending(game.position);
  $('clock').textContent = clockText(race.clock); $('speed').textContent = Math.round(me.speed * 3.6);
  racers.forEach((r, i) => { dots[i].style.left = clamp((r.dist - START) / (RACE_END - START), 0, 1) * 100 + '%'; });
  const n = 3 - Math.floor(race.t);
  $('count').textContent = s === 'grid' ? n : s === 'race' && race.t < 0.7 ? 'GO' : '';
  if (s === 'grid' && n !== lastTick) { lastTick = n; sound.tick(); }
  if (s === 'race') {
    if (game.position < lastPlace && race.t > 1) note(game.position === 1 ? 'YOU LEAD' : `${game.position}${ending(game.position)}!`, 0.8);
    else if (race.draft > 0.55 && me.speed > 32 && performance.now() > noteUntil) note('SLIPSTREAM', 0.3);
    lastPlace = game.position;
  } else lastPlace = 6;
  if (performance.now() > noteUntil) $('note').style.opacity = 0;
  $('padL').className = touchSteer < 0 || touchBrake ? 'on' : ''; $('padR').className = touchSteer > 0 || touchBrake ? 'on' : '';
  me.mesh.visible = race.safe <= 0 || Math.floor(race.safe * 9) % 2 === 0;
  for (const r of rivals) r.mesh.visible = r.safe <= 0 || Math.floor(r.safe * 9) % 2 === 0;
  $('health').firstChild.style.width = Math.max(0, me.hp) * 100 + '%'; $('health').firstChild.style.background = me.hp < 0.35 ? '#ff4a3d' : '';
  const foe = s === 'race' && isUp(me) ? nearest(me, 3.2) : null, bar = $('foe');
  $('hit').className = me.act ? 'on' : foe ? 'near' : '';
  if (foe) {
    const v = headAt.copy(foe.bike.position).setY(2.0).project(camera);
    bar.style.opacity = 1; bar.style.transform = `translate(${clamp((v.x * 0.5 + 0.5) * window.innerWidth - 39, 8, window.innerWidth - 90)}px, ${(0.5 - v.y * 0.5) * window.innerHeight}px)`; bar.firstChild.style.width = Math.max(0, foe.hp) * 100 + '%';
  } else bar.style.opacity = 0;
}

// ---------- loop ----------
let last = null, slow = 0, frames = 0, warm = 0;
function frame(now) {
  const raw = last === null ? 0 : (now - last) / 1000, dt = clamp(raw, 0, 0.05);
  last = now;
  TIME.value += dt;
  update(dt); sound.step(); drawHud(); renderMirror(); composer.render(dt);
  // watch the real frame time and lower the picture quality if it stutters
  if (raw > 0 && raw < 0.4 && ++warm > 25) { slow += raw; if (++frames >= 40) { if (slow / frames > 0.0235 && level < LEVELS.length - 1) { setLevel(level + (slow / frames > 0.045 ? 2 : 1)); warm = 0; } slow = frames = 0; } }
  if (!FILM) requestAnimationFrame(frame);
}
document.addEventListener('visibilitychange', () => { last = null; if (document.hidden && race.state === 'race') race.away = 1; });
window.GAME = { hit: hitButton, near: () => nearest(me), cars, slowmo, THREE, renderer, camera, scene, race, game, me, rivals, racers, keys, update, frame, setState, setLevel, RACE_END, START, safeSpeed, autoTurn, get level() { return level; }, step(dt) { TIME.value += dt; update(dt); drawHud(); }, draw() { renderMirror(); composer.render(0.016); } };
toStart(false); showState('menu');
setTimeout(() => {                                         // let the loading text paint, then prepare both worlds
  renderer.setRenderTarget(mirrorTarget);
  for (const z of ['city', 'coast']) { setZone(z); renderer.compile(scene, camera); }
  renderer.setRenderTarget(null);
  $('loading').remove(); window.READY = 1;
  if (!FILM) requestAnimationFrame(frame);
}, 60);
