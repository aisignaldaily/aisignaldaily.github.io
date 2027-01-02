s=open('/home/claude/g3/base.html').read()
def R(a,b,n=1):
    global s
    assert a in s,('MISSING',a[:90]); s=s.replace(a,b) if n==0 else s.replace(a,b,n)
def cut(a,b,new):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
# ---- each realism layer has its own switch (1 = on); the film uses them one at a time
R("const clamp = THREE.MathUtils.clamp;","""const clamp = THREE.MathUtils.clamp;
const LOOK = { photo: { value: 1 }, relief: { value: 1 }, sky: { value: 1 }, grade: { value: 1 }, paint: { value: 1 } };
const loader = new THREE.TextureLoader();""")
R("const SHADOW_SIZE = 1024, SHADOW_HALF = 21;","const SHADOW_SIZE = PHONE ? 1536 : 2048, SHADOW_HALF = 21;")
# ---- sky: a real photographed sky (Poly Haven, CC0), stored as a log-encoded picture
R("SUN.setY(Math.tan(0.15)).normalize();","SUN.setY(Math.tan(0.2255)).normalize();")
R("SUN_FLAT.clone().setY(Math.tan(0.24))","SUN_FLAT.clone().setY(Math.tan(0.30))")
cut("const GL_HAZE = `","const GL_NOISE = `","""const SKY_TURN = (0.6372 - (Math.atan2(SUN_FLAT.z, SUN_FLAT.x) / (Math.PI * 2) + 0.5)).toFixed(5);
const SKY_PHOTO = await loader.loadAsync('./tex/sky.jpg');
SKY_PHOTO.wrapS = THREE.RepeatWrapping; SKY_PHOTO.generateMipmaps = false; SKY_PHOTO.minFilter = THREE.LinearFilter;
const T_SKY = { value: SKY_PHOTO };
const GL_HAZE = `
  float sunSide(vec3 d){ return clamp(0.5 + 0.5 * dot(vec3(d.x, 0.0, d.z) / max(length(d.xz), 1e-4), ${glVec(SUN_FLAT)}), 0.0, 1.0); }
  vec3 hazeColor(vec3 d){ float s = sunSide(d); return mix(vec3(0.40, 0.52, 0.60), vec3(1.25, 1.16, 0.98), pow(s, 5.0)) ; }`;
const GL_SKY = GL_HAZE + `
  uniform sampler2D tSky; uniform float uSky;
  vec3 skyBase(vec3 d){
    float alt = asin(clamp(d.y, 0.0, 1.0));
    vec2 uv = vec2(atan(d.z, d.x) / 6.2831853 + 0.5 + ${SKY_TURN}, 1.0 - (1.5707963 - alt) / 3.1415927 * ${(2048 / 1088).toFixed(6)});
    vec3 e = texture2D(tSky, uv).rgb, real = (exp2(e * 8.0) - 1.0) * 0.0275;
    vec3 flatSky = mix(vec3(0.62, 0.74, 0.88), vec3(0.30, 0.50, 0.80), smoothstep(0.0, 0.5, d.y));
    return mix(flatSky, real, uSky);
  }`;
""")
R("uniforms: { uTime: TIME, uDisc: { value: 1 } },","uniforms: { uTime: TIME, uDisc: { value: 1 }, tSky: T_SKY, uSky: LOOK.sky },")
cut("      vec2 p = d.xz / (max(d.y, 0.0) + 0.13);","      if (d.y < 0.0) col = mix(col, hazeColor(d)","      col += vec3(22.0, 18.5, 13.0) * smoothstep(0.99975, 0.99990, c) * uDisc;\n")
R("hazeColor(d) * vec3(0.30, 0.30, 0.34)","hazeColor(d) * vec3(0.30, 0.31, 0.30)")
R("new THREE.HemisphereLight(0xe9b7b0, 0x5a4a52, 1.5)","new THREE.HemisphereLight(0xbcd2ea, 0x6d6558, 1.55)")
R("new THREE.DirectionalLight(0xaab6ff, 0.9);","new THREE.DirectionalLight(0xb9cdf0, 0.55);")
R("new THREE.DirectionalLight(0xffa155, 7.5)","new THREE.DirectionalLight(0xffe2bd, 6.2)")
R("hemi.color.set(night ? 0x6f7dd0 : 0xe9b7b0);","hemi.color.set(night ? 0x6f7dd0 : 0xbcd2ea);"); R("hemi.groundColor.set(night ? 0x5a2350 : 0x5a4a52);","hemi.groundColor.set(night ? 0x5a2350 : 0x6d6558);"); R("night ? 0.55 : 1.5;","night ? 0.55 : 1.55;")
# ---- sea
R("uniforms: { uTime: TIME },\n  vertexShader: `varying vec3 vW; void main(){ vec4 w","uniforms: { uTime: TIME, tSky: T_SKY, uSky: LOOK.sky },\n  vertexShader: `varying vec3 vW; void main(){ vec4 w")
R("vec3 deep = vec3(0.012, 0.075, 0.105) + vec3(0.05, 0.12, 0.10)","vec3 deep = vec3(0.006, 0.040, 0.062) + vec3(0.012, 0.050, 0.050)")
R("col += vec3(2.4, 1.15, 0.42) * pow(s, 46.0) * sparkle + vec3(10.0, 5.6, 2.2) * pow(s, 420.0) * sparkle;","col += vec3(0.85, 0.72, 0.52) * pow(s, 60.0) * sparkle + vec3(9.0, 7.6, 5.4) * pow(s, 500.0) * sparkle * sparkle;")
R("vec4(vec3(0.75, 0.62, 0.60) + hazeColor(vW - cameraPosition) * 0.35,","vec4(vec3(0.62, 0.66, 0.68) + hazeColor(vW - cameraPosition) * 0.25,")
R("vec3(0.13, 0.10, 0.20) + z * 0.16","vec3(0.075, 0.095, 0.11) + z * 0.18")
# ---- cliffs, ground and road from photos
cut("// real photos of asphalt and rock (Poly Haven, CC0)","function earthy(","""// real photos of asphalt, rock and soil (Poly Haven, CC0): colour and relief
const photo = (file, colour) => { const t = loader.load('./tex/' + file); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = PHONE ? 4 : 8; if (colour) t.colorSpace = THREE.SRGBColorSpace; return t; };
const PHOTO = { road: photo('road.jpg', 1), roadN: photo('road_n.jpg'), cliff: photo('cliff.jpg', 1), cliffN: photo('cliff_n.jpg'), ground: photo('ground.jpg', 1), groundN: photo('ground_n.jpg'), rock: photo('rock.jpg', 1) };
function photoreal(material, kind) {
  const before = material.onBeforeCompile;
  material.onBeforeCompile = (sh, r) => {
    before(sh, r);
    Object.assign(sh.uniforms, { uPhoto: LOOK.photo, uRelief: LOOK.relief }, kind === 'road' ? { tA: { value: PHOTO.road }, tAn: { value: PHOTO.roadN } }
      : { tA: { value: PHOTO.cliff }, tAn: { value: PHOTO.cliffN }, tB: { value: PHOTO.ground }, tBn: { value: PHOTO.groundN }, tC: { value: PHOTO.rock } });
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\\nvarying vec2 vRoad;').replace('#include <begin_vertex>', `#include <begin_vertex>\\n${kind === 'road' ? 'vRoad = uv;' : 'vRoad = vec2(0.0);'}`);
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', `#include <common>\\nuniform sampler2D tA, tAn, tB, tBn, tC; uniform float uPhoto, uRelief; varying vec2 vRoad; vec3 bumpWorld = vec3(0.0);
      float cheap(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); vec4 h = fract(sin(vec4(dot(i, vec2(127.1, 311.7)), dot(i + vec2(1, 0), vec2(127.1, 311.7)), dot(i + vec2(0, 1), vec2(127.1, 311.7)), dot(i + 1.0, vec2(127.1, 311.7)))) * 43758.5453); return mix(mix(h.x, h.y, f.x), mix(h.z, h.w, f.x), f.y); }`);
    sh.fragmentShader = kind === 'road'
      ? sh.fragmentShader.replace('#include <roughnessmap_fragment>', `#include <roughnessmap_fragment>
          float far = length(vWp - cameraPosition), x = vRoad.x, al = vRoad.y;
          vec2 uvA = vec2(x, al) * vec2(0.34, 0.25), uvB = vec2(x + 1.7, al) * 0.083;
          { vec3 a = texture2D(tA, uvA).rgb, b = texture2D(tA, uvB).rgb; vec3 c = mix(a, b * 1.05, 0.35 + 0.35 * smoothstep(12.0, 70.0, far));
            float wheel = exp(-pow((abs(abs(x) - 3.0) - 0.85) / 0.42, 2.0)), oil = exp(-pow((abs(x) - 3.0) / 0.5, 2.0));
            float patchy = cheap(vec2(x * 0.45, al * 0.05)), stain = cheap(vec2(x * 1.3, al * 0.17));
            c *= 0.80 + 0.30 * patchy; c *= 1.0 - 0.14 * wheel - 0.12 * oil * stain;
            float seam = 1.0 - smoothstep(0.02, 0.05, abs(x - 0.35 - 0.05 * sin(al * 0.21)));                     // tar between the two lanes
            float cut = step(0.80, cheap(vec2(floor(al / 31.0), 3.0))) * step(0.0, x) * step(8.0, mod(al, 31.0)) * (1.0 - step(17.0, mod(al, 31.0))) * step(1.0, x) * (1.0 - step(5.1, x));
            c *= 1.0 - 0.45 * seam - 0.26 * cut;                                                                     // a repaired patch now and then
            float sand = smoothstep(5.1, 6.7, abs(x) + 0.9 * cheap(vec2(x, al) * vec2(2.0, 0.7)) - 0.4);
            c = mix(c, vec3(0.235, 0.195, 0.145) * (0.6 + 0.8 * a.g * 4.0), sand * 0.75);
            diffuseColor.rgb = mix(vec3(0.16), c * 0.86, uPhoto); roughnessFactor = mix(0.9, 0.80 - 0.16 * wheel - 0.10 * oil * stain + 0.15 * sand, uPhoto); }`)
        .replace('#include <lights_physical_fragment>', `{ vec3 q = texture2D(tAn, uvA).xyz * 2.0 - 1.0, q2 = texture2D(tAn, uvA * 3.1).xyz * 2.0 - 1.0; float k = uRelief / (1.0 + far * 0.05); vec3 al3 = normalize(cross(vec3(0.0, 1.0, 0.0), vec3(1.0, 0.0, 0.0)));
            vec2 g = (q.xy * 0.9 + q2.xy * 0.7) * k; normal = normalize(normal + (viewMatrix * vec4(g.x, 0.0, -g.y, 0.0)).xyz); }
          #include <lights_physical_fragment>`)
      : sh.fragmentShader.replace('#include <lights_lambert_fragment>', `{ vec3 fn = normalize(cross(dFdx(vWp), dFdy(vWp))); fn *= sign(dot(fn, cameraPosition - vWp)); vec3 g = abs(fn); float far = length(vWp - cameraPosition);
            float sel = step(g.z, g.x); vec2 uv = mix(vWp.xy, vWp.zy, sel); uv += 0.35 * vec2(cheap(vWp.xz * 0.09), cheap(uv * 0.07));
            vec3 c1 = texture2D(tA, uv * 0.085).rgb, c2 = texture2D(tA, uv * 0.027 + 0.37).rgb, r1 = texture2D(tC, uv * 0.21).rgb;
            float m = cheap(uv * 0.06 + 4.0); vec3 cliff = mix(c1, c2, 0.45) * (0.62 + 1.1 * r1.g * 2.2);
            cliff = mix(vec3(dot(cliff, vec3(0.33))) * vec3(1.06, 1.0, 0.92), cliff, 0.62); cliff *= 0.72 + 0.6 * m;
            vec3 g1 = texture2D(tB, vWp.xz * 0.16).rgb, g2 = texture2D(tB, vWp.xz * 0.043 + 0.2).rgb; vec3 soil = mix(g1, g2, 0.4) * 1.7;
            soil = mix(soil, soil * vec3(1.35, 1.12, 0.72), smoothstep(0.35, 0.75, cheap(vWp.xz * 0.05)) * 0.8);
            float steep = 1.0 - smoothstep(0.50, 0.80, g.y + (m - 0.5) * 0.25); vec3 c = mix(soil, cliff * 1.25, steep);
            c *= mix(1.0, 0.42, smoothstep(${'-11.5'}, ${'-15.0'}, vWp.y + m * 2.0));                               // wet near the waves
            diffuseColor.rgb = mix(mix(vec3(0.33, 0.36, 0.20), vec3(0.42, 0.33, 0.25), steep), c, uPhoto);
            vec3 q = texture2D(tAn, uv * 0.085).xyz * 2.0 - 1.0, qb = texture2D(tAn, uv * 0.30).xyz * 2.0 - 1.0, q2 = texture2D(tBn, vWp.xz * 0.16).xyz * 2.0 - 1.0; q.xy = q.xy * 1.5 + qb.xy * 0.6;
            vec3 side = mix(vec3(q.x, q.y, 0.0), vec3(0.0, q.y, q.x), sel), flatN = vec3(q2.x, 0.0, -q2.y);
            normal = normalize(normal + (viewMatrix * vec4(mix(flatN * 0.9, side, steep) * uRelief / (1.0 + far * 0.006), 0.0)).xyz); }
          #include <lights_lambert_fragment>`);
  };
  const key = material.customProgramCacheKey; material.customProgramCacheKey = () => key.call(material) + kind;
  return material;
}
""")
# sweep's u runs 0..1; the road shader wants metres from the middle
R("pos.push(p.x + r.x * x, y, p.z + r.z * x); uv.push(k / (P - 1), i * track.step); });","pos.push(p.x + r.x * x, y, p.z + r.z * x); uv.push(x, i * track.step); });")
# worn paint
R("const LINE = earthy(new THREE.MeshStandardMaterial({ color: 0xf1ece2, roughness: 0.5, side: THREE.DoubleSide }), 'vec3(5.0)', 0.18, 0.05);","""const worn = m => { const b = m.onBeforeCompile; m.transparent = true; m.polygonOffset = true; m.polygonOffsetFactor = -2;
  m.onBeforeCompile = sh => { b(sh); Object.assign(sh.uniforms, { tA: { value: PHOTO.road }, uPhoto: LOOK.photo });
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\\nuniform sampler2D tA; uniform float uPhoto;').replace('#include <roughnessmap_fragment>', `#include <roughnessmap_fragment>
      { float g = texture2D(tA, vWp.xz * 0.9).g, big = texture2D(tA, vWp.xz * 0.05).g; float keep = smoothstep(0.02, 0.16, g * 1.4 + 0.10 - (0.20 - big) * 0.5); diffuseColor.rgb *= mix(1.0, 0.72 + g * 1.5, uPhoto); diffuseColor.a = mix(1.0, 0.45 + 0.5 * keep, uPhoto); }`); };
  const k = m.customProgramCacheKey; m.customProgramCacheKey = () => k.call(m) + 'worn'; return m; };
const LINE = worn(earthy(new THREE.MeshStandardMaterial({ color: 0xc9c6bd, roughness: 0.6, side: THREE.DoubleSide }), 'vec3(5.0)', 0.18, 0.05));""")
R("const YELLOW = earthy(new THREE.MeshStandardMaterial({ color: 0xf0a81c, roughness: 0.5, side: THREE.DoubleSide }), 'vec3(5.0)', 0.18, 0.05);","const YELLOW = worn(earthy(new THREE.MeshStandardMaterial({ color: 0xc98a1e, roughness: 0.6, side: THREE.DoubleSide }), 'vec3(5.0)', 0.18, 0.05));")
R("color: 0xc9ccd2, metalness: 0.92, roughness: 0.34, side","color: 0x9a9da1, metalness: 0.85, roughness: 0.46, side")
# ---- plants: photographed from scanned 3D plants (Poly Haven, CC0) on crossed cards
cut("const PINE = new THREE.MeshLambertMaterial","const boulder = (() => {","""const ATLAS = loader.load('./tex/plants.webp'); ATLAS.colorSpace = THREE.SRGBColorSpace; ATLAS.anisotropy = 4;
const PLANTS = [];                                         // every plant mesh, so the film can switch them on
function greenery(tint, sway) {
  const m = new THREE.MeshLambertMaterial({ map: ATLAS, alphaTest: 0.42, side: THREE.DoubleSide, color: tint });
  m.alphaToCoverage = true;
  m.onBeforeCompile = sh => { sh.uniforms.uTime = TIME;
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\\nuniform float uTime;').replace('#include <begin_vertex>', `#include <begin_vertex>
      { float ph = instanceMatrix[3].x * 0.31 + instanceMatrix[3].z * 0.17; transformed.x += position.y * position.y * ${sway.toFixed(3)} * (sin(uTime * 2.1 + ph) + 0.5 * sin(uTime * 5.3 + ph * 2.0)); }`);
    sh.fragmentShader = sh.fragmentShader.replace('#include <normal_fragment_begin>', `#include <normal_fragment_begin>\\n normal = normalize(mix(normal * faceDirection, (viewMatrix * vec4(0.0, 1.0, 0.0, 0.0)).xyz, 0.55));`); };
  return m;
}
function card(u0, v0, u1, v1, aspect, blades) {            // one metre tall, standing on the ground
  const pos = [], uv = [], nor = [], idx = [];
  for (let b = 0; b < blades; b++) {
    const a = b * Math.PI / blades + 0.3 * b, x = Math.cos(a) * aspect / 2, z = Math.sin(a) * aspect / 2, o = pos.length / 3, f = b % 2 ? [u1, u0] : [u0, u1];
    pos.push(-x, 0, -z, x, 0, z, x, 1, z, -x, 1, -z); uv.push(f[0], v0, f[1], v0, f[1], v1, f[0], v1);
    for (let k = 0; k < 4; k++) nor.push(-Math.sin(a), 0, Math.cos(a));
    idx.push(o, o + 1, o + 2, o, o + 2, o + 3);
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx);
  return g;
}
const BUSH = [card(0.002, 0.502, 0.248, 0.998, 1, 3), card(0.252, 0.502, 0.498, 0.998, 1, 3), card(0.502, 0.502, 0.748, 0.998, 1, 3)];
const TREE = [card(0.752, 0.502, 0.998, 0.998, 1, 2), card(0.002, 0.002, 0.248, 0.498, 1, 2)], ALOE = card(0.752, 0.002, 0.998, 0.498, 1, 3), GRASS = card(0.255, 0.004, 0.745, 0.49, 2, 2);
const BUSHES = greenery(0xffffff, 0.03), TREES = greenery(0xf4f4ea, 0.012), GRASSES = greenery(0xffffff, 0.10);
const slope = (i, x) => Math.abs(groundY(i, x + 1) - groundY(i, x - 1));
const sow = (...a) => PLANTS.push(...scatter(...a));
BUSH.forEach((g, n) => {
  sow(g, BUSHES, 150, i => {                               // shrubs along both verges and up the slopes
    const q = rnd(), x = q < 0.33 ? -rnd(8.3, 20) : q < 0.72 ? rnd(8.9, 12.5) : rnd(12, 46), h = q < 0.72 ? rnd(0.6, 1.7) : rnd(1.2, 3.4);
    if (slope(i, x) > (q < 0.72 ? 3.0 : 4.2)) return false;
    dummy.scale.set(h * rnd(0.95, 1.5), h, h * rnd(0.95, 1.5)); dummy.rotation.y = rnd(0, 6.28);
    tone.setHSL(rnd(0.13, 0.24), 0.30, rnd(0.52, 0.86));
    return { x, y: groundY(i, x) - h * 0.10 };
  });
});
TREE.forEach(g => sow(g, TREES, 16, i => {
  const left = rnd() < 0.3, x = left ? -rnd(10, 16) : rnd(13, 50), h = rnd(3.6, 6.6);
  if (slope(i, x) > 3.4) return false;
  dummy.scale.set(h * 1.25, h, h * 1.25); dummy.rotation.y = alongRoad(i) + rnd(-0.5, 0.5);
  tone.setHSL(rnd(0.14, 0.2), 0.2, rnd(0.6, 0.85));
  return { x, y: groundY(i, x) - h * 0.04 };
}));
sow(ALOE, TREES, 7, i => { const x = rnd() < 0.4 ? -rnd(9.5, 14) : rnd(10, 30), h = rnd(2.2, 4.2); if (slope(i, x) > 3) return false; dummy.scale.set(h, h, h); dummy.rotation.y = rnd(0, 6.28); return { x, y: groundY(i, x) - 0.12 }; });

""")
R("    coast.add(m);\n  }\n}\nconst alongRoad","    coast.add(m);\n    made.push(m);\n  }\n  return made;\n}\nconst alongRoad")
R("function scatter(geometry, material, perChunk, place, shadow = true) {\n","function scatter(geometry, material, perChunk, place, shadow = true) {\n  const made = [];\n")
cut("const boulder = (() => {","scatter(boulder, LAND, 6, i => {","""// boulders: two scanned rocks (Poly Haven, CC0), made light enough for a phone
const rockModel = async file => { let m; const g = await new GLTFLoader().loadAsync('./tex/' + file); g.scene.updateMatrixWorld(true); g.scene.traverse(o => { if (o.isMesh) m = o; });
  const geo = m.geometry.clone().applyMatrix4(m.matrixWorld); geo.computeBoundingSphere(); const b = geo.boundingSphere; geo.translate(-b.center.x, -b.center.y, -b.center.z); geo.scale(1.25 / b.radius, 1.25 / b.radius, 1.25 / b.radius);
  m.material.metalness = 0; m.material.envMapIntensity = 0.5; m.material.color.setRGB(1.05, 0.98, 0.9); return [geo, m.material]; };
const ROCKS = await Promise.all([rockModel('rock04.glb'), rockModel('rock05.glb')]);
for (const [geo, mat] of ROCKS) scatter(geo, mat, 30, i => {
  const left = rnd() < 0.5, x = left ? -rnd(8.6, 30) : rnd(9.0, 13.5), s = left ? rnd(0.4, 2.4) * (x > -10 ? 0.4 : 1) : rnd(0.2, 1.3);
  dummy.scale.set(s * rnd(0.8, 1.4), s * rnd(0.6, 1.1), s * rnd(0.8, 1.4));
  dummy.rotation.set(rnd(-0.4, 0.4), rnd(0, 6.28), rnd(-0.4, 0.4));
  tone.setScalar(rnd(0.7, 1.0));
  return { x, y: groundY(i, x) + s * 0.12 };
});
""")
R("scatter(boulder, LAND, 6, i => {","scatter(ROCKS[0][0], ROCKS[0][1], 6, i => {")
cut("const tuft = (() => {","// ---------- surf along the shore","""sow(GRASS, GRASSES, 560, i => {                             // rough grass right up to the tarmac
  const near = rnd() < 0.62, x = (rnd() < 0.5 ? -1 : 1) * (near ? rnd(7.15, 9.2) : rnd(9, 15)), h = near ? rnd(0.22, 0.62) : rnd(0.4, 0.95);
  if (slope(i, x) > 4) return false;
  dummy.scale.set(h * rnd(0.9, 1.5), h, h * rnd(0.9, 1.5)); dummy.rotation.y = alongRoad(i) + rnd(-0.8, 0.8);
  const dry = rnd(); tone.setRGB(1.0 + dry * 0.75, 0.92 + dry * 0.32, 0.72 + dry * 0.10).multiplyScalar(rnd(0.62, 1.0));
  return { x, y: groundY(i, x) - 0.03 };
}, false);

""")
cut("function pine(tiers, spread) {","const ATLAS","")
R("import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';","import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';")
# dust and glow: daylight does not glow orange
R("vec3(0.34, 0.24, 0.20) + hazeColor(vD) * 0.62","vec3(0.30, 0.27, 0.22) + hazeColor(vD) * 0.35")
R("r.sparkDebt += touch * 150 * dt;","r.sparkDebt += touch * 60 * dt;")
open('/home/claude/g3/p1.html','w').write(s)
open('/home/claude/aisignaldaily.github.io/builds/moto-race/index.html','w').write(s)
