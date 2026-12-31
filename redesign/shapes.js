// The 3D object of each license group: a shop, a box of popcorn, a pylon sign, a traffic cone, a burger and a stack of gears.
// Each is built here from rings of points, in as many pieces as the group has licenses, so it can come apart with one piece beside each name.
// Used by the homepage (home.js) and the license pages (page.js): const view = Shapes(canvas); view.draw({...}).
// The points are worked out in a worker (this same file, loaded a second time), so the page never stops for them. draw() does nothing until its object has arrived.
{
  const TAU = Math.PI * 2, mix = (a, b, k) => a + (b - a) * k, hex = (c) => [1, 3, 5].map((i) => (parseInt(c.slice(i, i + 2), 16) / 255) ** 2.2);
  const circle = (t) => [Math.cos(t), Math.sin(t)];
  const block = (w, d, p = 9) => (t) => { const c = Math.cos(t), s = Math.sin(t); return [Math.sign(c) * Math.abs(c) ** (2 / p) * w / 2, Math.sign(s) * Math.abs(s) ** (2 / p) * d / 2]; };
  // A rectangle with small round corners, five points to a corner (20 around).
  const slab = (w, d, q) => { const at = (i) => { const k = ((i % 20) + 20) % 20, c = Math.floor(k / 5), a = (c + (k % 5) / 4) * Math.PI / 2, sx = c === 0 || c === 3 ? 1 : -1, sz = c < 2 ? 1 : -1; return [sx * (w / 2 - q) + Math.cos(a) * q, sz * (d / 2 - q) + Math.sin(a) * q]; };
    return (t) => { const i = (t / TAU) * 20, f = Math.floor(i + 1e-6), k = Math.max(0, i - f), a = at(f), b = at(f + 1); return [mix(a[0], b[0], k), mix(a[1], b[1], k)]; }; };
  const gear = (n, deep) => (t) => { const r = 1 - deep * (0.5 - Math.max(-0.5, Math.min(0.5, Math.cos(t * n) * 1.7))); return [Math.cos(t) * r, Math.sin(t) * r]; };

  // One object: solids added ring by ring. o: zone (which piece), color, gloss, x/y/z (place), n (points around), lift(t, ring) for wavy edges, open (no end caps), taper(y) for walls that lean.
  const model = (pieces, tilt, fill, spin) => {
    const v = [], low = Array(pieces).fill(9), high = Array(pieces).fill(-9), wide = Array(pieces).fill(0);
    const add = (rings, shape, o) => {
      const n = o.n || 72, c = hex(o.color), g = o.gloss ?? 0.6, z = o.zone, dx = o.x || 0, dy = o.y || 0, dz = o.z || 0;
      const at = (j, i) => { const t = (i / n) * TAU, [y, r] = rings[j], [px, pz] = shape(t); const k = o.taper ? o.taper(y + dy) : 1; return [(px * r + dx) * k, y + dy + (o.lift ? o.lift(t, j) : 0), (pz * r + dz) * k]; };
      const cross = (a, b, d) => { const u = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], w = [d[0] - a[0], d[1] - a[1], d[2] - a[2]], q = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]], l = Math.hypot(...q) || 1; return q.map((k) => k / l); };
      // A band’s own direction at a point; neighbouring bands are blended when they meet softly, and stay sharp when they meet at an edge.
      const face = (j, i) => { const a = at(j, i - 0.5), b = at(j, i + 0.5), d = at(j + 1, i), e = at(j, i), wide = Math.hypot(b[0] - a[0], b[2] - a[2]) > 1e-6; return wide ? cross(e, d, [e[0] + b[0] - a[0], e[1] + b[1] - a[1], e[2] + b[2] - a[2]]) : cross(at(j + 1, i - 0.5), at(j, i), at(j + 1, i + 0.5)).map((k) => -k); };
      const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], blend = (a, b) => { if (dot(a, b) < 0.72) return a; const s = [a[0] + b[0], a[1] + b[1], a[2] + b[2]], l = Math.hypot(...s) || 1; return s.map((k) => k / l); };
      const put = (p, m) => { v.push(...p, ...m, ...c, g, z); low[z] = Math.min(low[z], p[1]); high[z] = Math.max(high[z], p[1]); wide[z] = Math.max(wide[z], Math.abs(p[0])); };
      for (let j = 0; j < rings.length - 1; j++) {
        const F = [], P0 = [], P1 = [];
        for (let i = 0; i <= n; i++) { const f = face(j, i), a = j ? blend(f, face(j - 1, i)) : f, b = j < rings.length - 2 ? blend(f, face(j + 1, i)) : f; F.push([a, b]); P0.push(at(j, i)); P1.push(at(j + 1, i)); }
        for (let i = 0; i < n; i++) { put(P0[i], F[i][0]); put(P1[i], F[i][1]); put(P1[i + 1], F[i + 1][1]); put(P0[i], F[i][0]); put(P1[i + 1], F[i + 1][1]); put(P0[i + 1], F[i + 1][0]); }
      }
      if (!o.open) for (const [j, s] of [[0, -1], [rings.length - 1, 1]]) if (rings[j][1] > 1e-4) for (let i = 0; i < n; i++) { const m = [0, s, 0], k = o.taper ? o.taper(rings[j][0] + dy) : 1; put([dx * k, rings[j][0] + dy, dz * k], m); put(at(j, i), m); put(at(j, i + 1), m); }
    };
    // A box with softened edges: width, height, depth, standing on y.
    const box = (w, h, d, o) => { const e = Math.min(o.edge ?? 0.007, h / 3, Math.min(w, d) / 5), k = 1 - e / Math.max(w, d) * 1.6; add([[0, k], [e, 1], [h - e, 1], [h, k]], slab(w, d, Math.min(o.p ? 0.03 : 0.012, Math.min(w, d) / 2.4)), { ...o, n: 20 }); };
    const ball = (r, squash, o) => add(Array.from({ length: 9 }, (_, i) => { const a = (i / 8 - 0.5) * Math.PI; return [Math.sin(a) * r * squash, Math.cos(a) * r]; }), circle, { n: 20, ...o });
    return { v, low, high, wide, add, box, ball, pieces, tilt, fill, spin };
  };

  const SHAPES = {
    // Business premises: a shop with an awning, four floors and a roof. Six pieces.
    premises() {
      const m = model(6, 0.2, 1, 0), W = 0.46, D = 0.36, wall = '#DDE8F5', glass = '#0E3FA8', trim = '#1D5FD0';
      m.box(W + 0.05, 0.022, D + 0.07, { zone: 0, color: '#8FA9CC', y: 0 });
      m.box(W, 0.2, D, { zone: 0, color: wall, y: 0.022 });
      m.box(0.13, 0.135, 0.012, { zone: 0, color: glass, gloss: 1, x: -0.12, y: 0.045, z: D / 2 }); m.box(0.2, 0.105, 0.012, { zone: 0, color: glass, gloss: 1, x: 0.08, y: 0.075, z: D / 2 });
      for (let i = 0; i < 7; i++) m.add([[0.158, 1], [0.163, 1]], (t) => { const [x, z] = block(W / 7, 0.13)(t); return [x, z]; }, { zone: 0, color: i % 2 ? '#F4F8FF' : '#E2A93A', n: 24, x: (i - 3) * (W / 7), z: D / 2 + 0.06, lift: (t) => -Math.sin(t) * 0.035 });
      for (let f = 1; f < 5; f++) {
        const y = 0.222 + (f - 1) * 0.142;
        m.box(W + 0.018, 0.018, D + 0.018, { zone: f, color: '#AFC5E3', y }); m.box(W, 0.124, D, { zone: f, color: wall, y: y + 0.018 });
        for (const x of [-0.145, 0, 0.145]) { m.box(0.105, 0.078, 0.012, { zone: f, color: glass, gloss: 1, x, y: y + 0.044, z: D / 2 }); m.box(0.115, 0.01, 0.028, { zone: f, color: trim, x, y: y + 0.034, z: D / 2 }); }
        for (const z of [-0.08, 0.08]) for (const s of [-1, 1]) m.box(0.012, 0.078, 0.095, { zone: f, color: glass, gloss: 1, x: s * W / 2, y: y + 0.044, z });
      }
      m.box(W + 0.05, 0.03, D + 0.05, { zone: 5, color: trim, y: 0.79 }); m.box(W, 0.045, D, { zone: 5, color: wall, y: 0.82 }); m.box(0.3, 0.075, 0.03, { zone: 5, color: '#E2A93A', y: 0.862, z: D / 2 - 0.04 }); m.box(0.1, 0.055, 0.1, { zone: 5, color: '#AFC5E3', x: 0.13, y: 0.862, z: -0.08 });
      return m;
    },
    // Food, drink and entertainment: a box of popcorn. Four pieces: three parts of the striped box and the popcorn.
    fnb() {
      const m = model(4, 0.2, 1, 0), W = 0.44, D = 0.32, red = '#C4202E', cream = '#FFF6E2', taper = (y) => mix(0.78, 1, y / 0.62);
      const stripes = (z, y0, y1, round) => {
        m.add([[y0, 1], [y1, 1]], slab(W - 0.012, D - 0.012, 0.004), { zone: z, color: '#8E1420', gloss: 0.3, taper, n: 20 });
        const slat = (w, x, zz, c, turn) => { const top = round ? Array.from({ length: 6 }, (_, i) => { const a = (i + 1) / 6 * Math.PI / 2; return [y1 + Math.sin(a) * w * 0.5, Math.max(0.02, Math.cos(a))]; }) : [];
          m.add([[y0, 1], [y1, 1], ...top], turn ? slab(0.014, w, 0.003) : slab(w, 0.014, 0.003), { zone: z, color: c, gloss: 0.55, taper, n: 20, x, z: zz }); };
        for (let i = 0; i < 9; i++) for (const s of [-1, 1]) slat(W / 9, (i - 4) * (W / 9), s * D / 2, i % 2 ? cream : red);
        for (let i = 0; i < 7; i++) for (const s of [-1, 1]) slat(D / 7, s * W / 2, (i - 3) * (D / 7), i % 2 ? cream : red, true);
      };
      stripes(0, 0, 0.17); stripes(1, 0.176, 0.446); stripes(2, 0.452, 0.6, true);
      // The gold label on the front: an oval standing upright, made of thin slices.
      for (const s of [1, -1]) m.add(Array.from({ length: 13 }, (_, i) => { const a = (i / 12 - 0.5) * Math.PI; return [0.311 + Math.sin(a) * 0.098, Math.max(0.02, Math.cos(a))]; }), slab(0.27, 0.012, 0.004), { zone: 1, color: '#EDB043', gloss: 0.7, taper, n: 20, z: s * (D / 2 + 0.012) });
      // Popcorn: each piece is a few round puffs, some with a toasted side.
      const puff = (x, y, z, k, i) => { [[0, 0, 0, 1], [0.85, 0.2, 0.25, 0.82], [-0.72, 0.32, 0.3, 0.86], [0.1, 0.85, -0.1, 0.9], [0.1, 0.1, 0.85, 0.8], [-0.2, -0.3, -0.7, 0.8]].forEach(([a, b, c, r], j) => { const t = i * 1.9, q = 0.036 * k; m.ball(q * r, 1, { zone: 3, color: j === (i % 6) ? '#E9A02E' : j % 3 ? '#FFDFA0' : '#FFEDC4', gloss: 0.3, n: 14, x: x + (a * Math.cos(t) - c * Math.sin(t)) * q, y: y + b * q, z: z + (a * Math.sin(t) + c * Math.cos(t)) * q }); }); };
      for (let i = 0; i < 34; i++) { const a = i * 2.4, q = Math.sqrt((i + 0.4) / 34); puff(Math.cos(a) * q * 0.2, 0.645 + (1 - q * q) * 0.14 + (i % 3) * 0.008, Math.sin(a) * q * 0.135, 0.95 + (i % 4) * 0.09, i); }
      puff(-0.16, 0.86, 0.03, 0.95, 3); puff(0.15, 0.9, -0.02, 0.9, 8);
      return m;
    },
    // Signboards and advertising: a pylon with four lit panels on a base. Five pieces.
    signs() {
      const m = model(5, 0.14, 1, 0), steel = '#8EA6C9';
      m.box(0.42, 0.045, 0.22, { zone: 0, color: '#5E78A3', y: 0 }); const post = (z, y, h) => { for (const x of [-0.13, 0.13]) m.add([[y, 1], [y + h, 1]], (t) => circle(t).map((k) => k * 0.017), { zone: z, color: steel, gloss: 0.9, n: 24, x }); };
      post(0, 0.045, 0.15);
      [[0.36, 0.15, '#F5F9FF'], [0.44, 0.17, '#2C74E8'], [0.36, 0.15, '#F5F9FF'], [0.48, 0.2, '#EDB43F']].reduce((y, [w, h, c], i) => {
        const z = i + 1; m.box(w, h, 0.085, { zone: z, color: '#16357F', gloss: 0.8, y });
        for (const s of [1, -1]) m.box(w - 0.034, h - 0.034, 0.012, { zone: z, color: c, gloss: 0.35, y: y + 0.017, z: s * 0.043 });
        const ink = i % 2 ? '#FFFFFF' : '#1D5FD0'; for (const s of [1, -1]) { m.box(w * 0.5, 0.022, 0.008, { zone: z, color: i === 3 ? '#0B2A78' : ink, x: 0, y: y + h * 0.54, z: s * 0.052 }); m.box(w * 0.32, 0.013, 0.008, { zone: z, color: i === 3 ? '#0B2A78' : ink, x: 0, y: y + h * 0.3, z: s * 0.052 }); }
        if (i < 3) post(z, y + h, 0.025); return y + h + 0.025;
      }, 0.195);
      return m;
    },
    // Building and road works: a traffic cone. Five pieces.
    works() {
      const m = model(5, 0.2, 1, 1), o = '#F0641E', w = '#F7FAFF', r = (y) => mix(0.188, 0.03, (y - 0.05) / 0.86);
      m.box(0.5, 0.045, 0.5, { zone: 0, color: '#D9500F', gloss: 0.35, p: 9, edge: 0.014 }); m.add([[0.045, 0.215], [0.062, 0.196], [0.12, r(0.12)]], circle, { zone: 0, color: o });
      [[0.128, 0.32, w], [0.328, 0.5, o], [0.508, 0.68, w], [0.688, 0.93, o]].forEach(([a, b, c], i) => m.add(i === 3 ? [[a, r(a)], [0.9, r(0.9)], [0.922, r(0.9) * 0.86], [b, r(0.9) * 0.5]] : [[a, r(a)], [b, r(b)]], circle, { zone: i + 1, color: c, gloss: c === w ? 0.85 : 0.5 }));
      return m;
    },
    // Food and other safety: a burger. Nine pieces.
    trade() {
      const m = model(9, 0.24, 0.9, 1), bun = '#D98A35', leaf = '#4FA82E', R = 0.27, wavy = (n, h) => (t, j) => Math.sin(t * n) * h * (j ? 1 : 0.8) + Math.sin(t * (n - 4) + 1) * h * 0.5;
      m.add([[0, R * 0.86], [0.012, R * 0.97], [0.04, R], [0.064, R * 0.97]], circle, { zone: 0, color: bun, gloss: 0.35 }); m.add([[0.064, R * 0.95], [0.068, R * 0.94]], circle, { zone: 0, color: '#F4D79C', gloss: 0.1 });
      const lettuce = (z, y) => m.add([[y, 0.2], [y + 0.004, R * 1.12], [y + 0.012, R * 1.13], [y + 0.018, 0.2]], (t) => circle(t).map((k) => k * (1 + 0.05 * Math.sin(t * 9))), { zone: z, color: leaf, gloss: 0.4, n: 144, lift: wavy(13, 0.011) });
      const patty = (z, y) => m.add([[y, R * 0.92], [y + 0.012, R * 1.02], [y + 0.042, R * 1.02], [y + 0.055, R * 0.93]], (t) => circle(t).map((k) => k * (1 + 0.012 * Math.sin(t * 17) + 0.01 * Math.sin(t * 29))), { zone: z, color: '#6A3216', gloss: 0.3, n: 144 });
      const cheese = (z, y) => m.add([[y, 1], [y + 0.013, 1]], block(R * 1.93, R * 1.93, 7), { zone: z, color: '#F6B22E', gloss: 0.55, n: 96, lift: (t) => -0.034 * Math.max(0, Math.hypot(...block(2, 2, 7)(t)) - 1.02) });
      lettuce(1, 0.088); patty(2, 0.118); cheese(3, 0.182);
      for (let i = 0; i < 3; i++) { const a = (i / 3) * TAU + 0.5; m.add([[0.204, 0.112], [0.208, 0.119], [0.224, 0.119], [0.228, 0.112]], circle, { zone: 4, color: '#D93A2B', gloss: 0.8, n: 48, x: Math.cos(a) * 0.135, z: Math.sin(a) * 0.135 }); m.add([[0.228, 0.1], [0.2295, 0.1]], circle, { zone: 4, color: '#F0705C', gloss: 0.8, n: 48, x: Math.cos(a) * 0.135, z: Math.sin(a) * 0.135 }); }
      patty(5, 0.238);
      for (const [q, k] of [[0.235, 0.03], [0.175, 0.026], [0.115, 0.024]]) m.add([[0.302, q], [0.318, q], [0.318, q - k], [0.302, q - k]], circle, { zone: 6, color: '#EBD9F5', gloss: 0.6, open: true });
      lettuce(7, 0.336);
      m.add([[0.362, R * 0.95], [0.366, R * 0.98]], circle, { zone: 8, color: '#F4D79C', gloss: 0.1 }); m.add([[0.366, R * 0.98], [0.385, R * 1.03], [0.415, R * 1.02], [0.45, R * 0.93], [0.482, R * 0.76], [0.505, R * 0.52], [0.517, R * 0.26], [0.521, 0.001]], circle, { zone: 8, color: bun, gloss: 0.55 });
      for (let i = 0; i < 26; i++) { const a = i * 2.4, q = Math.sqrt((i + 0.6) / 26) * 0.76, y = 0.521 - 0.082 * q * q - 0.03 * q ** 6; m.ball(0.0085, 0.6, { zone: 8, color: '#FFF3D2', gloss: 0.3, n: 10, x: Math.cos(a) * q * R, z: Math.sin(a) * q * R, y }); }
      return m;
    },
    // Industry compliance: gears that turn against each other on one shaft. Seven pieces.
    industry() {
      const m = model(7, 0.26, 1, 2), steel = ['#4C86E6', '#C9D9F0', '#2A62CC', '#E2A93A', '#5C93EC', '#C9D9F0', '#2A62CC'], size = [0.25, 0.19, 0.24, 0.155, 0.225, 0.175, 0.205];
      size.forEach((q, i) => {
        const y = i * 0.118, n = Math.round(q * 72), c = steel[i];
        m.add([[y, q * 0.965], [y + 0.006, q], [y + 0.062, q], [y + 0.068, q * 0.965]], gear(n, 0.15), { zone: i, color: c, gloss: 0.9, n: n * 14 });
        m.add([[y + 0.068, q * 0.62], [y + 0.074, q * 0.6]], circle, { zone: i, color: '#123A92', gloss: 0.7 }); m.add([[y + 0.07, 0.066], [y + 0.088, 0.06]], circle, { zone: i, color: c, gloss: 0.9 }); m.add([[y + 0.08, 0.03], [y + 0.118, 0.03]], circle, { zone: i, color: '#E8F0FC', gloss: 1, n: 32 });
        for (let k = 0; k < 6; k++) m.add([[y + 0.07, 0.013], [y + 0.079, 0.011]], circle, { zone: i, color: '#E8F0FC', gloss: 1, n: 14, x: Math.cos(k / 6 * TAU) * q * 0.47, z: Math.sin(k / 6 * TAU) * q * 0.47 });
      });
      return m;
    },
  };

  // One finished object, ready to hand over: x y z, direction, colour, gloss and piece for every point.
  const make = (key) => { const { v, low, high, wide, pieces, tilt, fill, spin } = SHAPES[key](); return { key, v: new Float32Array(v), low, high, wide, pieces, tilt, fill, spin }; };
  if (typeof document === 'undefined') { onmessage = ({ data }) => { const m = make(data); postMessage(m, [m.v.buffer]); }; } else {
  const src = document.currentScript.src;

  const VERT = `#version 300 es
layout(location=0)in vec3 p;layout(location=1)in vec3 n;layout(location=2)in vec3 c;layout(location=3)in vec2 e;
uniform float Y[9],O[9],R[9],S,As,T;uniform vec3 D;uniform vec2 C;out vec3 vn,vc,vp;out float g,h;
void main(){int z=int(e.y+.5);h=O[z];g=e.x;vc=c;float a=R[z],q=cos(a),s=sin(a);vec3 v=vec3(p.x*q-p.z*s,p.y+Y[z],p.x*s+p.z*q);v.xz*=1.+.05*h;v.x+=.07*h;vn=vec3(n.x*q-n.z*s,n.y,n.x*s+n.z*q);
v=v*S+D;float t=cos(T),u=sin(T);v=vec3(v.x,v.y*t-v.z*u,v.y*u+v.z*t);vn=vec3(vn.x,vn.y*t-vn.z*u,vn.y*u+vn.z*t);vp=v;float w=5.-v.z;gl_Position=vec4(v.x*5./As+C.x*w,v.y*5.+C.y*w,(w-2.)*.04*w-w*.5,w);}`;
  const FRAG = `#version 300 es
precision highp float;in vec3 vn,vc,vp;in float g,h;uniform float V;out vec4 o;
float box(vec2 q,vec2 a,vec2 b,float s){vec2 k=smoothstep(a-s,a+s,q)*(1.-smoothstep(b-s,b+s,q));return k.x*k.y;}
vec3 room(vec3 r){vec3 k=mix(vec3(.010,.022,.10),vec3(.06,.20,.55),smoothstep(-.4,1.,r.y));k+=vec3(1.,1.06,1.15)*2.3*box(vec2(r.x,r.y),vec2(-.92,-.25),vec2(-.50,.80),.09);k+=vec3(.55,.80,1.1)*1.3*box(vec2(r.x,r.y),vec2(.74,-.5),vec2(.93,.7),.07);k+=vec3(1.)*1.5*box(vec2(r.x,r.z),vec2(-.45,-.35),vec2(.45,.55),.2)*smoothstep(.55,.9,r.y);return k;}
void main(){vec3 n=normalize(vn),e=normalize(vec3(0.,0.,5.)-vp);if(dot(n,e)<0.)n=-n;vec3 r=reflect(-e,n);float d=clamp(dot(n,normalize(vec3(-.55,.62,.62))),0.,1.),b=clamp(dot(n,normalize(vec3(.8,-.05,.35))),0.,1.),f=.045+.55*pow(1.-clamp(dot(n,e),0.,1.),4.);
vec3 c=mix(vc,vec3(.90,.52,.10),h*.62);vec3 k=c*(vec3(.13,.19,.36)+vec3(1.12,1.05,.98)*d+vec3(.12,.30,.75)*b*.7+vec3(.10,.16,.30)*max(n.y,0.));k+=room(r)*(f+.10*g*g)*mix(.35,1.,g);k+=c*h*.18;
k=k/(1.+.18*k);k=mix(12.92*k,1.055*pow(max(k,1e-5),vec3(1./2.4))-.055,step(.0031308,k));o=vec4(min(k,1.)*V,V);}`;

  window.Shapes = (canvas) => {
    const gl = canvas.getContext('webgl2', { alpha: true, premultipliedAlpha: true, antialias: true });
    if (!gl) return null;
    const prog = gl.createProgram(), par = gl.getExtension('KHR_parallel_shader_compile'), u = {}, made = {}, asked = new Set(), waiting = [];
    for (const [t, x] of [[gl.VERTEX_SHADER, VERT], [gl.FRAGMENT_SHADER, FRAG]]) { const o = gl.createShader(t); gl.shaderSource(o, x); gl.compileShader(o); gl.attachShader(prog, o); }
    gl.linkProgram(prog);
    let up = false, dead = false, worker = null;
    // True once the graphics card has the program. Asking is free where the browser can say so without waiting.
    const on = () => {
      if (up || dead) return up;
      if (par && !gl.getProgramParameter(prog, par.COMPLETION_STATUS_KHR)) return false;
      if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) { dead = true; return false; }
      gl.useProgram(prog); gl.enable(gl.DEPTH_TEST); gl.clearColor(0, 0, 0, 0); for (const k of ['Y', 'O', 'R', 'S', 'As', 'T', 'D', 'C', 'V']) u[k] = gl.getUniformLocation(prog, k);
      up = true; return true;
    };
    const keep = (m) => {
      const va = gl.createVertexArray(); gl.bindVertexArray(va); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, m.v, gl.STATIC_DRAW);
      [[3, 0], [3, 12], [3, 24], [2, 36]].forEach(([n, at], i) => { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, n, gl.FLOAT, false, 44, at); });
      made[m.key] = { ...m, v: null, va, count: m.v.length / 11, out: new Float32Array(9), off: new Float32Array(9), rot: new Float32Array(9) }; waiting.forEach((f) => f());
    };
    // The object, or null while it is on its way. Without a worker it is made here.
    const get = (key) => {
      if (made[key] || asked.has(key)) return made[key] || null; asked.add(key);
      try { if (!worker) { worker = new Worker(src); worker.onmessage = ({ data }) => keep(data); worker.onerror = () => { worker = { postMessage: (k) => keep(make(k)) }; asked.forEach((k) => { if (!made[k]) worker.postMessage(k); }); }; } worker.postMessage(key); } catch { worker = { postMessage: (k) => keep(make(k)) }; worker.postMessage(key); }
      return made[key] || null;
    };
    let W = 1, H = 1;
    return {
      get,
      // Calls f each time something new can be shown (for visitors who asked for less motion: there is no running picture then).
      when(f) { waiting.push(f); const look = () => { if (on()) f(); else if (!dead) setTimeout(look, 60); }; look(); },
      clear() { W = canvas.clientWidth || 1; H = canvas.clientHeight || 1; const d = Math.min(devicePixelRatio || 1, W > 1500 ? 1.5 : 2), w = Math.round(W * d), h = Math.round(H * d); if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; } if (!on()) return; gl.viewport(0, 0, w, h); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); },
      // key: which object · x, y, height, width: the space it has, in pixels · apart: 0 whole, 1 in pieces · turn: angle · hot: the piece pulled out (-1 none) · ease: 0..1 · alpha · back: how far behind
      draw({ key, x, y, height, width, apart = 0, turn = 0, hot = -1, ease = 1, alpha = 1, back = 0, shift = 0, time = 0 }) {
        const m = get(key); if (!m || !on()) return; const k = m.pieces, base = Math.min(...m.low), top = Math.max(...m.high), whole = top - base, fit = Math.min(1, (width || 1e9) / height / 0.56); // fit: narrower than it wants to be. The pieces get smaller, the distance between them does not.
        for (let z = 0; z < k; z++) {
          const c = (m.low[z] + m.high[z]) / 2; m.off[z] = mix(-(base + whole / 2), ((z + 0.5) / k * m.fill + (1 - m.fill) / 2 - 0.5) / fit - c, apart);
          const on = Array.isArray(hot) ? hot.includes(z) : z === hot; m.out[z] += ((on ? 1 : 0) - m.out[z]) * ease;
          m.rot[z] = (m.spin === 2 ? turn * 0.35 + (z % 2 ? -1 : 1) * time * 0.45 + z : m.spin ? turn + time * 0.25 : turn - 0.42 + Math.sin(time * 0.45) * 0.3) + m.out[z] * 0.35;
        }
        const scale = (height / H) * 2 * fit;
        gl.bindVertexArray(m.va); gl.uniform1fv(u.Y, m.off); gl.uniform1fv(u.O, m.out); gl.uniform1fv(u.R, m.rot); gl.uniform1f(u.S, scale); gl.uniform1f(u.As, W / H); gl.uniform1f(u.T, m.tilt);
        gl.uniform2f(u.C, (x / W) * 2 - 1, 1 - (y / H) * 2); gl.uniform3f(u.D, shift, 0, -back); gl.uniform1f(u.V, alpha); gl.drawArrays(gl.TRIANGLES, 0, m.count);
      },
    };
  };
  }
}
