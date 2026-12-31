// On every page: the moving gradient behind the site, the header, the menu panel and the team portraits.
const still = matchMedia('(prefers-reduced-motion:reduce)').matches;
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
// Runs f when el first comes into view.
const seen = (el, f, at = 0.3) => { const io = new IntersectionObserver((x) => { if (x.at(-1).isIntersecting) { io.disconnect(); f(); } }, { threshold: at }); io.observe(el); };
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

  // ---------- Portraits: the one pointed at, tapped or reached with the keyboard opens ----------
  const faces = document.getElementById('faces');
  if (faces) {
    const all = [...faces.children], on = (i) => all.forEach((x, k) => x.classList.toggle('on', k === i));
    on(0); all.forEach((x, i) => ['pointerenter', 'focus', 'click'].forEach((n) => x.addEventListener(n, () => on(i))));
    if (!still) { faces.classList.add('wait'); seen(faces, () => faces.classList.remove('wait'), 0.12); }
  }
  // The message card leans a little towards the pointer.
  const msg = document.getElementById('msg');
  if (msg && !still) msg.closest('section').addEventListener('pointermove', (e) => { msg.style.setProperty('--mx', e.clientX / innerWidth * 2 - 1); msg.style.setProperty('--my', e.clientY / innerHeight * 2 - 1); });
}
