// A license sheet in 3D for the homepage opening, and an amber seal that stamps it. Plain WebGL, no library.
// Nothing is drawn while the sheet is off screen or at rest. Reduced motion, data saver, very small devices and
// browsers without WebGL keep the still picture instead (class "is-still").
if (typeof document === 'undefined') {
  // Running as a helper beside the page (see "warm" below): wake the graphics card, say so, and that is all.
  try { new OffscreenCanvas(1, 1).getContext('webgl2'); } catch { /* the page finds out for itself */ }
  postMessage(1);
} else {
  const canvas = document.querySelector('.cert-canvas');
  const box = canvas?.closest('.stage');
  const calm = !window.matchMedia('(prefers-reduced-motion: no-preference)').matches;
  // The same two tests run in head.js, so the still picture can start loading before this file arrives.
  const weak = navigator.connection?.saveData || (navigator.deviceMemory || 8) <= 2 || (navigator.hardwareConcurrency || 8) <= 2;
  const file = document.currentScript?.src;
  const still = () => box?.classList.add('is-still');

  if (!canvas || calm || weak) still();
  else {
    const pinned = window.matchMedia('(min-width: 64.0625rem)');
    // The preparation is cut into short steps, each started only when the browser has a moment free, so scrolling and taps never wait for it.
    const idle = window.requestIdleCallback || ((f) => setTimeout(() => f({ timeRemaining: () => 8 }), 16));
    const rest = () => new Promise((r) => idle(r, { timeout: 300 }));
    // Waking the graphics card can take a few hundred milliseconds, during which the page would not answer. A helper thread running this same file takes that wait.
    const warm = () => new Promise((r) => {
      if (!window.Worker || !window.OffscreenCanvas) { r(); return; }
      const helper = new Worker(file); helper.onmessage = helper.onerror = () => r(helper); setTimeout(() => r(helper), 3000);
    });
    const start = async () => {
      const helper = await warm(); await rest();
      const gl = canvas.getContext('webgl2', { antialias: true, alpha: true, premultipliedAlpha: true });
      helper?.terminate();
      if (!gl) { still(); return; }
      await rest();
      const words = canvas.dataset;
      const face = '"Plus Jakarta Sans", "PingFang SC", "Microsoft YaHei", sans-serif';
      try { await Promise.race([document.fonts.load(`600 80px ${face}`), new Promise((r) => setTimeout(r, 1500))]); } catch { /* system font is fine */ }

      // ---------- Pictures: the sheet, its foil lines, and the seal's relief ----------
      const css = getComputedStyle(document.documentElement), colour = (name) => css.getPropertyValue(name).trim();
      const NAVY = colour('--c-field'), GOLD = colour('--c-gold');
      const W = 1024, H = 1434;
      const fineness = pinned.matches ? 1 : 0.75;   // a smaller picture on phones
      const page = (w, h, fill) => {
        const c = document.createElement('canvas'); c.width = w * fineness; c.height = h * fineness;
        const x = c.getContext('2d', { alpha: false, willReadFrequently: true }); /* kept in ordinary memory: it is read back once, in strips */ if ('wordSpacing' in x) x.wordSpacing = '5px'; x.scale(fineness, fineness); x.fillStyle = fill; x.fillRect(0, 0, w, h); return x;
      };
      // The largest even size, up to the first one, at which the words fit the width. Measured once and worked out from that: every new font size costs time.
      const fit = (x, text, top, width) => {
        x.font = `600 ${top}px ${face}`;
        x.font = `600 ${Math.min(top, Math.floor((top * width) / x.measureText(text).width / 2) * 2)}px ${face}`;
      };
      const settle = (x) => { x.getImageData(0, 0, 1, 1); return rest(); };   // makes the browser finish what has been drawn so far, then hands over
      const waves = async (x, inset) => {   // engraved border: crossing sine lines along each edge
        const edge = (len, put) => {
          const n = Math.round(len / 44);
          for (let k = 0; k < 6; k += 1) {
            x.beginPath();
            for (let i = 0; i <= len; i += 3) { const [a, b] = put(i, 15 * Math.sin((i / len) * n * Math.PI * 2 + (k * Math.PI) / 3)); x.lineTo(a, b); }
            x.stroke();
          }
        };
        const w = W - inset * 2, h = H - inset * 2;
        edge(w, (i, d) => [inset + i, inset + d]); await settle(x); edge(w, (i, d) => [inset + i, H - inset + d]); await settle(x);
        edge(h, (i, d) => [inset + d, inset + i]); await settle(x); edge(h, (i, d) => [W - inset + d, inset + i]); await settle(x);
      };

      const picture = (src) => new Promise((r) => { const i = new Image(); i.onload = () => r(i); i.onerror = () => r(null); i.src = src; });
      const opening = async () => {
        const sheet = page(W, H, colour('--c-license')), mark = await picture('assets/images/mark-informatic.png'); await settle(sheet);
        sheet.strokeStyle = NAVY; sheet.lineWidth = 1.3; sheet.globalAlpha = 0.6; await waves(sheet, 70);
        sheet.globalAlpha = 1; sheet.fillStyle = NAVY; sheet.textAlign = 'center'; sheet.textBaseline = 'alphabetic';
        if (mark) { sheet.globalCompositeOperation = 'multiply'; sheet.drawImage(mark, W / 2 - 62, 176, 124, 124); sheet.globalCompositeOperation = 'source-over'; }
        await settle(sheet);
        sheet.font = `600 32px ${face}`; sheet.fillText('Toh’s Sign', W / 2, 356); await settle(sheet);
        fit(sheet, words.title, 134, 700);
        sheet.fillText(words.title, W / 2, 520);
        await settle(sheet);
        sheet.fillStyle = GOLD; sheet.fillRect(W / 2 - 60, 566, 120, 4);
        // The fields of a license, left blank: this is a picture of one, not a real document.
        const zh = document.documentElement.lang.startsWith('zh');
        sheet.textAlign = 'left'; sheet.font = `500 27px ${face}`;
        (zh ? ['执照编号', '持证人', '营业场所', '有效期至'] : ['License no.', 'Issued to', 'Premises', 'Valid until']).forEach((label, i) => {
          const y = 690 + i * 92;
          sheet.fillStyle = NAVY; sheet.globalAlpha = 0.75; sheet.fillText(label, 172, y);
          sheet.globalAlpha = 0.3; sheet.fillRect(400, y + 6, 452, 2.5);
        });
        sheet.globalAlpha = 1; await settle(sheet);
        return sheet;
      };
      // Height maps, not colours: black is flat, white is raised.
      const foil = page(W, H, '#000');
      foil.strokeStyle = '#fff'; foil.lineWidth = 7; foil.strokeRect(112, 112, W - 224, H - 224);
      foil.lineWidth = 2.5; foil.strokeRect(128, 128, W - 256, H - 256); foil.strokeRect(34, 34, W - 68, H - 68);
      foil.fillStyle = '#fff'; foil.fillRect(158, 1226, 250, 5);

      await settle(foil);
      const S = 512, relief = page(S, S, '#808080');
      relief.strokeStyle = '#e8e8e8'; relief.lineWidth = 5; relief.lineCap = 'round'; relief.beginPath();   // pressed ridges around the rim
      for (let i = 0; i < 72; i += 1) { const a = (i / 72) * Math.PI * 2; relief.moveTo(S / 2 + 180 * Math.cos(a), S / 2 + 180 * Math.sin(a)); relief.lineTo(S / 2 + 214 * Math.cos(a), S / 2 + 214 * Math.sin(a)); }
      relief.stroke(); await settle(relief);
      relief.strokeStyle = '#fff'; relief.lineWidth = 6; relief.beginPath(); relief.arc(S / 2, S / 2, 158, 0, 7); relief.stroke();
      relief.fillStyle = '#fff'; relief.textAlign = 'center'; relief.textBaseline = 'middle';
      fit(relief, words.seal, 90, 268);
      relief.fillText(words.seal, S / 2, S / 2 + 4);
      relief.fillRect(S / 2 - 70, S / 2 - 72, 140, 5); relief.fillRect(S / 2 - 70, S / 2 + 68, 140, 5);

      await settle(relief);
      // ---------- Shapes ----------
      const grid = [], gridIx = [], NX = 40, NY = 56, HALF = W / H;
      for (let j = 0; j <= NY; j += 1) for (let i = 0; i <= NX; i += 1) grid.push((i / NX * 2 - 1) * HALF, 1 - (j / NY) * 2, i / NX, j / NY);
      for (let j = 0; j < NY; j += 1) for (let i = 0; i < NX; i += 1) { const a = j * (NX + 1) + i, b = a + NX + 1; gridIx.push(a, b, a + 1, a + 1, b, b + 1); }
      const disc = [], N = 240;   // x y z, nx ny nz : top face, bevel, wall, with a scalloped edge
      const rim = (i, r) => { const a = (i / N) * Math.PI * 2, q = r * (1 + 0.04 * Math.cos(a * 28)); return [Math.cos(a) * q, Math.sin(a) * q, Math.cos(a), Math.sin(a)]; };
      for (let i = 0; i < N; i += 1) {
        const [ax, ay] = rim(i, 0.94), [bx, by] = rim(i + 1, 0.94);
        disc.push(0, 0, 0.11, 0, 0, 1, ax, ay, 0.11, 0, 0, 1, bx, by, 0.11, 0, 0, 1);
        [[0.94, 0.11, 1, 0.07, 0.7], [1, 0.07, 1, 0, 0.05]].forEach(([r0, z0, r1, z1, nz]) => {
          const p = [rim(i, r0), rim(i + 1, r0), rim(i, r1), rim(i + 1, r1)], z = [z0, z0, z1, z1], f = Math.sqrt(1 - nz * nz);
          [0, 2, 1, 1, 2, 3].forEach((k) => disc.push(p[k][0], p[k][1], z[k], p[k][2] * f, p[k][3] * f, nz));
        });
      }

      await rest();
      // ---------- Programs ----------
      const BEND = `uniform float t, hit, gust; uniform vec2 at;
        float bend(vec2 p){ return -0.05*p.x*p.x + (0.018+0.10*gust)*sin(p.y*2.3 + t*0.8 + p.x*1.4) + (0.008+0.04*gust)*sin(p.x*3.6 - t*0.6 + p.y) + 0.025*p.x*p.y - hit*0.09*exp(-dot(p-at,p-at)*9.0) + hit*0.02*sin(length(p-at)*14.0 - t*18.0); }`;
      const LIGHT = `vec3 L = normalize(vec3(-0.45,0.75,0.8));
        float env(vec3 r){ return 0.52 + 0.4*smoothstep(0.1,0.75,sin(r.x*3.2 + r.y*2.4 + 0.5)) + 1.0*pow(max(dot(r,L),0.0),18.0); }`;
      const later = gl.getExtension('KHR_parallel_shader_compile');
      const make = async (vs, fs) => {
        const p = gl.createProgram();
        for (const [type, src] of [[gl.VERTEX_SHADER, vs], [gl.FRAGMENT_SHADER, fs]]) {
          const s = gl.createShader(type); gl.shaderSource(s, `#version 300 es\nprecision highp float;\n${src}`); gl.compileShader(s); gl.attachShader(p, s);
          await rest();
        }
        gl.linkProgram(p);
        while (later && !gl.getProgramParameter(p, later.COMPLETION_STATUS_KHR) && !gl.isContextLost()) await rest();
        if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p) || 'link');
        await rest();
        const at = {}; for (let i = 0; i < gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i += 1) { const u = gl.getActiveUniform(p, i).name; at[u] = gl.getUniformLocation(p, u); }
        return { p, at };
      };
      const making = [make(`in vec2 pos, uv; uniform mat4 M, P; out vec2 v; out vec2 q; out vec3 n, w; ${BEND}
        void main(){ float e=0.01, z=bend(pos); v=uv; q=pos;
          n=mat3(M)*normalize(vec3(bend(pos-vec2(e,0))-bend(pos+vec2(e,0)), bend(pos-vec2(0,e))-bend(pos+vec2(0,e)), 2.0*e));
          vec4 k=M*vec4(pos,z,1); w=k.xyz; gl_Position=P*k; }`,
      `in vec2 v, q; in vec3 n, w; uniform sampler2D ink, foil; uniform vec2 at; uniform vec3 seal; out vec4 o; ${LIGHT}
        void main(){ bool f=gl_FrontFacing; vec3 N=normalize(n)*(f?1.0:-1.0); vec3 E=normalize(-w); vec3 r=reflect(-E,N); vec2 u=f?v:vec2(1.0-v.x,v.y);
          float h=dot(N,L)*0.5+0.5, d=0.66+0.38*h; vec3 c=texture(ink,u).rgb*d*vec3(1.0,0.99,0.985) + 0.07*pow(max(dot(r,L),0.0),10.0);
          c=mix(c, vec3(1.0,0.74,0.35)*env(r)*1.25, texture(foil,u).r);
          float far=clamp(seal.z,0.0,1.6); float s=length(vec2(f?q.x:-q.x,q.y)-seal.xy-vec2(0.10,-0.14)*far);
          c*=1.0-(0.5-0.28*min(far,1.0))*(1.0-smoothstep(0.17-0.1*far,0.27+0.32*far,s));
          o=vec4(c,1); }`),
      make(`in vec3 pos, nor; uniform mat4 M, P; out vec3 n, w; out vec2 v;
        void main(){ v=pos.xy; n=mat3(M)*nor; vec4 k=M*vec4(pos,1); w=k.xyz; gl_Position=P*k; }`,
      `in vec3 n, w; in vec2 v; uniform sampler2D relief; uniform mat4 M; out vec4 o; ${LIGHT}
        float h(vec2 p){ return texture(relief, vec2(p.x,-p.y)*0.5+0.5).r; }
        void main(){ vec3 N=normalize(n); float e=0.007; float top=step(length(v),0.93);
          vec3 b=vec3(h(v-vec2(e,0))-h(v+vec2(e,0)), h(v-vec2(0,e))-h(v+vec2(0,e)), 0)*top*1.15;
          N=normalize(N+normalize(mat3(M)[0])*b.x+normalize(mat3(M)[1])*b.y);
          vec3 r=reflect(normalize(w),N); float f=0.55+0.6*max(dot(N,L),0.0); float up=mix(0.5,h(v),top);
          vec3 c=mix(vec3(0.93,0.60,0.20),vec3(1.0,0.80,0.45),up)*(f*0.72+env(r)*0.5);
          o=vec4(c,1); }`)];
      const [paper, stamp] = await Promise.all(making);
      await rest();

      const vao = (prog, data, attrs, index) => {
        const v = gl.createVertexArray(); gl.bindVertexArray(v);
        gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(data), gl.STATIC_DRAW);
        const step = attrs.reduce((n, [, s]) => n + s, 0) * 4; let off = 0;
        attrs.forEach(([name, s]) => { const l = gl.getAttribLocation(prog.p, name); gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l, s, gl.FLOAT, false, step, off); off += s * 4; });
        if (index) { gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint16Array(index), gl.STATIC_DRAW); }
        return v;
      };
      const paperV = vao(paper, grid, [['pos', 2], ['uv', 2]], gridIx); await rest();
      const sealV = vao(stamp, disc, [['pos', 3], ['nor', 3]]);
      const aniso = gl.getExtension('EXT_texture_filter_anisotropic');
      // A picture goes to the graphics card in strips, as many at a time as the moment allows.
      const upload = async (x, tex, unit) => {
        const { width: w, height: h } = x.canvas, strip = 96, bind = () => { gl.activeTexture(gl.TEXTURE0 + unit); gl.bindTexture(gl.TEXTURE_2D, tex); };
        let free = await rest();
        bind(); gl.texStorage2D(gl.TEXTURE_2D, 1 + Math.floor(Math.log2(Math.max(w, h))), gl.RGBA8, w, h);
        for (let y = 0; y < h; y += strip) {
          if (y && free.timeRemaining() < 6) { free = await rest(); bind(); }
          const n = Math.min(strip, h - y); gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, y, w, n, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array(x.getImageData(0, y, w, n).data.buffer));
        }
        await rest(); bind(); gl.generateMipmap(gl.TEXTURE_2D);
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR);
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
        if (aniso) gl.texParameterf(gl.TEXTURE_2D, aniso.TEXTURE_MAX_ANISOTROPY_EXT, 8);
      };
      await upload(await opening(), gl.createTexture(), 0); await upload(foil, gl.createTexture(), 1); await upload(relief, gl.createTexture(), 2); await rest();

      // ---------- Matrices ----------
      const mul = (a, b) => { const o = new Float32Array(16); for (let c = 0; c < 4; c += 1) for (let r = 0; r < 4; r += 1) for (let k = 0; k < 4; k += 1) o[c * 4 + r] += a[k * 4 + r] * b[c * 4 + k]; return o; };
      const move = (x, y, z) => new Float32Array([1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, x, y, z, 1]);
      const scale = (s) => new Float32Array([s, 0, 0, 0, 0, s, 0, 0, 0, 0, s, 0, 0, 0, 0, 1]);
      const turn = (x, y, z) => {
        const [a, b, c, d, e, f] = [Math.cos(x), Math.sin(x), Math.cos(y), Math.sin(y), Math.cos(z), Math.sin(z)];
        return mul(mul(new Float32Array([c, 0, -d, 0, 0, 1, 0, 0, d, 0, c, 0, 0, 0, 0, 1]), new Float32Array([1, 0, 0, 0, 0, a, b, 0, 0, -b, a, 0, 0, 0, 0, 1])), new Float32Array([e, f, 0, 0, -f, e, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]));
      };

      // ---------- Life ----------
      const SPOT = [0.3, -0.6];   // the seal sits on the sheet, lower right, as on a real license
      const fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
      const ease = (a, b, v) => { const k = Math.min(Math.max((v - a) / (b - a), 0), 1); return k * k * (3 - 2 * k); };
      let land = 0, gust = 0, lastY = window.scrollY, fps = 16, sharp = 1, p = 0, hit = 0, blow = 0, stamped = false, mx = 0, my = 0, tx = 0, ty = 0, seen = false, raf = 0, last = 0, shown = false,  clock = 0, played = 0, quiet = 0, proj = null;

      const size2 = () => {
        const d = Math.max(Math.min(window.devicePixelRatio || 1, pinned.matches ? 2 : 1.75) * sharp, 1), w = Math.round(canvas.clientWidth * d), h = Math.round(canvas.clientHeight * d);
        if (!w || !h) return;
        if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; }
        const fy = 1 / Math.tan(0.26), a = w / h;
        proj = new Float32Array([fy / a, 0, 0, 0, 0, fy, 0, 0, 0, 0, -1.02, -1, 0, 0, -0.2, 0]);
        proj.dist = Math.max(pinned.matches ? 5.15 : 4.6, 3.5 / a);   // step back on narrow stages so nothing is cut
      };
      const draw = (now) => {
        raf = seen ? requestAnimationFrame(draw) : 0;
        const gap = now - (last || now - 16), dt = Math.min(gap, 50); last = now; played += dt; quiet += dt;
        const alive = 1 - ease(2500, 4500, quiet); clock += (dt / 1000) * alive;   // it sways while someone is there, then comes to rest
        if (!proj) return;
        // A device that cannot keep up gets a slightly softer picture instead of a slower one.
        if (played > 2500 && gap < 200) { fps += (gap - fps) * 0.03; if (fps > 23 && sharp > 0.5) { sharp *= 0.8; fps = 16; size2(); } }
        const y0 = window.scrollY, k = 1 - Math.exp(-dt / 150);
        mx += (tx - mx) * k * 0.6; my += (ty - my) * k * 0.6;
        // Speed in pixels per millisecond, so the paper moves the same on every screen and never jerks after a late frame.
        gust += (Math.min(Math.abs(y0 - lastY) / Math.max(gap, 8) / 2.8, 1) - gust) * (1 - Math.exp(-dt / 260)); lastY = y0;
        // The seal comes down once the sheet has been seen for a moment.
        p = Math.min(Math.max(p + (played > 900 ? dt / 950 : 0), 0), 1);
        land = p * p * (2.7 * p - 1.7) * 0.35 + p * p * p * 0.65; land = Math.min(Math.max(land, 0), 1);
        const down = p > 0.985;
        if (down && !stamped) blow = 1;
        stamped = down; blow *= Math.exp(-dt / 170); hit += (blow - hit) * (1 - Math.exp(-dt / 40));   // the sheet gives way quickly, not in one frame
        const t = clock, side = pinned.matches ? 0.06 : 0;
        const spot = move(side, (pinned.matches ? -0.1 : 0) + 0.05 * Math.sin(t * 0.9), -proj.dist - hit * 0.14);
        const sway = [-0.08 + my * 0.16 + 0.03 * Math.sin(t * 0.7) - gust * 0.1, -0.22 + mx * 0.3 + 0.06 * Math.sin(t * 0.55), 0.05 + 0.035 * Math.sin(t * 0.63)];
        const M = mul(spot, turn(...sway));
        const bend = (x, y) => -0.05 * x * x + (0.018 + 0.10 * gust) * Math.sin(y * 2.3 + t * 0.8 + x * 1.4) + (0.008 + 0.04 * gust) * Math.sin(x * 3.6 - t * 0.6 + y) + 0.025 * x * y - hit * 0.09 * Math.exp(-((x - SPOT[0]) ** 2 + (y - SPOT[1]) ** 2) * 9);
        const sx = SPOT[0] + (1 - land) * 0.5, sy = SPOT[1] + (1 - land) * 0.55 + 0.03 * Math.sin(t * 1.1) * (1 - land), up = (1 - land) * 0.95;
        const z = bend(Math.min(sx, HALF), sy) + 0.006 + up;
        const lie = [-(bend(sx, sy + 0.05) - bend(sx, sy - 0.05)) / 0.1 * -1, -(bend(sx + 0.05, sy) - bend(sx - 0.05, sy)) / 0.1];
        const Z = mul(mul(mul(M, move(sx, sy, z)), turn(lie[0] * land + (1 - land) * 0.35, lie[1] * land + (1 - land) * (0.75 + 0.12 * Math.sin(t * 0.9)), -0.16 - (1 - land) * 0.5)), scale(0.19));

        gl.viewport(0, 0, canvas.width, canvas.height); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); gl.enable(gl.DEPTH_TEST);
        gl.useProgram(paper.p); gl.bindVertexArray(paperV);
        gl.uniformMatrix4fv(paper.at.P, false, proj); gl.uniform1f(paper.at.gust, gust); gl.uniform2fv(paper.at.at, SPOT);
        gl.uniform1i(paper.at.ink, 0); gl.uniform1i(paper.at.foil, 1);
        gl.uniformMatrix4fv(paper.at.M, false, M); gl.uniform1f(paper.at.t, t); gl.uniform1f(paper.at.hit, hit); gl.uniform3f(paper.at.seal, sx, sy, up);
        gl.drawElements(gl.TRIANGLES, gridIx.length, gl.UNSIGNED_SHORT, 0);
        gl.useProgram(stamp.p); gl.bindVertexArray(sealV);
        gl.uniformMatrix4fv(stamp.at.M, false, Z); gl.uniformMatrix4fv(stamp.at.P, false, proj); gl.uniform1i(stamp.at.relief, 2);
        gl.drawArrays(gl.TRIANGLES, 0, disc.length / 6);
        if (!alive && stamped && shown && blow < 0.001 && hit < 0.001 && gust < 0.002 && Math.abs(tx - mx) + Math.abs(ty - my) < 0.002) { cancelAnimationFrame(raf); raf = 0; }   // at rest: stop drawing until something moves
        if (!shown) { shown = true; quiet = 0; canvas.classList.add('is-on'); box.classList.add('is-live'); }
      };
      const stir = () => { quiet = 0; wake(); };
      const wake = () => { if (seen && !raf) { last = 0; raf = requestAnimationFrame(draw); } };

      new ResizeObserver(() => { size2(); wake(); }).observe(canvas); size2();
      window.addEventListener('scroll', stir, { passive: true });
      new IntersectionObserver(([e]) => { seen = e.isIntersecting; wake(); }, { threshold: 0.02 }).observe(canvas);
      if (fine) window.addEventListener('pointermove', (e) => { tx = (e.clientX / window.innerWidth) * 2 - 1; ty = (e.clientY / window.innerHeight) * 2 - 1; stir(); }, { passive: true });
      canvas.addEventListener('webglcontextlost', () => { seen = false; cancelAnimationFrame(raf); still(); });
    };
    // Begins when the sheet is close to the screen, the page has loaded and its first picture has been painted.
    const loaded = new Promise((r) => { if (document.readyState === 'complete') r(); else window.addEventListener('load', r, { once: true }); });
    const painted = () => new Promise((r) => {
      try { new PerformanceObserver((list) => { if (list.getEntriesByName('first-contentful-paint').length) r(); }).observe({ type: 'paint', buffered: true }); } catch { /* the wait below */ }
      setTimeout(r, 2000);   // a browser that does not report its paints
    });
    const near = new IntersectionObserver(([e]) => { if (e.isIntersecting) { near.disconnect(); loaded.then(painted).then(() => idle(() => start().catch(still), { timeout: 700 })); } }, { rootMargin: '400px 0px' });
    near.observe(canvas);
  }
}
