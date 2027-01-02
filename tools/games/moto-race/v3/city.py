# ===== the city: brick and concrete, real rooms behind the windows, street light instead of cartoon neon =====
i=s.index("plant(buildings, new THREE.BoxGeometry(1, 1, 1)");j=s.index("}), ['aInfo']);",i)
s=s[:i]+r"""plant(buildings, new THREE.BoxGeometry(1, 1, 1).translate(0, 0.5, 0), new THREE.ShaderMaterial({
  uniforms: { uTime: TIME, tBrick: { value: photo('brick.jpg', 1) }, tWall: { value: photo('wall.jpg', 1) } },
  vertexShader: `attribute vec4 aInfo; flat varying vec4 vInfo; flat varying vec3 vN, vDim; varying vec3 vW, vM, vV;
    void main(){ vInfo = aInfo; vN = normal; vDim = vec3(length(instanceMatrix[0].xyz), length(instanceMatrix[1].xyz), length(instanceMatrix[2].xyz)); vM = position * vDim;
      vec4 w = modelMatrix * instanceMatrix * vec4(position, 1.0); vW = w.xyz; vec3 e = vW - cameraPosition;
      vV = vec3(dot(e, instanceMatrix[0].xyz) / vDim.x, dot(e, instanceMatrix[1].xyz) / vDim.y, dot(e, instanceMatrix[2].xyz) / vDim.z); gl_Position = projectionMatrix * viewMatrix * w; }`,
  fragmentShader: `uniform float uTime; uniform sampler2D tBrick, tWall; flat varying vec4 vInfo; flat varying vec3 vN, vDim; varying vec3 vW, vM, vV; ${GL_NOISE} ${GL_CITY}
    // look through a window into a small furnished room; p is inside the pane, r points into the building
    vec3 room(vec2 p, vec2 size, vec3 r, float h, float deep, float shop){
      vec3 inv = 1.0 / max(abs(r), vec3(1e-4)); vec2 wall = mix(p, size - p, step(0.0, r.xy)); float tx = wall.x * inv.x, ty = wall.y * inv.y, tz = deep * inv.z, t = min(min(tx, ty), tz);
      vec3 q = vec3(p, 0.0) + r * t; vec3 paint = mix(vec3(0.62, 0.52, 0.42), vec3(0.45, 0.50, 0.52), fract(h * 7.3)); paint = mix(paint, vec3(0.60, 0.40, 0.32), step(0.8, fract(h * 13.1)));
      vec3 warm = mix(vec3(1.0, 0.66, 0.36), vec3(0.86, 0.92, 1.0), step(0.62, fract(h * 5.7)));
      vec3 lampAt = vec3(size.x * (0.3 + 0.4 * h), size.y * 0.94, deep * 0.5); float near = length(q - lampAt); float light = 1.5 / (0.5 + near * near * 0.42);
      vec3 c = paint; if (t == ty) c = r.y > 0.0 ? vec3(0.75) : vec3(0.26, 0.18, 0.12);
      if (t == tz) { float shelf = step(0.10, fract(q.y * 1.35)), item = h21(vec2(floor(q.x * 5.0), floor(q.y * 1.35)) + h * 31.0);
        vec3 goods = mix(vec3(0.5, 0.35, 0.25), vec3(0.28, 0.36, 0.42), item) * (0.45 + 0.9 * item); c = mix(c * (0.75 + 0.25 * step(0.35, vn(q.xy * 1.4 + h * 9.0))), goods * mix(0.35, 1.0, shelf), max(shop, step(0.7, fract(h * 3.9)) * 0.8)); }
      float furn = smoothstep(0.02, 0.06, vn(vec2(q.x * 1.1 + h * 20.0, q.z * 0.8)) * 1.3 - q.y * 0.55) * step(t, tz + 1.0); c = mix(c, c * 0.25, furn * 0.85);
      vec3 lit = c * warm * light; if (t == ty && r.y > 0.0) lit += warm * 5.0 * (1.0 - smoothstep(0.10, 0.28, length(q.xz - lampAt.xz)));
      return lit;
    }
    void main(){
      float seed = vInfo.x, y = vM.y; bool onX = abs(vN.x) > 0.5; vec2 uv = vec2(onX ? vM.z : vM.x, y); float half_ = 0.5 * (onX ? vDim.z : vDim.x), dist = length(vV);
      vec3 col = vec3(0.012, 0.014, 0.020);
      if (vN.y < 0.5) {
        vec3 r = vV / dist; r = vec3(onX ? r.z : r.x, r.y, abs(onX ? r.x : r.z));
        bool brick = fract(seed * 0.37) > 0.45; vec3 skin = brick ? texture2D(tBrick, uv * 0.33).rgb : texture2D(tWall, uv * 0.14).rgb; skin = mix(skin, vec3(dot(skin, vec3(0.33))), 0.35) * mix(0.55, 1.0, fract(seed * 0.71));
        skin *= 0.65 + 0.5 * vn(uv * vec2(0.5, 0.07) + seed);                                             // rain stains
        vec3 street = vec3(1.0, 0.70, 0.42) * 0.55 * exp(-pow((y - 5.0) / 7.5, 2.0)) * (0.35 + 0.65 * vn(vW.xz * 0.12)) + mix(vec3(0.9, 0.25, 0.45), vec3(0.2, 0.55, 0.9), smoothstep(0.35, 0.65, vn(vW.xz * 0.035))) * 0.14 * exp(-max(y, 0.0) / 10.0);
        vec3 sky = vec3(0.035, 0.042, 0.062);
        vec2 size = vec2(1.45 + 1.1 * vInfo.z, 3.15), c = uv / size + vec2(seed, 0.0), id = floor(c), f = fract(c), aa = fwidth(c) + 0.004; float blur = smoothstep(0.35, 0.95, max(aa.x, aa.y));
        vec2 lo = vec2(0.17, 0.24), hi = vec2(0.83, 0.84); if (vInfo.w > 0.72) { lo.x = 0.03; hi.x = 0.97; }
        vec2 in2 = smoothstep(lo - aa, lo + aa, f) * (1.0 - smoothstep(hi - aa, hi + aa, f)); float win = in2.x * in2.y;
        vec2 fr = smoothstep(lo + 0.035, lo + 0.035 + aa, f) * (1.0 - smoothstep(hi - 0.035 - aa, hi - 0.035, f)); float pane = fr.x * fr.y * (1.0 - (1.0 - smoothstep(0.010, 0.012 + aa.x, abs(f.x - 0.5))) * step(vInfo.w, 0.72));
        float sill = smoothstep(lo.y - 0.06, lo.y - 0.05, f.y) * (1.0 - step(lo.y, f.y)) * smoothstep(lo.x - 0.05, lo.x - 0.04, f.x) * (1.0 - smoothstep(hi.x + 0.04, hi.x + 0.05, f.x));
        float h = h21(id + seed * 3.7), lit = max(step(0.74, h), step(0.90, h21(vec2(id.y, seed))) * step(0.25, h));
        col = skin * (sky + street) * (1.0 + 0.9 * sill) * (1.0 - 0.45 * win);
        vec3 glass = mix(vec3(0.035, 0.045, 0.070), vec3(0.09, 0.08, 0.10), vn(vec2(uv.x * 0.2 + r.x * 3.0, uv.y * 0.15 + r.y * 3.0))) * (0.5 + 1.5 * pow(1.0 - r.z, 3.0));
        vec3 inside = vec3(0.0); if (lit > 0.5 && blur < 0.98) { inside = room((f - lo) * size, (hi - lo) * size, r, h, 3.4, 0.0) * (0.22 + 0.55 * h21(id * 1.7 + 4.0)); float blind = step(0.55, fract(h * 17.0)) * step(f.y, hi.y) * step(hi.y - (hi.y - lo.y) * fract(h * 29.0), f.y); inside = mix(inside, vec3(0.80, 0.62, 0.42) * 0.30, blind * 0.85); }
        col = mix(col, mix(glass + inside, skin * 0.10, 1.0 - pane), win * (1.0 - blur)); col = mix(col, skin * (sky + street) * 0.8 + vec3(0.9, 0.66, 0.44) * 0.055, blur);
        float top = vDim.y - y; col = mix(col, skin * (sky * 1.6 + street), step(top, 0.9) * (1.0 - blur)); col *= 1.0 - 0.5 * smoothstep(0.25, 0.0, abs(top - 1.0));
        if (vInfo.y > 0.5 && y < 5.0) {                              // shop fronts
          float w = 4.6, bay = uv.x / w + seed, b = floor(bay), fb = fract(bay), hb = h21(vec2(b, seed)), ax = fwidth(bay) + 0.002;
          float paneS = smoothstep(0.055, 0.055 + ax, fb) * (1.0 - smoothstep(0.945 - ax, 0.945, fb)) * smoothstep(0.50, 0.56, y) * (1.0 - smoothstep(3.30, 3.36, y)) * (1.0 - (1.0 - smoothstep(0.006, 0.008 + ax, abs(fb - 0.5))));
          vec3 pier = skin * (street * 1.3 + sky); pier = mix(pier, vec3(0.05, 0.055, 0.06) * (street * 2.0 + 0.4), step(0.0, y - 3.36) * step(y, 4.35));   // the sign board above the glass
          float open = step(0.30, hb); vec3 shop = open > 0.5 ? room(vec2(fb * w, y - 0.5), vec2(w, 2.86), r, hb, 5.0, 1.0) * 1.15 : vec3(0.035) * (0.6 + 0.4 * sin(y * 40.0)) * (street * 6.0 + 0.5);   // closed ones have a shutter
          shop += glass * 0.7; col = mix(pier, shop, paneS);
          vec2 sg = vec2(fb * 9.0, (y - 3.55) * 1.55); float letters = step(0.30, h21(vec2(floor(sg.x * 1.9) + b * 7.0, 1.0))) * step(0.22, fract(sg.x * 1.9)) * step(1.3, sg.x) * step(sg.x, 7.7) * step(0.15, sg.y) * step(sg.y, 0.85);
          col += mix(vec3(1.0, 0.86, 0.66), neon(hb * 5.0), 0.35) * letters * open * 1.15;
          col *= 0.55 + 0.45 * smoothstep(0.0, 0.5, y);
        }
      } else col += vec3(0.03, 0.03, 0.04) * (0.5 + vn(vW.xz * 0.4));
      gl_FragColor = vec4(cityFog(col, vW - cameraPosition), 1.0);
    }`
"""+s[j:]
R("return mix(vec3(0.150, 0.058, 0.190), vec3(0.030, 0.045, 0.105), smoothstep(0.0, 0.55, h)); }","return mix(vec3(0.105, 0.082, 0.085), vec3(0.018, 0.026, 0.046), smoothstep(0.0, 0.50, h)); }")
R("float power = 3.6 + 0.35 * sin","float power = 2.5 + 0.2 * sin")
R("if (rnd() < 0.8) { const tall","if (rnd() < 0.42) { const tall"); R("if (rnd() < 0.7) { const ww = Math.min(w * 0.62","if (rnd() < 0.34) { const ww = Math.min(w * 0.62"); R("if (rnd() < 0.4 && h < 48)","if (rnd() < 0.15 && h < 48)")
R("vec3(0.16, 0.05, 0.17), vec3(0.03, 0.08, 0.15)","vec3(0.10, 0.075, 0.07), vec3(0.035, 0.05, 0.075)")
R("vec3 light = vec3(0.15, 0.08, 0.21) + vec3(1.5, 1.12, 0.78)","vec3 light = vec3(0.10, 0.09, 0.11) + vec3(2.1, 1.5, 0.95)")
R("light += mix(vec3(1.0, 0.14, 0.62), vec3(0.08, 0.62, 1.0), smoothstep(0.35, 0.65, vn(vec2(s * 0.06, x < 0.0 ? 3.5 : 11.5)))) * 0.75","light += mix(vec3(0.9, 0.35, 0.40), vec3(0.25, 0.50, 0.85), smoothstep(0.35, 0.65, vn(vec2(s * 0.06, x < 0.0 ? 3.5 : 11.5)))) * 0.38")
R("float grain = vn(p * 23.0) * 0.6 + vn(p * 3.0) * 0.4;","float grain = clamp(texture2D(tAsphalt, vec2(x, s) * vec2(0.34, 0.25)).g * 4.5, 0.0, 1.6) * 0.75 + vn(p * 3.0) * 0.35;")
R("uniform sampler2D tMirror;","uniform sampler2D tMirror, tAsphalt;"); R("tMirror: { value: mirrorTarget.texture },","tMirror: { value: mirrorTarget.texture }, tAsphalt: { value: PHOTO.road },")
R("vec3(1.4, 0.30, 1.1), smoothstep(55.0","vec3(1.5, 0.95, 0.55), smoothstep(55.0")
R("new THREE.Color(0.34, 0.12, 0.42)","new THREE.Color(0.16, 0.13, 0.13)")
R("hemi.color.set(night ? 0x6f7dd0","hemi.color.set(night ? 0x8f9ab8"); R("hemi.groundColor.set(night ? 0x5a2350","hemi.groundColor.set(night ? 0x5a4636")
R("lit(n[0] * 7, n[1] * 7, n[2] * 7, 1.1, 4.5, 1.1, x, 3.4, z);","lit(1.2 + n[0] * 2.2, 1.0 + n[1] * 2.2, 0.8 + n[2] * 2.2, 1.1, 4.5, 1.1, x, 3.4, z);")
R("else l.color.setRGB(p[0] + (q[0] - p[0]) * m, p[1] + (q[1] - p[1]) * m, p[2] + (q[2] - p[2]) * m);","else l.color.setRGB(0.55 + 0.45 * (p[0] + (q[0] - p[0]) * m), 0.42 + 0.40 * (p[1] + (q[1] - p[1]) * m), 0.30 + 0.45 * (p[2] + (q[2] - p[2]) * m));")
# ===== helmet sits on the neck =====
R("head.position.set(0, 1.335, -0.36);","head.position.set(0, HUMAN ? 1.375 : 1.335, HUMAN ? -0.262 : -0.36);")
R("p4 = place(V(0, 1.30, -0.235));","p4 = place(V(0, 1.335, -0.185));")
R("const HS = [0.128, 0.138, 0.162];","const HS = HUMAN ? [0.122, 0.134, 0.152] : [0.128, 0.138, 0.162];")
