// On every page: the moving gradient behind the site, the header, the menu panel and the team deck.
const still = matchMedia('(prefers-reduced-motion:reduce)').matches;
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
// Runs f when el first comes into view.
const seen = (el, f, at = 0.3) => { const io = new IntersectionObserver((x) => { if (x.at(-1).isIntersecting) { io.disconnect(); f(); } }, { threshold: at }); io.observe(el); };
// The alignment lines are part of the layout but never drawn. ?lines in the address shows them on every page of this visit, ?lines=off hides them again.
try { const l = new URLSearchParams(location.search).get('lines'); if (l !== null) sessionStorage.setItem('lines', l === 'off' ? '' : 'on'); document.documentElement.classList.toggle('lines', !!sessionStorage.getItem('lines')); } catch { /* private mode */ }
{
  // ---------- Gradient: a small WebGL picture stretched over the window. It flows by itself and shifts as the page scrolls. ----------
  const cv = document.getElementById('bg'), g = cv.getContext('webgl', { antialias: false });
  if (g) {
    const V = 'attribute vec2 a;void main(){gl_Position=vec4(a,0,1);}', F = `precision highp float;uniform float A,t,s;
vec3 ramp(float k){vec3 a=vec3(.0010,.0008,.0085),b=vec3(.0012,.0045,.046),c=vec3(.0045,.050,.30),e=vec3(.045,.27,.66),f=vec3(.34,.80,.90);return k<.25?mix(a,b,k/.25):k<.52?mix(b,c,(k-.25)/.27):k<.78?mix(c,e,(k-.52)/.26):mix(e,f,min(1.,(k-.78)/.22));}
void main(){vec2 u=gl_FragCoord.xy/vec2(320.,200.),p=(u-.5)*vec2(A,1.);p.y-=s*.42;p+=.22*vec2(sin(p.y*2.3+t*1.4),cos(p.x*1.6-t*1.1+s*.5))+.08*vec2(sin(p.y*4.7-t*1.7+s),sin(p.x*3.7+t*1.3));
float a=.5+.5*sin(dot(p,vec2(.55,1.))*2.9+t*.9+.6),b=.5+.5*sin(dot(p,vec2(1.25,-.75))*1.9-t*.7+s*.8+1.4),e=smoothstep(.37,.50,abs(u.x-.5))*step(1.2,A);
e*=1.-.92*smoothstep(.70,.88,u.y)*(1.-smoothstep(.05,.45,s));float c=mix(.57,.96,e),k=.04+.40*pow(a,5.)+1.05*pow(a*b,2.1)+.95*e*(.35+.65*b)*b;k=c*(1.-exp(-k*1.25/c));
vec3 o=ramp(clamp(k,0.,1.));o=mix(12.92*o,1.055*pow(max(o,1e-5),vec3(1./2.4))-.055,step(.0031308,o));gl_FragColor=vec4(o,1.);}`;
    const P = g.createProgram();
    for (const [k, x] of [[g.VERTEX_SHADER, V], [g.FRAGMENT_SHADER, F]]) { const o = g.createShader(k); g.shaderSource(o, x); g.compileShader(o); g.attachShader(P, o); }
    g.linkProgram(P); g.useProgram(P); g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW);
    const at = g.getAttribLocation(P, 'a'); g.enableVertexAttribArray(at); g.vertexAttribPointer(at, 2, g.FLOAT, false, 0, 0);
    const [A, t, s] = ['A', 't', 's'].map((n) => g.getUniformLocation(P, n));
    let sy = scrollY / innerHeight, last = 0;
    const paint = (time) => { const y = scrollY / innerHeight; sy = still ? 0 : sy + (y - sy) * 0.1; g.uniform1f(A, innerWidth / innerHeight); g.uniform1f(t, time); g.uniform1f(s, sy); g.drawArrays(g.TRIANGLES, 0, 3); };
    paint(1); addEventListener('resize', () => paint(1 + last * 0.0003));
    if (!still) { const tick = (n) => { if (n - last > 32) { last = n; paint(1 + n * 0.0003); } requestAnimationFrame(tick); }; requestAnimationFrame(tick); }
  } else cv.remove();

  // ---------- Header: steps aside on the way down, comes back on the way up ----------
  const bar = document.getElementById('bar'), panel = document.getElementById('panel'), float = document.querySelector('.float');
  let was = scrollY;
  const roll = () => { const y = scrollY; if (panel.classList.contains('open')) return; bar.classList.toggle('solid', y > 60); if (Math.abs(y - was) > 8) { bar.classList.toggle('away', y > was && y > 300); was = y; } };
  addEventListener('scroll', roll, { passive: true }); roll();
  if (float) new IntersectionObserver((x) => float.classList.toggle('off', x.at(-1).isIntersecting)).observe(document.querySelector('.legal'));

  // ---------- Menu panel ----------
  const menu = document.getElementById('menu'), services = document.getElementById('services-btn'), narrow = matchMedia('(max-width:760px)'), groups = [...panel.querySelectorAll('.mg')];
  const fold = () => groups.forEach((d) => { d.removeAttribute('name'); d.open = !narrow.matches; if (narrow.matches) d.setAttribute('name', 'mg'); d.querySelector('summary').tabIndex = narrow.matches ? 0 : -1; });
  fold(); narrow.addEventListener('change', fold);
  const opener = () => (narrow.matches ? menu : services);
  const set = (open) => {
    panel.classList.toggle('open', open); panel.inert = !open; bar.classList.remove('away'); document.documentElement.style.overflow = open ? 'hidden' : ''; bar.classList.toggle('solid', !open && scrollY > 60);
    for (const b of [menu, services]) b.setAttribute('aria-expanded', String(open)); menu.textContent = open ? menu.dataset.close : menu.dataset.open;
    if (open) panel.scrollTop = 0;
  };
  set(false);
  for (const b of [menu, services]) b.addEventListener('click', () => set(!panel.classList.contains('open')));
  panel.addEventListener('click', (e) => { if (e.target.closest('a') || !e.target.closest('.panel-in > *')) set(false); });
  addEventListener('keydown', (e) => { if (e.key === 'Escape' && panel.classList.contains('open')) { set(false); opener().focus(); } });
  document.addEventListener('focusin', (e) => { if (panel.classList.contains('open') && !panel.contains(e.target) && !bar.contains(e.target)) set(false); });

  // ---------- The team as a deck of cards: places 0 middle, 1 and -1 beside it, 2 and -2 outside, 9 out of sight behind the middle ----------
  document.querySelectorAll('.deck').forEach((d) => {
    const cards = [...d.children], flip = d.closest('section').querySelector('.flip'), n = cards.length, RING = [0, 1, 2, ...Array(n - 5).fill(9), -2, -1];
    // Each card gets a pane of its own, so that it can tilt inside its place, and the glass over it.
    const glass = cards.map((c) => { const box = document.createElement('figure'), i = document.createElement('i'); box.className = 'pane'; box.append(...c.childNodes); c.append(box); i.className = 'shine'; i.append(document.createElement('b')); box.append(i); return [c, box, i]; });
    let at = 0, held = false, used = false, shown = false, due = 0; // at: who stands in the middle; the founder to begin with
    const place = () => cards.forEach((c, i) => { c.dataset.slot = RING[(i - at + n) % n]; });
    const go = (i) => { d.classList.remove('deal'); at = (i + n) % n; due = performance.now() + 4200; place(); };
    place(); if (flip) { flip.hidden = false; flip.addEventListener('click', (e) => { const b = e.target.closest('button'); if (b) { used = true; go(at + +b.dataset.to); } }); }
    d.addEventListener('click', (e) => { const i = cards.findIndex((c) => c.contains(e.target)); if (i >= 0 && i !== at) { e.preventDefault(); used = true; go(i); } });
    let x0 = null; d.addEventListener('touchstart', (e) => { x0 = e.touches[0].clientX; }, { passive: true });
    d.addEventListener('touchend', (e) => { const x = e.changedTouches[0].clientX - x0; if (Math.abs(x) > 45) { used = true; go(at - Math.sign(x)); } }, { passive: true });
    if (still) return;
    d.classList.add('wait', 'deal'); seen(d, () => d.classList.remove('wait'), 0.25); // the cards turn open from the middle outwards
    // Out of sight, the team deck goes back to the founder. In sight it turns by itself, waits under the pointer, and stops once someone has used it.
    new IntersectionObserver((v) => { const k = v.at(-1).intersectionRatio; if (k > 0.4 && !shown) due = performance.now() + 5000; shown = k > 0.4; if (!k && (at || used)) { used = false; go(0); } }, { threshold: [0, 0.41] }).observe(d);
    // One light for the whole deck: it follows the mouse, and wanders slowly by itself when there is none. The cards lean towards it.
    { let mx = 0, my = 0, lx = null, ly = 0, mouse = false, last = 0;
      const area = d.closest('section'); area.addEventListener('pointermove', (e) => { if (e.pointerType === 'mouse') { mouse = true; mx = e.clientX; my = e.clientY; } }); area.addEventListener('pointerleave', () => { mouse = false; });
      const light = (now) => {
        requestAnimationFrame(light); if (!shown || document.hidden) { last = now; return; }
        const dt = Math.min(now - last, 100), r = d.getBoundingClientRect(); last = now;
        const gx = mouse ? mx : r.left + r.width * (0.5 + 0.46 * Math.sin(now / 2600)), gy = mouse ? my : r.top + r.height * (0.36 + 0.3 * Math.sin(now / 1900 + 1)), k = lx === null ? 1 : 1 - Math.exp(-dt / (mouse ? 90 : 500));
        lx = lx === null ? gx : lx + (gx - lx) * k; ly += (gy - ly) * k;
        glass.map(([c]) => c.getBoundingClientRect()).forEach((b, i) => {
          const [, box, sh] = glass[i]; if (!b.width) return; const x = (lx - b.left) / b.width, y = (ly - b.top) / b.height;
          sh.style.setProperty('--px', `${(clamp(x, -1.2, 2.2) * 100).toFixed(1)}%`); sh.style.setProperty('--py', `${(clamp(y, -1, 2) * 100).toFixed(1)}%`);
          const far = Math.exp(-1.7 * Math.max(0, Math.abs(x - 0.5) - 0.5)), over = mouse && x > 0 && x < 1 && y > 0 && y < 1; box.style.setProperty('--ry', (clamp(x * 2 - 1, -1, 1) * far * (mouse ? 11 : 5)).toFixed(2)); box.style.setProperty('--rx', (clamp(y * 2 - 1, -1, 1) * far * (mouse ? -8 : -3)).toFixed(2)); box.classList.toggle('over', over);
        });
      }; requestAnimationFrame(light); }
    d.addEventListener('pointerenter', (e) => { held = e.pointerType === 'mouse'; }); d.addEventListener('pointerleave', () => { held = false; due = performance.now() + 2500; }); setInterval(() => { if (shown && !held && !used && !document.hidden && performance.now() > due) go(at + 1); }, 250);
  });

  // ---------- Opening hours: open or closed now, in Malaysian time (8 hours ahead all year). head.js does the same sum before the first paint. ----------
  document.querySelectorAll('.ct-now').forEach((now) => {
    const tick = () => {
      const t = new Date(Date.now() + 288e5), mins = t.getUTCHours() * 60 + t.getUTCMinutes(), day = t.getUTCDay(), open = day > 0 && day < 6 && mins >= 510 && mins < 1080;
      now.querySelector('.ct-state').textContent = open ? now.dataset.open : now.dataset.closed; now.querySelector('.ct-time').textContent = t.toISOString().slice(11, 16);
      now.classList.toggle('is-open', open); now.classList.add('is-live'); document.documentElement.classList.toggle('is-after-hours', !open);
    };
    tick(); setInterval(tick, 30000);
  });

  // The message card leans a little towards the pointer.
  const msg = document.getElementById('msg');
  if (msg && !still) msg.closest('section').addEventListener('pointermove', (e) => { msg.style.setProperty('--mx', e.clientX / innerWidth * 2 - 1); msg.style.setProperty('--my', e.clientY / innerHeight * 2 - 1); });
}
