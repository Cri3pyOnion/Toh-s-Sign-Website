// On every page: the moving gradient behind the site, the header, the menu panel and the team deck.
const still = matchMedia('(prefers-reduced-motion:reduce)').matches;
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
// Runs f when el first comes into view.
const seen = (el, f, at = 0.3) => { const io = new IntersectionObserver((x) => { if (x.at(-1).isIntersecting) { io.disconnect(); f(); } }, { threshold: at }); io.observe(el); };
// Runs f(now) on every frame, but only while el is near the window and the page is showing. Off screen nothing runs at all.
const loop = (el, f, margin = '10%') => { let on = false, raf = 0; const tick = (n) => { raf = 0; if (!on || document.hidden) return; f(n); raf = requestAnimationFrame(tick); }, wake = () => { if (on && !raf && !document.hidden) raf = requestAnimationFrame(tick); }; new IntersectionObserver((v) => { on = v.at(-1).isIntersecting; wake(); }, { rootMargin: `${margin} 0px` }).observe(el); document.addEventListener('visibilitychange', wake); };
// Calls f once the WebGL program is linked, without making the page wait for the graphics card.
const linked = (g, P, f, bad) => { const par = g.getExtension('KHR_parallel_shader_compile'), look = () => { if (par && !g.getProgramParameter(P, par.COMPLETION_STATUS_KHR)) setTimeout(look, 60); else if (g.getProgramParameter(P, g.LINK_STATUS)) f(); else bad?.(); }; look(); };
// Calls f when the page has loaded, the gradient is up and the browser has a free moment. The heavier scenes start here, one after the other, so they never hold up reading or scrolling.
const calm = (() => { const wait = []; let open = false; const next = () => { if (wait.length) { wait.shift()(); (window.requestIdleCallback || setTimeout)(() => setTimeout(next, 120), { timeout: 900 }); } else open = true; }; const go = () => { const bg = document.getElementById('bg'), t0 = performance.now(), look = () => { if (!bg?.isConnected || bg.classList.contains('on') || performance.now() - t0 > 15000) next(); else setTimeout(look, 80); }; look(); }; if (document.readyState === 'complete') go(); else addEventListener('load', go); return (f) => { wait.push(f); if (open) { open = false; next(); } }; })();
// One switch for everything that moves by itself: the gradient, the city, the reviews, the team, the clients and the 3D objects. Every pause button on the site works it, and it is remembered for the visit.
const motion = { held: false, list: [], on(f) { this.list.push(f); f(this.held); }, set(held) { this.held = held; document.documentElement.classList.toggle('held', held); this.list.forEach((f) => f(held)); try { sessionStorage.setItem('held', held ? '1' : ''); } catch { /* private mode */ } } };
try { motion.held = !!sessionStorage.getItem('held'); } catch { /* private mode */ }
document.documentElement.classList.toggle('held', motion.held);
document.querySelectorAll('.pause').forEach((b) => { if (still) return; b.hidden = false; b.addEventListener('click', () => motion.set(!motion.held)); motion.on((held) => { b.setAttribute('aria-label', held ? b.dataset.play : b.dataset.pause); b.title = held ? b.dataset.play : b.dataset.pause; b.querySelector('path').setAttribute('d', held ? 'M4 2v12l9-6z' : 'M3.5 2.5h3v11h-3zM9.500 2.500h3v11h-3z'); }); });
// The alignment lines are part of the layout but never drawn. ?lines in the address shows them on every page of this visit, ?lines=off hides them again.
try { const l = new URLSearchParams(location.search).get('lines'); if (l !== null) sessionStorage.setItem('lines', l === 'off' ? '' : 'on'); document.documentElement.classList.toggle('lines', !!sessionStorage.getItem('lines')); } catch { /* private mode */ }
{
  // ---------- Gradient: flow.js paints it on a small canvas that is stretched over the window. It flows by itself and shifts as the page scrolls.
  // It runs in a worker, away from the page, and fades in over the plain CSS gradient, so reading and scrolling never wait for it. A browser that cannot do that runs the same file here. ----------
  requestAnimationFrame(() => setTimeout(() => {
    const cv = document.getElementById('bg'), src = document.querySelector('script[src*="site.js"]').src.replace('site.js', 'flow.js'), heard = (m) => { if (m === 'on') cv.classList.add('on'); else cv.remove(); };
    const start = (send) => { const tell = () => send({ y: scrollY / innerHeight, wide: innerWidth / innerHeight, held: motion.held, off: document.hidden, still }); tell(); addEventListener('scroll', tell, { passive: true }); addEventListener('resize', tell); document.addEventListener('visibilitychange', tell); motion.on(tell); };
    if (cv.transferControlToOffscreen) { const w = new Worker(src), off = cv.transferControlToOffscreen(); w.onmessage = (e) => heard(e.data); w.onerror = () => cv.remove(); w.postMessage({ canvas: off }, [off]); start((m) => w.postMessage(m)); }
    else { const x = document.createElement('script'); x.src = src; x.onload = () => start(window.Flow(cv, heard)); document.head.append(x); }
  }));

  // ---------- Header: steps aside on the way down, comes back on the way up ----------
  const bar = document.getElementById('bar'), panel = document.getElementById('panel'), float = document.querySelector('.float');
  let was = scrollY;
  const roll = () => { const y = scrollY; if (panel.classList.contains('open')) return; bar.classList.toggle('solid', y > 60); if (Math.abs(y - was) > 8) { bar.classList.toggle('away', y > was && y > 300); was = y; } };
  addEventListener('scroll', roll, { passive: true }); roll();
  // The round WhatsApp button steps aside at the foot of the page, and whenever a button, a card or another way to WhatsApp passes under it. On a phone or tablet it also steps aside while reading on, and comes back on the way up.
  if (float) { new IntersectionObserver((x) => float.classList.toggle('off', x.at(-1).isIntersecting)).observe(document.querySelector('.foot')); const under = new Set(), small = matchMedia('(max-width:1000px)'), clear = () => float.classList.toggle('aside', under.size > 0 || (small.matches && bar.classList.contains('away'))); addEventListener('scroll', clear, { passive: true }); const io = new IntersectionObserver((v) => { for (const e of v) under[e.isIntersecting ? 'add' : 'delete'](e.target); clear(); }, { rootMargin: '-78% 0px 0px 0px' }); document.querySelectorAll('main :is(.wall,.ab-say p,.team-end,.find-top,.kinds,.deck,.ck-opts,.rate .btn,.ask-go,.ct-ways .w,.spot-card,.cta,.apply,.docs-foot,.ck-nav,.ck-act,.ck-end,.prep .w,.flip)').forEach((e) => io.observe(e)); }

  // ---------- Menu panel ----------
  const menu = document.getElementById('menu'), services = document.getElementById('services-btn'), narrow = matchMedia('(max-width:47.5em)'), groups = [...panel.querySelectorAll('.mg')];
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
    // A card that waits out of sight stands at the outer edge: it leaves on the side it was on, and comes back on the side it is needed.
    const place = () => cards.forEach((c, i) => { const to = RING[(i - at + n) % n], from = +(c.dataset.slot ?? to); if (from === 9 && to !== 9) { c.style.transition = 'none'; c.dataset.side = to > 0 ? 'r' : 'l'; void c.offsetWidth; c.style.transition = ''; } else if (to === 9) c.dataset.side = from < 0 ? 'l' : 'r'; c.dataset.slot = to; });
    const go = (i) => { d.classList.remove('deal'); at = (i + n) % n; due = performance.now() + 4200; place(); };
    place(); if (flip) { flip.hidden = false; flip.addEventListener('click', (e) => { const b = e.target.closest('button[data-to]'); if (b) { used = true; go(at + +b.dataset.to); flip.querySelector('[role=status]').textContent = [...cards[at].querySelectorAll('b,span')].map((x) => x.textContent).filter(Boolean).join(', '); } }); }
    d.addEventListener('click', (e) => { const i = cards.findIndex((c) => c.contains(e.target)); if (i >= 0 && i !== at) { e.preventDefault(); used = true; go(i); } });
    // A swipe: the cards follow the finger, and turn on when it has gone far enough. A swipe the browser takes over (scrolling) lets go of them.
    let x0 = null; const drag = (x) => { d.classList.toggle('drag', x !== null); d.style.setProperty('--drag', `${(x || 0) * 0.45}px`); }, end = (x) => { x0 = null; drag(null); if (Math.abs(x) > 40) { used = true; go(at - Math.sign(x)); } };
    d.addEventListener('touchstart', (e) => { x0 = e.touches.length === 1 ? e.touches[0].clientX : null; }, { passive: true }); d.addEventListener('touchmove', (e) => { if (x0 !== null) drag(e.touches[0].clientX - x0); }, { passive: true });
    d.addEventListener('touchend', (e) => { if (x0 !== null) end(e.changedTouches[0].clientX - x0); }, { passive: true }); d.addEventListener('touchcancel', () => end(0), { passive: true });
    if (still) return;
    d.classList.add('wait', 'deal'); seen(d, () => d.classList.remove('wait'), 0.25); // the cards turn open from the middle outwards
    // Out of sight, the team deck goes back to the founder. In sight it turns by itself, waits under the pointer, and stops once someone has used it.
    new IntersectionObserver((v) => { const k = v.at(-1).intersectionRatio; if (k > 0.4 && !shown) due = performance.now() + 5000; shown = k > 0.4; if (!k && (at || used)) { used = false; go(0); } }, { threshold: [0, 0.41] }).observe(d);
    // One light for the whole deck: it follows the mouse, and wanders slowly by itself when there is none. The cards lean towards it.
    if (matchMedia('(max-width:700px)').matches) d.classList.add('glide');
    else { let mx = 0, my = 0, lx = null, ly = 0, mouse = false, last = 0, age = 0, odd = false;
      const area = d.closest('section'); area.addEventListener('pointermove', (e) => { if (e.pointerType === 'mouse') { mouse = true; mx = e.clientX; my = e.clientY; } }); area.addEventListener('pointerleave', () => { mouse = false; });
      loop(d, (now) => {
        if (motion.held && !mouse && lx !== null) { last = now; return; } odd = !odd; if (odd && !mouse) return; // without a mouse every other frame is enough
        const dt = Math.min(now - last, 100), r = d.getBoundingClientRect(); last = now; age += dt;
        const gx = mouse ? mx : r.left + r.width * (0.5 + 0.46 * Math.sin(age / 2600)), gy = mouse ? my : r.top + r.height * (0.36 + 0.3 * Math.sin(age / 1900 + 1)), k = lx === null ? 1 : 1 - Math.exp(-dt / (mouse ? 90 : 500));
        lx = lx === null ? gx : lx + (gx - lx) * k; ly += (gy - ly) * k;
        glass.map(([c]) => c.getBoundingClientRect()).forEach((b, i) => {
          const [, box, sh] = glass[i]; if (!b.width) return; const x = (lx - b.left) / b.width, y = (ly - b.top) / b.height;
          sh.style.setProperty('--px', `${(clamp(x, -1.2, 2.2) * 100).toFixed(1)}%`); sh.style.setProperty('--py', `${(clamp(y, -1, 2) * 100).toFixed(1)}%`);
          const far = Math.exp(-1.7 * Math.max(0, Math.abs(x - 0.5) - 0.5)), over = mouse && x > 0 && x < 1 && y > 0 && y < 1; box.style.setProperty('--ry', (clamp(x * 2 - 1, -1, 1) * far * (mouse ? 11 : 5)).toFixed(2)); box.style.setProperty('--rx', (clamp(y * 2 - 1, -1, 1) * far * (mouse ? -8 : -3)).toFixed(2)); box.classList.toggle('over', over);
        });
      }, '0%'); }
    d.addEventListener('pointerenter', (e) => { held = e.pointerType === 'mouse'; }); d.addEventListener('pointerleave', () => { held = false; due = performance.now() + 2500; }); setInterval(() => { if (shown && !held && !motion.held && !used && !document.hidden && performance.now() > due) go(at + 1); }, 250);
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
