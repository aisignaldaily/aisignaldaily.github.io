let touchSteer = 0, touchBrake = false;
const fingers = new Map();
function readFingers() {
  let l = 0, r = 0;
  for (const x of fingers.values()) x < window.innerWidth / 2 ? l++ : r++;
  touchBrake = l > 0 && r > 0;
  touchSteer = touchBrake ? 0 : l ? -1 : r ? 1 : 0;
}
const onUi = e => e.target.closest && e.target.closest('button, a');
window.addEventListener('pointerdown', e => { if (onUi(e)) return; fingers.set(e.pointerId, e.clientX); readFingers(); });
window.addEventListener('pointermove', e => { if (fingers.has(e.pointerId)) { fingers.set(e.pointerId, e.clientX); readFingers(); } });
for (const n of ['pointerup', 'pointercancel']) window.addEventListener(n, e => { fingers.delete(e.pointerId); readFingers(); });
window.addEventListener('blur', () => { fingers.clear(); readFingers(); });
window.addEventListener('contextmenu', e => e.preventDefault());

window.addEventListener('keydown', e => { if ((e.key === ' ' || e.key === 'x' || e.key === 'X') && !e.repeat && race.state === 'race') { e.preventDefault(); hitButton(); } });
