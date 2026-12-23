// Homepage opening: a licence sheet in 3D, and an amber seal that stamps it.
// Plain WebGL, no library. Draws only while the stage is on screen. Reduced motion, data saver, very small
// devices and browsers without WebGL get the still picture instead (class "is-still" on the hero).
{
  const hero = document.querySelector('.stage');
  const canvas = document.querySelector('.cert-canvas');
  const calm = !window.matchMedia('(prefers-reduced-motion: no-preference)').matches;
  const weak = navigator.connection?.saveData || (navigator.deviceMemory || 8) <= 2 || (navigator.hardwareConcurrency || 8) <= 2;
  const gl = !calm && !weak && canvas?.getContext('webgl2', { antialias: true, alpha: true, premultipliedAlpha: true });
  const still = () => hero?.classList.add('is-still');

  if (!gl) still();
  else {
    const start = async () => {
      const words = canvas.dataset;
      const face = '"Plus Jakarta Sans", "PingFang SC", "Microsoft YaHei", sans-serif';
      try { await Promise.race([document.fonts.load(`600 80px ${face}`), new Promise((r) => setTimeout(r, 1500))]); } catch { /* system font is fine */ }

      // ---------- Pictures: the sheet, its foil lines, and the seal's relief ----------
      const NAVY = '#00357a';
      const W = 1024, H = 1434;
      const page = (w, h, fill) => {
        const c = document.createElement('canvas'); c.width = w; c.height = h;
        const x = c.getContext('2d'); x.fillStyle = fill; x.fillRect(0, 0, w, h); return x;
      };
      const rosette = (x, cx, cy, R, A, m, copies) => {
        for (let k = 0; k < copies; k += 1) {
          const turn = (k * Math.PI * 2) / m / copies;
          x.beginPath();
          for (let i = 0; i <= 720; i += 1) {
            const a = (i / 720) * Math.PI * 2;
            const r = R + A * Math.cos(m * a);
            x.lineTo(cx + r * Math.cos(a + turn), cy + r * Math.sin(a + turn));
          }
          x.stroke();
        }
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

      // One sheet per service, each with its own paper colour and drawing, taken from the page's own list.
      const looks = { business: ['#fffaf0', '#00357a'], entertainment: ['#101d5c', '#ffffff'], advertisement: ['#ffbd59', '#00265c'], engineering: ['#0c4da6', '#ffffff'], other: ['#e6f0fd', '#00357a'] };
      const services = [...document.querySelectorAll('.license')];
      const picture = (src) => new Promise((r) => { const i = new Image(); i.onload = () => r(i); i.onerror = () => r(null); i.src = src; });
      const drawings = await Promise.all(services.map(async (s) => {
        // The drawings move by themselves on the page; on the sheet they are used finished, without their animation.
        const text = await fetch(s.querySelector('.art').getAttribute('src')).then((r) => r.text());
        return picture(`data:image/svg+xml;charset=utf-8,${encodeURIComponent(text.replace(/<style>[\s\S]*?<\/style>/, ''))}`);
      }));
      const serviceSheet = (s, k) => {
        const [paperTone, ink] = looks[s.dataset.license];
        const x = page(W, H, paperTone);
        x.strokeStyle = ink; x.lineWidth = 1.3; x.globalAlpha = 0.5; waves(x, 70); x.globalAlpha = 1;
        x.fillStyle = ink; x.textAlign = 'left'; x.textBaseline = 'alphabetic'; x.font = `600 70px ${face}`;
        const name = s.querySelector('.license-link').textContent.trim(), bits = /[\u4e00-\u9fff]/.test(name) ? [...name] : name.split(/(?<= )/);
        const rows = ['']; bits.forEach((b) => { if (x.measureText(rows[rows.length - 1] + b).width > 730) rows.push(b); else rows[rows.length - 1] += b; });
        rows.forEach((row, i) => x.fillText(row, 158, 236 + i * 78));
        if (drawings[k]) x.drawImage(drawings[k], 152, 430, 720, 684);
        return x;
      };

      const sheet = page(W, H, '#f8f5ec');
      sheet.strokeStyle = NAVY; sheet.lineWidth = 1.3;
      sheet.globalAlpha = 0.17; rosette(sheet, W / 2, 790, 330, 60, 18, 8); rosette(sheet, W / 2, 790, 200, 72, 12, 10);
      sheet.globalAlpha = 0.6; waves(sheet, 70);
      sheet.globalAlpha = 1; sheet.fillStyle = NAVY; sheet.textAlign = 'center'; sheet.textBaseline = 'alphabetic';
      if ('letterSpacing' in sheet) sheet.letterSpacing = '2px';
      sheet.font = `600 30px ${face}`; sheet.fillText('Toh’s Sign', W / 2, 210);
      let size = 128; do { size -= 2; sheet.font = `600 ${size}px ${face}`; } while (sheet.measureText(words.title).width > 700);
      sheet.fillText(words.title, W / 2, 365);
      sheet.globalAlpha = 0.34;
      [[560, 640], [624, 700], [688, 560], [820, 700], [884, 640], [948, 420]].forEach(([y, w]) => sheet.fillRect((W - w) / 2, y, w, 7));

      const foil = page(W, H, '#000');
      foil.strokeStyle = '#fff'; foil.lineWidth = 7; foil.strokeRect(112, 112, W - 224, H - 224);
      foil.lineWidth = 2.5; foil.strokeRect(128, 128, W - 256, H - 256); foil.strokeRect(34, 34, W - 68, H - 68);
      foil.fillStyle = '#fff'; foil.fillRect(158, 1226, 250, 5);

      const S = 512, relief = page(S, S, '#808080');
      relief.strokeStyle = '#e8e8e8'; relief.lineWidth = 1.6; rosette(relief, S / 2, S / 2, 196, 26, 24, 5);
      relief.fillStyle = '#8c8c8c'; relief.beginPath(); relief.arc(S / 2, S / 2, 158, 0, 7); relief.fill();
      relief.strokeStyle = '#fff'; relief.lineWidth = 6; relief.beginPath(); relief.arc(S / 2, S / 2, 158, 0, 7); relief.stroke();
      relief.fillStyle = '#fff'; relief.textAlign = 'center'; relief.textBaseline = 'middle';
      size = 92; do { size -= 2; relief.font = `600 ${size}px ${face}`; } while (relief.measureText(words.seal).width > 268);
      relief.fillText(words.seal, S / 2, S / 2 + 4);
      relief.fillRect(S / 2 - 70, S / 2 - 72, 140, 5); relief.fillRect(S / 2 - 70, S / 2 + 68, 140, 5);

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
        float bend(vec2 p){ return -0.17*p.x*p.x + (0.07+0.16*gust)*sin(p.y*2.3 + t*1.15 + p.x*1.4) + (0.03+0.06*gust)*sin(p.x*3.6 - t*0.9 + p.y) + 0.07*p.x*p.y - hit*0.09*exp(-dot(p-at,p-at)*9.0) + hit*0.02*sin(length(p-at)*14.0 - t*18.0); }`;
      const LIGHT = `vec3 L = normalize(vec3(-0.45,0.75,0.8));
        float env(vec3 r){ return 0.52 + 0.4*smoothstep(0.1,0.75,sin(r.x*3.2 + r.y*2.4 + 0.5)) + 1.0*pow(max(dot(r,L),0.0),18.0); }`;
      const make = (vs, fs) => {
        const p = gl.createProgram();
        [[gl.VERTEX_SHADER, vs], [gl.FRAGMENT_SHADER, fs]].forEach(([type, src]) => {
          const s = gl.createShader(type); gl.shaderSource(s, `#version 300 es\nprecision highp float;\n${src}`); gl.compileShader(s); gl.attachShader(p, s);
        });
        gl.linkProgram(p);
        if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p) || 'link');
        const at = {}; for (let i = 0; i < gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i += 1) { const u = gl.getActiveUniform(p, i).name; at[u] = gl.getUniformLocation(p, u); }
        return { p, at };
      };
      const paper = make(`in vec2 pos, uv; uniform mat4 M, P; out vec2 v; out vec2 q; out vec3 n, w; ${BEND}
        void main(){ float e=0.01, z=bend(pos); v=uv; q=pos;
          n=mat3(M)*normalize(vec3(bend(pos-vec2(e,0))-bend(pos+vec2(e,0)), bend(pos-vec2(0,e))-bend(pos+vec2(0,e)), 2.0*e));
          vec4 k=M*vec4(pos,z,1); w=k.xyz; gl_Position=P*k; }`,
      `in vec2 v, q; in vec3 n, w; uniform sampler2D ink, ink2, foil; uniform vec2 at; uniform vec3 seal; out vec4 o; ${LIGHT}
        void main(){ bool f=gl_FrontFacing; vec3 N=normalize(n)*(f?1.0:-1.0); vec3 E=normalize(-w); vec3 r=reflect(-E,N); vec2 u=f?v:vec2(1.0-v.x,v.y);
          float d=0.5+0.56*max(dot(N,L),0.0); vec3 c=(f?texture(ink,u).rgb:texture(ink2,u).rgb)*d*vec3(1.0,0.99,0.985) + 0.07*pow(max(dot(r,L),0.0),10.0);
          c=mix(c, vec3(1.0,0.74,0.35)*env(r)*1.25, texture(foil,u).r);
          float far=clamp(seal.z,0.0,1.6); float s=length(q-seal.xy-vec2(0.10,-0.14)*far);
          c*=1.0-(0.5-0.28*min(far,1.0))*(1.0-smoothstep(0.17-0.1*far,0.27+0.32*far,s));
          o=vec4(c,1); }`);
      const stamp = make(`in vec3 pos, nor; uniform mat4 M, P; out vec3 n, w; out vec2 v;
        void main(){ v=pos.xy; n=mat3(M)*nor; vec4 k=M*vec4(pos,1); w=k.xyz; gl_Position=P*k; }`,
      `in vec3 n, w; in vec2 v; uniform sampler2D relief; uniform mat4 M; out vec4 o; ${LIGHT}
        float h(vec2 p){ return texture(relief, vec2(p.x,-p.y)*0.5+0.5).r; }
        void main(){ vec3 N=normalize(n); float e=0.007; float top=step(length(v),0.93);
          vec3 b=vec3(h(v-vec2(e,0))-h(v+vec2(e,0)), h(v-vec2(0,e))-h(v+vec2(0,e)), 0)*top*1.15;
          N=normalize(N+normalize(mat3(M)[0])*b.x+normalize(mat3(M)[1])*b.y);
          vec3 r=reflect(normalize(w),N); float f=0.55+0.6*max(dot(N,L),0.0); float up=mix(0.5,h(v),top);
          vec3 c=mix(vec3(0.93,0.60,0.20),vec3(1.0,0.80,0.45),up)*(f*0.72+env(r)*0.5);
          o=vec4(c,1); }`);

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
      const sheets = [sheet, ...services.map(serviceSheet)], pages = sheets.map(() => gl.createTexture());
      const upload = (x, tex, unit) => {
        gl.activeTexture(gl.TEXTURE0 + unit); gl.bindTexture(gl.TEXTURE_2D, tex);
        gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, x.canvas); gl.generateMipmap(gl.TEXTURE_2D);
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR);
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
        if (aniso) gl.texParameterf(gl.TEXTURE_2D, aniso.TEXTURE_MAX_ANISOTROPY_EXT, 8);
      };
      sheets.forEach((x, i) => upload(x, pages[i], 0));
      upload(foil, gl.createTexture(), 1); upload(relief, gl.createTexture(), 2);

      // ---------- Matrices ----------
      const mul = (a, b) => { const o = new Float32Array(16); for (let c = 0; c < 4; c += 1) for (let r = 0; r < 4; r += 1) for (let k = 0; k < 4; k += 1) o[c * 4 + r] += a[k * 4 + r] * b[c * 4 + k]; return o; };
      const move = (x, y, z) => new Float32Array([1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, x, y, z, 1]);
      const scale = (s) => new Float32Array([s, 0, 0, 0, 0, s, 0, 0, 0, 0, s, 0, 0, 0, 0, 1]);
      const turn = (x, y, z) => {
        const [a, b, c, d, e, f] = [Math.cos(x), Math.sin(x), Math.cos(y), Math.sin(y), Math.cos(z), Math.sin(z)];
        return mul(mul(new Float32Array([c, 0, -d, 0, 0, 1, 0, 0, d, 0, c, 0, 0, 0, 0, 1]), new Float32Array([1, 0, 0, 0, 0, a, b, 0, 0, -b, a, 0, 0, 0, 0, 1])), new Float32Array([e, f, 0, 0, -f, e, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]));
      };

      // ---------- Life ----------
      const SPOT = [0.36, -0.62];
      const pinned = window.matchMedia('(min-width: 64.01rem)');
      const fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
      const ease = (a, b, v) => { const k = Math.min(Math.max((v - a) / (b - a), 0), 1); return k * k * (3 - 2 * k); };
      let page3 = 0, land = 0, gust = 0, lastY = window.scrollY, p = 0, hit = 0, stamped = false, mx = 0, my = 0, tx = 0, ty = 0, seen = false, raf = 0, last = 0, clock = 0, played = 0, proj = null;

      const size2 = () => {
        const d = Math.min(window.devicePixelRatio || 1, 2), w = Math.round(canvas.clientWidth * d), h = Math.round(canvas.clientHeight * d);
        if (!w || !h) return;
        if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; }
        const fy = 1 / Math.tan(0.26), a = w / h;
        proj = new Float32Array([fy / a, 0, 0, 0, 0, fy, 0, 0, 0, 0, -1.02, -1, 0, 0, -0.2, 0]);
        proj.dist = Math.max(pinned.matches ? 5.15 : 4.6, 3.5 / a);   // step back on narrow stages so nothing is cut
      };
      // Which sheet is up: 0 is the opening licence, 1 to 5 the services. The fraction in between is the page turning.
      const goal = () => {
        if (!pinned.matches) return 0;
        const h = window.innerHeight;
        return services.reduce((n, e) => n + Math.min(Math.max((h * 0.9 - e.getBoundingClientRect().top) / (h * 0.7), 0), 1), 0);
      };
      const draw = (now) => {
        raf = seen ? requestAnimationFrame(draw) : 0;
        const dt = Math.min(now - (last || now), 50); last = now; clock += dt / 1000; played += dt;
        if (!proj) return;
        const k = 1 - Math.exp(-dt / 130);
        page3 += (goal() - page3) * k; mx += (tx - mx) * k * 0.6; my += (ty - my) * k * 0.6;
        const y0 = window.scrollY; gust += (Math.min(Math.abs(y0 - lastY) / 45, 1) - gust) * (1 - Math.exp(-dt / 240)); lastY = y0;
        const near = Math.round(page3), rest = Math.abs(page3 - near) < 0.045;
        const low = Math.min(Math.floor(page3 + 0.0005), pages.length - 1), frac = Math.min(Math.max(page3 - low, 0), 1);
        const over = ease(0, 1, frac);
        // The seal lifts while the page turns and comes down again once the sheet has settled.
        p = Math.min(Math.max(p + (rest && played > 900 ? dt / 950 : -dt / 420), 0), 1);
        land = p * p * (2.7 * p - 1.7) * 0.35 + p * p * p * 0.65; land = Math.min(Math.max(land, 0), 1);
        const down = p > 0.985;
        if (down && !stamped) hit = 1;
        stamped = down; hit *= Math.exp(-dt / 190);
        const t = clock, side = pinned.matches ? 0.06 : 0;
        const spot = move(side, (pinned.matches ? -0.1 : 0) + 0.05 * Math.sin(t * 0.9), -proj.dist - hit * 0.14 - Math.sin(over * Math.PI) * 0.5);
        const sway = [-0.12 + my * 0.22 + 0.05 * Math.sin(t * 0.7) - gust * 0.12, -0.34 + mx * 0.42 + 0.1 * Math.sin(t * 0.55), 0.05 + 0.035 * Math.sin(t * 0.63) + Math.sin(over * Math.PI) * 0.16];
        const M0 = mul(spot, turn(...sway)), M = mul(spot, turn(sway[0], sway[1] - over * Math.PI, sway[2]));
        const bend = (x, y) => -0.17 * x * x + (0.07 + 0.16 * gust) * Math.sin(y * 2.3 + t * 1.15 + x * 1.4) + (0.03 + 0.06 * gust) * Math.sin(x * 3.6 - t * 0.9 + y) + 0.07 * x * y - hit * 0.09 * Math.exp(-((x - SPOT[0]) ** 2 + (y - SPOT[1]) ** 2) * 9);
        const sx = SPOT[0] + (1 - land) * 0.5, sy = SPOT[1] + (1 - land) * 0.55 + 0.03 * Math.sin(t * 1.1) * (1 - land), up = (1 - land) * 0.95;
        const z = bend(Math.min(sx, HALF), sy) + 0.006 + up;
        const lie = [-(bend(sx, sy + 0.05) - bend(sx, sy - 0.05)) / 0.1 * -1, -(bend(sx + 0.05, sy) - bend(sx - 0.05, sy)) / 0.1];
        const Z = mul(mul(mul(M0, move(sx, sy, z)), turn(lie[0] * land + (1 - land) * 0.35, lie[1] * land + (1 - land) * (0.75 + 0.12 * Math.sin(t * 0.9)), -0.16 - (1 - land) * 0.5)), scale(0.235));

        gl.viewport(0, 0, canvas.width, canvas.height); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); gl.enable(gl.DEPTH_TEST);
        gl.useProgram(paper.p); gl.bindVertexArray(paperV);
        gl.uniformMatrix4fv(paper.at.M, false, M); gl.uniformMatrix4fv(paper.at.P, false, proj);
        gl.uniform1f(paper.at.t, t); gl.uniform1f(paper.at.hit, hit); gl.uniform1f(paper.at.gust, gust);
        gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, pages[low]); gl.activeTexture(gl.TEXTURE3); gl.bindTexture(gl.TEXTURE_2D, pages[Math.min(low + 1, pages.length - 1)]); gl.uniform1i(paper.at.ink2, 3); gl.uniform2fv(paper.at.at, SPOT); gl.uniform3f(paper.at.seal, sx, sy, up);
        gl.uniform1i(paper.at.ink, 0); gl.uniform1i(paper.at.foil, 1);
        gl.drawElements(gl.TRIANGLES, gridIx.length, gl.UNSIGNED_SHORT, 0);
        gl.useProgram(stamp.p); gl.bindVertexArray(sealV);
        gl.uniformMatrix4fv(stamp.at.M, false, Z); gl.uniformMatrix4fv(stamp.at.P, false, proj); gl.uniform1i(stamp.at.relief, 2);
        gl.drawArrays(gl.TRIANGLES, 0, disc.length / 6);
        canvas.classList.add('is-on');
      };
      const wake = () => { if (seen && !raf) { last = 0; raf = requestAnimationFrame(draw); } };

      new ResizeObserver(size2).observe(canvas); size2();
      new IntersectionObserver(([e]) => { seen = e.isIntersecting; wake(); }, { threshold: 0.05 }).observe(canvas);
      if (fine) window.addEventListener('pointermove', (e) => { tx = (e.clientX / window.innerWidth) * 2 - 1; ty = (e.clientY / window.innerHeight) * 2 - 1; }, { passive: true });
      canvas.addEventListener('webglcontextlost', () => { seen = false; cancelAnimationFrame(raf); still(); });
    };
    start().catch(still);
  }
}
