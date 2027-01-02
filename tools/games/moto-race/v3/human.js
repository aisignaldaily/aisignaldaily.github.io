// ---------- a human rider: a real body shape (MakeHuman, CC0) in race leathers, moved by 16 simple bones ----------
const HUMAN = await (async () => {
  try {
    const buf = await (await fetch('./tex/rider.bin')).arrayBuffer(), n = new DataView(buf).getUint32(0, true);
    const h = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 4, n))), v = h.verts; let at = 4 + n;
    const take = (T, k, pad) => { const a = new T(buf.slice(at, at + k * T.BYTES_PER_ELEMENT)); at += k * T.BYTES_PER_ELEMENT; if (pad) at += (4 - at % 4) % 4; return a; };
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.BufferAttribute(take(Float32Array, v * 3), 3)); g.setAttribute('uv', new THREE.BufferAttribute(take(Float32Array, v * 2), 2));
    g.setIndex(new THREE.BufferAttribute(take(Uint16Array, h.tris * 3, 1), 1));
    g.setAttribute('normal', new THREE.BufferAttribute(take(Int8Array, v * 4), 4, true)); g.setAttribute('skinIndex', new THREE.BufferAttribute(take(Uint8Array, v * 4), 4)); g.setAttribute('skinWeight', new THREE.BufferAttribute(take(Uint8Array, v * 4), 4, true));
    const t = f => { const x = loader.load('./tex/' + f); x.anisotropy = 4; return x; };
    return { g, bones: h.bones, j: Object.fromEntries(Object.entries(h.joints).map(([k, p]) => [k, new THREE.Vector3(...p)])), map: t('suit.jpg'), normal: t('suit_n.jpg') };
  } catch (e) { return null; }
})();
// a bone's place: where it starts, which way it points, which way is sideways, how much it is stretched
function boneFrame(o, dir, across, k = 1, out = new THREE.Matrix4()) {
  const y = dir.clone().normalize(), x = across.clone().addScaledVector(y, -across.dot(y)).normalize(), z = new THREE.Vector3().crossVectors(x, y);
  return out.makeBasis(x, y.multiplyScalar(k), z).setPosition(o);
}
// two-bone reach: where the elbow or knee has to be
function joint(a, c, l1, l2, towards) {
  const d = c.clone().sub(a), full = d.length(), s = Math.max(1, full / (l1 + l2) * 1.004), L1 = l1 * s, L2 = l2 * s, u = d.divideScalar(full);
  const p = clamp((L1 * L1 - L2 * L2 + full * full) / (2 * full), 0, L1), q = Math.sqrt(Math.max(0, L1 * L1 - p * p));
  const side = towards.clone().sub(a); side.addScaledVector(u, -side.dot(u)).normalize();
  return a.clone().addScaledVector(u, p).addScaledVector(side, q);
}
const REST = HUMAN && (() => {
  const J = HUMAN.j, X = new THREE.Vector3(1, 0, 0), sub = (a, b) => J[a].clone().sub(J[b]), inv = {}, len = {}, grip = {};
  const set = (b, o, t, across) => { const d = sub(t, o); len[b] = d.length(); inv[b] = boneFrame(J[o], d, across).invert(); };
  set('pelvis', 'hip', 'lum', X); set('spine', 'lum', 'mid', X); set('chest', 'mid', 'neck', X); set('neck', 'neck', 'headj', X);
  for (const s of ['L', 'R']) {
    const hinge = sub('el' + s, 'sh' + s).cross(sub('wr' + s, 'el' + s));
    set('ua' + s, 'sh' + s, 'el' + s, hinge); set('la' + s, 'el' + s, 'wr' + s, hinge); set('ha' + s, 'wr' + s, 'kn' + s, sub('pk' + s, 'ix' + s));
    set('th' + s, 'hp' + s, 'knee' + s, X); set('sh' + s, 'knee' + s, 'an' + s, X); set('fo' + s, 'an' + s, 'toe' + s, X);
    grip[s] = J['grip' + s].clone().applyMatrix4(inv['ha' + s]);
  }
  return { inv, len, grip };
})();
function makeHuman(look, rider) {
  const bones = HUMAN.bones.map(() => { const b = new THREE.Bone(); b.matrixAutoUpdate = false; rider.add(b); return b; }), at = Object.fromEntries(HUMAN.bones.map((b, i) => [b, bones[i].matrix]));
  const C = h => ({ value: new THREE.Color(h) });
  const m = new THREE.MeshPhysicalMaterial({ map: HUMAN.map, normalMap: HUMAN.normal, normalScale: new THREE.Vector2(0.9, 0.9), roughness: 0.52, metalness: 0, clearcoat: 0.22, clearcoatRoughness: 0.38, envMapIntensity: 0.9 });
  const u = { uSuit: C(look.suit), uPanel: C(look.panel), uLight: C(look.light), uWet: WETNESS, uPhoto: LOOK.photo };
  m.onBeforeCompile = sh => { Object.assign(sh.uniforms, u);
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform vec3 uSuit, uPanel, uLight; uniform float uWet, uPhoto; float panelness = 0.0;')
      .replace('#include <map_fragment>', `{ vec3 k = texture2D(map, vMapUv).rgb; vec3 c = mix(mix(uSuit, uPanel, k.r), uLight * 0.82, k.g); panelness = max(k.r, k.g); diffuseColor.rgb = c * mix(1.0, 0.30 + 0.78 * k.b * k.b, uPhoto); }`)
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor = clamp(roughness - 0.12 * panelness - 0.30 * uWet, 0.12, 1.0);'); };
  m.customProgramCacheKey = () => 'human';
  const mesh = new THREE.SkinnedMesh(HUMAN.g, m);
  mesh.bind(new THREE.Skeleton(bones, HUMAN.bones.map(b => REST.inv[b])), new THREE.Matrix4());
  mesh.frustumCulled = false; mesh.castShadow = mesh.receiveShadow = true;
  scene.add(mesh);
  return { mesh, at };
}
