// A licence sheet in 3D, and an amber seal that stamps it. Plain WebGL, no library.
// Homepage and service pages (.stage): one sheet for the opening and one for each .license. Guides and Why us: the sheet
// named on the canvas, then a second one listing what is on the page. Nothing is drawn while the sheet is off screen. Reduced motion, data
// saver, very small devices and browsers without WebGL keep the still picture instead (class "is-still").
{
  const canvas = document.querySelector('.cert-canvas');
  const box = canvas?.closest('.stage, .plate3d');
  const calm = !window.matchMedia('(prefers-reduced-motion: no-preference)').matches;
  const weak = navigator.connection?.saveData || (navigator.deviceMemory || 8) <= 2 || (navigator.hardwareConcurrency || 8) <= 2;
  const gl = !calm && !weak && canvas?.getContext('webgl2', { antialias: true, alpha: true, premultipliedAlpha: true });
  const still = () => box?.classList.add('is-still');

  if (!gl) still();
  else {
    const home = box.classList.contains('stage');
    const pinned = window.matchMedia('(min-width: 64.01rem)');
    const rest = () => new Promise((r) => requestAnimationFrame(() => setTimeout(r)));   // lets the page breathe between two heavy steps
    const start = async () => {
      const words = canvas.dataset;
      const face = '"Plus Jakarta Sans", "PingFang SC", "Microsoft YaHei", sans-serif';
      try { await Promise.race([document.fonts.load(`600 80px ${face}`), new Promise((r) => setTimeout(r, 1500))]); } catch { /* system font is fine */ }

      // ---------- Pictures: the sheet, its foil lines, and the seal's relief ----------
      const NAVY = '#00357a';
      const W = 1024, H = 1434;
      const fineness = !pinned.matches || document.querySelectorAll('.license').length > 6 ? 0.75 : 1;   // smaller pictures on phones and where there are many
      const page = (w, h, fill) => {
        const c = document.createElement('canvas'); c.width = w * fineness; c.height = h * fineness;
        const x = c.getContext('2d'); if ('wordSpacing' in x) x.wordSpacing = '5px'; x.scale(fineness, fineness); x.fillStyle = fill; x.fillRect(0, 0, w, h); return x;
      };
      const waves = (x, inset) => {   // engraved border: crossing sine lines along each edge
        const edge = (len, put) => {
          const n = Math.round(len / 44);
          for (let k = 0; k < 6; k += 1) {
            x.beginPath();
            for (let i = 0; i <= len; i += 3) { const [a, b] = put(i, 15 * Math.sin((i / len) * n * Math.PI * 2 + (k * Math.PI) / 3)); x.lineTo(a, b); }
            x.stroke();
          }
        };
        const w = W - inset * 2, h = H - inset * 2;
        edge(w, (i, d) => [inset + i, inset + d]); edge(w, (i, d) => [inset + i, H - inset + d]);
        edge(h, (i, d) => [inset + d, inset + i]); edge(h, (i, d) => [W - inset + d, inset + i]);
      };

      const picture = (src) => new Promise((r) => { const i = new Image(); i.onload = () => r(i); i.onerror = () => r(null); i.src = src; });
      const drawing = async (src) => {
        // The drawings move by themselves on the page; on the sheet they are used finished, without their animation.
        const text = await fetch(src).then((r) => r.text());
        return picture(`data:image/svg+xml;charset=utf-8,${encodeURIComponent(text.replace(/<style>[\s\S]*?<\/style>/, ''))}`);
      };
      const han = /[\u4e00-\u9fff]/;
      const lines = (x, text, width) => {   // breaks between words, in Chinese too
        const bits = !han.test(text) ? text.match(/\S+\s*/g) || [] : window.Intl?.Segmenter ? [...new Intl.Segmenter('zh', { granularity: 'word' }).segment(text)].map((b) => b.segment) : [...text];
        const rows = [''];
        bits.forEach((b) => { if (rows[rows.length - 1] && x.measureText((rows[rows.length - 1] + b).trimEnd()).width > width) rows.push(b); else rows[rows.length - 1] += b; });
        return rows.map((r) => r.trim());
      };
      const even = (x, text, width) => { const n = lines(x, text, width).length; let w = width; while (w > 260 && lines(x, text, w - 20).length === n) w -= 20; return lines(x, text, w); };   // rows of similar length
      const blank = (tone, ink) => {
        const x = page(W, H, tone);
        x.strokeStyle = ink; x.lineWidth = 1.3; x.globalAlpha = 0.5; waves(x, 70); x.globalAlpha = 1;
        x.fillStyle = ink; x.textAlign = 'left'; x.textBaseline = 'alphabetic';
        return x;
      };

      // One sheet per service, each with its own paper colour and drawing.
      const looks = { business: ['#fffaf0', '#00357a'], entertainment: ['#101d5c', '#ffffff'], advertisement: ['#ffbd59', '#00265c'], engineering: ['#0c4da6', '#ffffff'], other: ['#e6f0fd', '#00357a'] };
      const named = async (name, look, src, panel) => {
        const art = await drawing(src), [tone, ink] = panel ? ['#fffaf0', NAVY] : looks[look], x = blank(tone, ink);
        let size = 74, rows; do { size -= 4; x.font = `600 ${size}px ${face}`; rows = lines(x, name, 720); } while (rows.length > 3 && size > 46);
        even(x, name, 720).forEach((row, i) => x.fillText(row, 158, 236 + i * size * 1.12));
        if (panel) { x.fillStyle = panel; x.fillRect(152, 470, 720, 640); if (art) x.drawImage(art, 232, 524, 560, 532); }
        else if (art) x.drawImage(art, 152, 430, 720, 684);
        return x;
      };
      // The second sheet on a subpage: what the page itself lists, as ruled entries.
      const listed = async () => {
        const x = blank('#fffaf0', NAVY), of = (q) => [...document.querySelectorAll(q)].map((e) => e.textContent.replace(/\s+/g, ' ').trim());
        x.font = `600 58px ${face}`; let y = 226;
        even(x, of(words.head)[0] || '', 700).slice(0, 3).forEach((row) => { x.fillText(row, 158, y); y += 66; });
        const items = of(words.list).slice(0, 9), step = Math.min((1010 - y) / items.length, 118);
        y += 6;
        items.forEach((item) => {
          x.fillStyle = '#c9974a'; x.fillRect(158, y, 708, 3); x.fillStyle = NAVY;
          let size = Math.min(step * 0.5, 42); do { size -= 1; x.font = `500 ${size}px ${face}`; } while (x.measureText(item).width > 700 && size > 22);
          x.fillText(item, 158, y + step * 0.5 + size * 0.38); y += step;
        });
        x.fillStyle = '#c9974a'; x.fillRect(158, y, 708, 3);
        return x;
      };
      const opening = async () => {
        const sheet = page(W, H, '#fbf7ec'), mark = await picture('assets/images/mark-informatic.png');
        sheet.strokeStyle = NAVY; sheet.lineWidth = 1.3; sheet.globalAlpha = 0.6; waves(sheet, 70);
        sheet.globalAlpha = 1; sheet.fillStyle = NAVY; sheet.textAlign = 'center'; sheet.textBaseline = 'alphabetic';
        if (mark) { sheet.globalCompositeOperation = 'multiply'; sheet.drawImage(mark, W / 2 - 62, 176, 124, 124); sheet.globalCompositeOperation = 'source-over'; }
        sheet.font = `600 32px ${face}`; sheet.fillText('Toh’s Sign', W / 2, 356);
        let size = 136; do { size -= 2; sheet.font = `600 ${size}px ${face}`; } while (sheet.measureText(words.title).width > 700);
        sheet.fillText(words.title, W / 2, 520);
        sheet.fillStyle = '#c9974a'; sheet.fillRect(W / 2 - 60, 566, 120, 4);
        // The fields of a licence, left blank: this is a picture of one, not a real document.
        const zh = document.documentElement.lang.startsWith('zh');
        sheet.textAlign = 'left'; sheet.font = `500 27px ${face}`;
        (zh ? ['执照编号', '持证人', '营业场所', '有效期至'] : ['License no.', 'Issued to', 'Premise', 'Valid until']).forEach((label, i) => {
          const y = 690 + i * 92;
          sheet.fillStyle = NAVY; sheet.globalAlpha = 0.75; sheet.fillText(label, 172, y);
          sheet.globalAlpha = 0.3; sheet.fillRect(400, y + 6, 452, 2.5);
        });
        sheet.globalAlpha = 1;
        return sheet;
      };
      const services = home ? [...document.querySelectorAll('.license')] : [];
      const makers = home
        ? [words.name ? () => named(words.name, words.look, words.art) : opening, ...services.map((s) => () => named(s.querySelector('.license-name').textContent.trim(), s.dataset.look || s.dataset.license, s.querySelector('.art').getAttribute('src')))]
        : [words.name ? () => named(words.name, words.look, box.querySelector('img').getAttribute('src'), words.panel && getComputedStyle(box).backgroundColor) : opening, listed];

      const foil = page(W, H, '#000');
      foil.strokeStyle = '#fff'; foil.lineWidth = 7; foil.strokeRect(112, 112, W - 224, H - 224);
      foil.lineWidth = 2.5; foil.strokeRect(128, 128, W - 256, H - 256); foil.strokeRect(34, 34, W - 68, H - 68);
      foil.fillStyle = '#fff'; foil.fillRect(158, 1226, 250, 5);

      const S = 512, relief = page(S, S, '#808080');
      relief.strokeStyle = '#e8e8e8'; relief.lineWidth = 5; relief.lineCap = 'round'; relief.beginPath();   // pressed ridges around the rim
      for (let i = 0; i < 72; i += 1) { const a = (i / 72) * Math.PI * 2; relief.moveTo(S / 2 + 180 * Math.cos(a), S / 2 + 180 * Math.sin(a)); relief.lineTo(S / 2 + 214 * Math.cos(a), S / 2 + 214 * Math.sin(a)); }
      relief.stroke();
      relief.strokeStyle = '#fff'; relief.lineWidth = 6; relief.beginPath(); relief.arc(S / 2, S / 2, 158, 0, 7); relief.stroke();
      relief.fillStyle = '#fff'; relief.textAlign = 'center'; relief.textBaseline = 'middle';
      let size = 92; do { size -= 2; relief.font = `600 ${size}px ${face}`; } while (relief.measureText(words.seal).width > 268);
      relief.fillText(words.seal, S / 2, S / 2 + 4);
      relief.fillRect(S / 2 - 70, S / 2 - 72, 140, 5); relief.fillRect(S / 2 - 70, S / 2 + 68, 140, 5);

      await rest();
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

      // ---------- Programs ----------
      const BEND = `uniform float t, hit, gust; uniform vec2 at;
        float bend(vec2 p){ return -0.05*p.x*p.x + (0.018+0.10*gust)*sin(p.y*2.3 + t*0.8 + p.x*1.4) + (0.008+0.04*gust)*sin(p.x*3.6 - t*0.6 + p.y) + 0.025*p.x*p.y - hit*0.09*exp(-dot(p-at,p-at)*9.0) + hit*0.02*sin(length(p-at)*14.0 - t*18.0); }`;
      const LIGHT = `vec3 L = normalize(vec3(-0.45,0.75,0.8));
        float env(vec3 r){ return 0.52 + 0.4*smoothstep(0.1,0.75,sin(r.x*3.2 + r.y*2.4 + 0.5)) + 1.0*pow(max(dot(r,L),0.0),18.0); }`;
      const later = gl.getExtension('KHR_parallel_shader_compile');
      const make = async (vs, fs) => {
        const p = gl.createProgram();
        [[gl.VERTEX_SHADER, vs], [gl.FRAGMENT_SHADER, fs]].forEach(([type, src]) => {
          const s = gl.createShader(type); gl.shaderSource(s, `#version 300 es\nprecision highp float;\n${src}`); gl.compileShader(s); gl.attachShader(p, s);
        });
        gl.linkProgram(p);
        while (later && !gl.getProgramParameter(p, later.COMPLETION_STATUS_KHR) && !gl.isContextLost()) await rest();
        if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p) || 'link');
        const at = {}; for (let i = 0; i < gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i += 1) { const u = gl.getActiveUniform(p, i).name; at[u] = gl.getUniformLocation(p, u); }
        return { p, at };
      };
      const making = [make(`in vec2 pos, uv; uniform mat4 M, P; out vec2 v; out vec2 q; out vec3 n, w; uniform float over; ${BEND}
        float form(vec2 p){ return mix(bend(p), -bend(vec2(-p.x,p.y)), over); }   // a turning sheet ends in exactly the curve the next one starts with
        void main(){ float e=0.01, z=form(pos); v=uv; q=pos;
          n=mat3(M)*normalize(vec3(form(pos-vec2(e,0))-form(pos+vec2(e,0)), form(pos-vec2(0,e))-form(pos+vec2(0,e)), 2.0*e));
          vec4 k=M*vec4(pos,z,1); w=k.xyz; gl_Position=P*k; }`,
      `in vec2 v, q; in vec3 n, w; uniform sampler2D ink, ink2, foil; uniform vec2 at; uniform vec3 seal; out vec4 o; ${LIGHT}
        void main(){ bool f=gl_FrontFacing; vec3 N=normalize(n)*(f?1.0:-1.0); vec3 E=normalize(-w); vec3 r=reflect(-E,N); vec2 u=f?v:vec2(1.0-v.x,v.y);
          float h=dot(N,L)*0.5+0.5, d=0.66+0.38*h; vec3 c=(f?texture(ink,u).rgb:texture(ink2,u).rgb)*d*vec3(1.0,0.99,0.985) + 0.07*pow(max(dot(r,L),0.0),10.0);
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
      const paperV = vao(paper, grid, [['pos', 2], ['uv', 2]], gridIx);
      const sealV = vao(stamp, disc, [['pos', 3], ['nor', 3]]);
      const aniso = gl.getExtension('EXT_texture_filter_anisotropic');
      const pages = makers.map(() => null);   // filled one at a time; the opening sheet stands in until a page is ready
      const upload = (x, tex, unit) => {
        gl.activeTexture(gl.TEXTURE0 + unit); gl.bindTexture(gl.TEXTURE_2D, tex);
        gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, x.canvas); gl.generateMipmap(gl.TEXTURE_2D);
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR);
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
        if (aniso) gl.texParameterf(gl.TEXTURE_2D, aniso.TEXTURE_MAX_ANISOTROPY_EXT, 8);
      };
      const add = async (i) => { const x = await makers[i](); await rest(); const tex = gl.createTexture(); upload(x, tex, 0); x.canvas.width = 0; pages[i] = tex; await rest(); };
      await add(0);
      upload(foil, gl.createTexture(), 1); await rest(); upload(relief, gl.createTexture(), 2); await rest();
      let filling = false;
      const fill = async () => {   // the other sheets, once the first one is showing; a phone's homepage only ever needs one
        if (filling || (home && !pinned.matches)) return;
        filling = true;
        // The sheet in view first, then its neighbours: after a refresh part-way down, the right one is ready at once.
        const here = Math.round(goal(window.scrollY));
        const order = makers.map((_, i) => i).slice(1).sort((a, b) => Math.abs(a - here) - Math.abs(b - here));
        for (const i of order) await add(i);
      };

      // ---------- Matrices ----------
      const mul = (a, b) => { const o = new Float32Array(16); for (let c = 0; c < 4; c += 1) for (let r = 0; r < 4; r += 1) for (let k = 0; k < 4; k += 1) o[c * 4 + r] += a[k * 4 + r] * b[c * 4 + k]; return o; };
      const move = (x, y, z) => new Float32Array([1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, x, y, z, 1]);
      const scale = (s) => new Float32Array([s, 0, 0, 0, 0, s, 0, 0, 0, 0, s, 0, 0, 0, 0, 1]);
      const turn = (x, y, z) => {
        const [a, b, c, d, e, f] = [Math.cos(x), Math.sin(x), Math.cos(y), Math.sin(y), Math.cos(z), Math.sin(z)];
        return mul(mul(new Float32Array([c, 0, -d, 0, 0, 1, 0, 0, d, 0, c, 0, 0, 0, 0, 1]), new Float32Array([1, 0, 0, 0, 0, a, b, 0, 0, -b, a, 0, 0, 0, 0, 1])), new Float32Array([e, f, 0, 0, -f, e, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]));
      };

      // ---------- Life ----------
      const SPOT = [0.3, -0.6];   // the seal sits on the sheet, lower right, as on a real licence
      const fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
      const ease = (a, b, v) => { const k = Math.min(Math.max((v - a) / (b - a), 0), 1); return k * k * (3 - 2 * k); };
      let page3 = 0, land = 0, gust = 0, lastY = window.scrollY, age = 0, drop = 0, fps = 16, sharp = 1, p = 0, hit = 0, blow = 0, stamped = false, mx = 0, my = 0, tx = 0, ty = 0, seen = false, raf = 0, last = 0, shown = false, wide = false, quiet = 0, clock = 0, played = 0, proj = null;

      const size2 = () => {
        const d = Math.max(Math.min(window.devicePixelRatio || 1, pinned.matches ? 2 : 1.75) * sharp, 1), w = Math.round(canvas.clientWidth * d), h = Math.round(canvas.clientHeight * d);
        if (!w || !h) return;
        if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; }
        const fy = 1 / Math.tan(0.26), a = w / h;
        proj = new Float32Array([fy / a, 0, 0, 0, 0, fy, 0, 0, 0, 0, -1.02, -1, 0, 0, -0.2, 0]);
        wide = !home && a > 1.7;
        proj.dist = wide ? 4.85 : Math.max(home && pinned.matches ? 5.15 : 4.6, (home ? 3.5 : 3.1) / a);   // step back on narrow stages so nothing is cut
      };
      // Which sheet is up. The fraction in between is the page turning. Positions are measured only when the page changes size.
      let marks = [], from = 0, span = 1;
      const measure = () => {
        const h = window.innerHeight, top = (e) => e.getBoundingClientRect().top + window.scrollY;
        marks = services.map(top); span = Math.min(h * 0.7, ...marks.slice(1).map((m, i) => (m - marks[i]) * 0.8));
        const mid = top(canvas) + canvas.clientHeight / 2;
        if (!home) from = Math.max(mid - h * 0.44, h * 0.05);
      };
      const share = (v) => Math.min(Math.max(v, 0), 1);
      const goal = (y) => {
        const h = window.innerHeight;
        if (!home) return wide ? 0 : share((y - from) / (h * 0.26));
        return pinned.matches ? marks.reduce((n, m) => n + share((h * 0.55 + span / 2 - m + y) / span), 0) : 0;
      };
      const draw = (now) => {
        raf = seen ? requestAnimationFrame(draw) : 0;
        const gap = now - (last || now - 16), dt = Math.min(gap, 50); last = now; clock += dt / 1000; played += dt;
        if (!proj) return;
        // A device that cannot keep up gets a slightly softer picture instead of a slower one.
        if (played > 2500 && gap < 200) { fps += (gap - fps) * 0.03; if (fps > 23 && sharp > 0.5) { sharp *= 0.8; fps = 16; size2(); } }
        const y0 = window.scrollY, k = 1 - Math.exp(-dt / 150);
        // While scrolling the page turns with the scroll; when the scroll stops it finishes the turn by itself.
        quiet = y0 === lastY ? quiet + dt : 0;
        const to = goal(y0), aim = quiet > 140 ? Math.round(to) : to;
        // A jump (a refresh part-way down the page, a menu link, the End key) opens on that sheet; it never flips through every sheet in between.
        if (Math.abs(aim - page3) > 1.2) page3 = Math.round(to);
        page3 += (aim - page3) * (quiet > 140 ? 1 - Math.exp(-dt / 210) : k); if (Math.abs(aim - page3) < 0.002) page3 = aim; mx += (tx - mx) * k * 0.6; my += (ty - my) * k * 0.6;
        // Speed in pixels per millisecond, so the paper moves the same on every screen and never jerks after a late frame.
        gust += (Math.min(Math.abs(y0 - lastY) / Math.max(gap, 8) / 2.8, 1) - gust) * (1 - Math.exp(-dt / 260)); lastY = y0;
        // Subpages: the sheet turns into place when it first appears, and hangs back a little as the opening scrolls away.
        age = Math.min(age + dt / 1500, 1); const come = home ? 0 : (1 - age) ** 4;
        drop += ((home ? 0 : share((y0 - from) / (canvas.clientHeight || 1))) * 0.42 - drop) * k;
        const near = Math.round(page3), settled = Math.abs(page3 - near) < 0.045;
        const low = Math.min(Math.floor(page3 + 0.0005), pages.length - 1), frac = Math.min(Math.max(page3 - low, 0), 1);
        const over = ease(0, 1, frac);
        // The seal lifts while the page turns and comes down again once the sheet has settled.
        p = Math.min(Math.max(p + (settled && played > (home ? 900 : 1500) ? dt / 950 : -dt / 420), 0), 1);
        land = p * p * (2.7 * p - 1.7) * 0.35 + p * p * p * 0.65; land = Math.min(Math.max(land, 0), 1);
        const down = p > 0.985;
        if (down && !stamped) blow = 1;
        stamped = down; blow *= Math.exp(-dt / 170); hit += (blow - hit) * (1 - Math.exp(-dt / 40));   // the sheet gives way quickly, not in one frame
        const t = clock, side = home && pinned.matches ? 0.06 : 0, tall = 2 * Math.tan(0.26) * proj.dist;
        const spot = move(side - (wide ? 1.02 : 0), (wide ? 0.02 : pinned.matches ? -0.1 : 0) - drop * tall - come * 0.55 + 0.05 * Math.sin(t * 0.9), -proj.dist - hit * 0.14 - Math.sin(over * Math.PI) * 0.5);
        const sway = [-0.08 + my * 0.16 + 0.03 * Math.sin(t * 0.7) - gust * 0.1, -0.22 - come * 1.5 + mx * 0.3 + 0.06 * Math.sin(t * 0.55), 0.05 + 0.035 * Math.sin(t * 0.63) + Math.sin(over * Math.PI) * 0.16];
        const M0 = mul(spot, turn(...sway)), M = mul(M0, turn(0, -over * Math.PI, 0));   // turns about its own middle, so it lands exactly where it started
        const bend = (x, y) => -0.05 * x * x + (0.018 + 0.10 * gust) * Math.sin(y * 2.3 + t * 0.8 + x * 1.4) + (0.008 + 0.04 * gust) * Math.sin(x * 3.6 - t * 0.6 + y) + 0.025 * x * y - hit * 0.09 * Math.exp(-((x - SPOT[0]) ** 2 + (y - SPOT[1]) ** 2) * 9);
        const sx = SPOT[0] + (1 - land) * 0.5, sy = SPOT[1] + (1 - land) * 0.55 + 0.03 * Math.sin(t * 1.1) * (1 - land), up = (1 - land) * 0.95;
        const z = bend(Math.min(sx, HALF), sy) + 0.006 + up;
        const lie = [-(bend(sx, sy + 0.05) - bend(sx, sy - 0.05)) / 0.1 * -1, -(bend(sx + 0.05, sy) - bend(sx - 0.05, sy)) / 0.1];
        const Z = mul(mul(mul(M0, move(sx, sy, z)), turn(lie[0] * land + (1 - land) * 0.35, lie[1] * land + (1 - land) * (0.75 + 0.12 * Math.sin(t * 0.9)), -0.16 - (1 - land) * 0.5)), scale(0.19));

        gl.viewport(0, 0, canvas.width, canvas.height); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); gl.enable(gl.DEPTH_TEST);
        gl.useProgram(paper.p); gl.bindVertexArray(paperV);
        gl.uniformMatrix4fv(paper.at.P, false, proj); gl.uniform1f(paper.at.gust, gust); gl.uniform2fv(paper.at.at, SPOT);
        gl.uniform1i(paper.at.ink, 0); gl.uniform1i(paper.at.foil, 1); gl.uniform1i(paper.at.ink2, 3);
        const leaf = (m, one, two, time, dent, shade, over) => {
          gl.uniform1f(paper.at.over, over);
          gl.uniformMatrix4fv(paper.at.M, false, m); gl.uniform1f(paper.at.t, time); gl.uniform1f(paper.at.hit, dent); gl.uniform3f(paper.at.seal, shade ? sx : 9, sy, up);
          gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, pages[one] || pages[0]); gl.activeTexture(gl.TEXTURE3); gl.bindTexture(gl.TEXTURE_2D, pages[two] || pages[0]);
          gl.drawElements(gl.TRIANGLES, gridIx.length, gl.UNSIGNED_SHORT, 0);
        };
        leaf(M, low, Math.min(low + 1, pages.length - 1), t, hit, true, over);
        if (wide && pages[1]) {   // the second sheet hangs beside the first and swings in just after it
          const late = (1 - share(age * 1.25 - 0.25)) ** 4;
          leaf(mul(move(1.02, 0.02 - drop * tall - late * 0.7 + 0.05 * Math.sin(t * 0.8 + 2), -proj.dist - 0.12), turn(-0.1 + my * 0.22 + 0.05 * Math.sin(t * 0.66 + 1), 0.24 + late * 1.4 + mx * 0.42 + 0.1 * Math.sin(t * 0.5 + 2), -0.04 + 0.03 * Math.sin(t * 0.6 + 1))), 1, 1, t + 4, 0, false, 0);
        }
        gl.useProgram(stamp.p); gl.bindVertexArray(sealV);
        gl.uniformMatrix4fv(stamp.at.M, false, Z); gl.uniformMatrix4fv(stamp.at.P, false, proj); gl.uniform1i(stamp.at.relief, 2);
        gl.drawArrays(gl.TRIANGLES, 0, disc.length / 6);
        if (!shown) { shown = true; canvas.classList.add('is-on'); box.classList.add('is-live'); fill(); }
      };
      const wake = () => { if (seen && !raf) { last = 0; raf = requestAnimationFrame(draw); } };

      new ResizeObserver(size2).observe(canvas); size2(); measure();
      new ResizeObserver(measure).observe(document.body); window.addEventListener('resize', measure); window.addEventListener('load', measure);
      pinned.addEventListener('change', () => { measure(); if (shown) fill(); });
      new IntersectionObserver(([e]) => { seen = e.isIntersecting; wake(); }, { threshold: 0.02 }).observe(canvas);
      if (fine) window.addEventListener('pointermove', (e) => { tx = (e.clientX / window.innerWidth) * 2 - 1; ty = (e.clientY / window.innerHeight) * 2 - 1; }, { passive: true });
      canvas.addEventListener('webglcontextlost', () => { seen = false; cancelAnimationFrame(raf); still(); });
    };
    // Begins when the sheet is close to the screen and the page has nothing better to do.
    const soon = window.requestIdleCallback || ((f) => setTimeout(f, 200));
    const near = new IntersectionObserver(([e]) => { if (e.isIntersecting) { near.disconnect(); soon(() => start().catch(still), { timeout: 700 }); } }, { rootMargin: '400px 0px' });
    near.observe(box === canvas.closest('.stage') ? canvas : box);
  }
}
