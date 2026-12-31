// License pages, About, legal pages, contact and "page not found": the 3D object, the checklist, the lit-up steps, the section bar.
{
  // ---------- The group's 3D object, with this page's own piece pulled out in gold. On the license check it comes together with each answer. ----------
  for (const cv of document.querySelectorAll('.obj')) {
    const view = window.Shapes?.(cv); if (!view) { cv.hidden = true; continue; }
    let key = cv.dataset.shape, age = 0, apart = 0, last = performance.now(), mx = 0, tx = 0, came = 0;
    const checking = 'check' in cv.dataset, hot = () => (checking ? -1 : view.get(key).pieces - 1 - +cv.dataset.hot); let goal = 1;
    const KIND = { shop: 'premises', food: 'trade', night: 'fnb', factory: 'industry', warehouse: 'premises', hotel: 'premises', sign: 'signs', event: 'fnb' };
    if (checking) document.querySelector('.ck').addEventListener('step', ({ detail: { at, kind } }) => { const k = KIND[kind] || 'premises'; if (k !== key) { key = k; came = 0; apart = 1; } goal = [1, 0.7, 0.4, 0.15][at] ?? 0; });
    addEventListener('pointermove', (e) => { mx = e.clientX / innerWidth * 2 - 1; });
    const paint = (now) => {
      view.clear(); if (!view.get(key)) { last = now; return; }
      const dt = still ? 1e4 : Math.min(120, Math.max(1, now - last)); last = now; if (!motion.held) age += dt; const W = cv.clientWidth, H = cv.clientHeight, go = (a, b, ms) => a + (b - a) * (1 - Math.exp(-dt / ms));
      came = go(came, 1, 420); tx = go(tx, mx, 200); if (came > 0.8) apart = go(apart, goal, 520);
      view.draw({ key, x: W / 2, y: H / 2, height: H * 0.8, width: W * 0.8, apart, turn: tx * 0.6 + (1 - came) * 2.4, hot: apart > 0.4 ? hot() : -1, ease: 1 - Math.exp(-dt / 160), alpha: clamp(came * 1.3), back: (1 - came) * 3, time: still ? 0.6 : age / 1000 });
    };
    if (still) { view.when(() => paint(0)); addEventListener('resize', () => paint(0)); if (checking) document.querySelector('.ck').addEventListener('step', () => paint(0)); } else loop(cv, paint, '0%');
  }

  // ---------- Documents: tick what you have, then send the list on WhatsApp. Ticks stay in this browser tab, by position, so both languages share them. ----------
  const docs = document.querySelector('[data-docs]');
  if (docs) {
    const boxes = [...docs.querySelectorAll('input')], count = docs.querySelector('[data-docs-count]'), send = docs.querySelector('[data-docs-send]'), base = send.href.split('?')[0], words = (b) => `- ${b.nextElementSibling.textContent.trim()}`;
    const parts = [...docs.querySelectorAll('.dg')].map((g) => { const own = [...g.querySelectorAll('input')], h = g.querySelector('h3'); let out = null; if (h) { const name = document.createElement('b'); name.append(...h.childNodes); name.style.font = 'inherit'; out = document.createElement('span'); h.append(name, ' ', out); } return { own, out }; });
    const update = () => {
      // A page for several kinds of business (data-pick): the first group is for everyone, any other counts only once something in it is ticked.
      const asked = 'pick' in docs.dataset ? parts.filter(({ own }, k) => k === 0 || own.some((b) => b.checked)).flatMap((x) => x.own) : boxes, have = boxes.filter((b) => b.checked), missing = asked.filter((b) => !b.checked);
      count.textContent = docs.dataset.countText.replace('{n}', have.length).replace('{t}', asked.length); docs.querySelector('.docs-bar').style.setProperty('--have', have.length / asked.length);
      parts.forEach(({ own, out }) => { if (out) out.textContent = docs.dataset.groupText.replace('{n}', own.filter((b) => b.checked).length).replace('{t}', own.length); });
      send.href = `${base}?text=${encodeURIComponent([docs.dataset.intro, ...(have.length ? ['', docs.dataset.have, ...have.map(words)] : []), ...(missing.length ? ['', docs.dataset.missing, ...missing.map(words)] : [])].join('\n'))}`;
    };
    const KEY = `docs:${location.pathname.split('/').pop().replace(/(-zh)?(\.html)?$/, '')}`;
    try { const was = JSON.parse(sessionStorage.getItem(KEY)); if (Array.isArray(was)) boxes.forEach((b, i) => { b.checked = was.includes(i); }); } catch { /* nothing kept */ }
    docs.addEventListener('change', () => { update(); try { sessionStorage.setItem(KEY, JSON.stringify(boxes.flatMap((b, i) => (b.checked ? [i] : [])))); } catch { /* private mode: the list still works */ } });
    docs.querySelector('.docs-foot').hidden = false; update(); count.setAttribute('aria-live', 'polite');
  }

  // ---------- Steps light up while reading down ----------
  const way = document.querySelector('.way');
  if (way) {
    const steps = [...way.children];
    if (still) steps.forEach((s) => s.classList.add('lit'));
    else { let q = 0; const light = () => { q = 0; steps.forEach((s) => s.classList.toggle('lit', s.getBoundingClientRect().top < innerHeight * 0.68)); }; addEventListener('scroll', () => { q = q || requestAnimationFrame(light); }, { passive: true }); light(); }
  }

  // ---------- The section being read is marked in the bar (license pages) or the contents list (legal pages) ----------
  const links = [...document.querySelectorAll('#dock a, .law nav a')], secs = links.map((a) => document.getElementById(a.hash.slice(1)));
  if (links.length) {
    const nav = document.getElementById('dock'), dock = document.querySelector('.dock'); let now = -1, q = 0, chosen = -1;
    const mark = () => {
      q = 0; const end = innerHeight + scrollY > document.querySelector('main').offsetTop + document.querySelector('main').offsetHeight + 40;
      const i = chosen >= 0 ? chosen : end ? secs.length - 1 : Math.max(0, secs.findLastIndex((s) => s.getBoundingClientRect().top < innerHeight * 0.4));
      if (dock) dock.classList.toggle('off', (document.querySelector('.cta') || document.querySelector('.foot')).getBoundingClientRect().top < innerHeight * 0.95 || document.querySelector('.top').getBoundingClientRect().bottom > innerHeight * 0.6);
      if (i === now) return; now = i; links.forEach((a, k) => { if (k === i) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
      if (nav) nav.scrollTo({ left: links[i && links[i].offsetLeft + links[i].offsetWidth - links[i - 1].offsetLeft < nav.clientWidth - 40 ? i - 1 : i].offsetLeft - nav.offsetLeft - 8, behavior: still ? 'instant' : 'smooth' });
    };
    if (nav) { const ends = () => { nav.classList.toggle('start', nav.scrollLeft < 4); nav.classList.toggle('end', nav.scrollLeft + nav.clientWidth > nav.scrollWidth - 4); }; nav.addEventListener('scroll', ends, { passive: true }); new ResizeObserver(ends).observe(nav); }
    links.forEach((a, k) => a.addEventListener('click', () => { chosen = k; mark(); })); for (const n of ['wheel', 'touchmove', 'keydown']) addEventListener(n, () => { chosen = -1; }, { passive: true });
    addEventListener('scroll', () => { q = q || requestAnimationFrame(mark); }, { passive: true }); mark();
  }

  // ---------- Clients: each row twice, so it can glide without a gap ----------
  if (!still) document.querySelectorAll('.run ul').forEach((u) => [...u.children].forEach((li) => { const c = li.cloneNode(true); c.setAttribute('aria-hidden', 'true'); c.querySelector('img').alt = ''; u.append(c); }));

  // ---------- Parts further down rise in as they are reached ----------
  if (!still) document.querySelectorAll('.body>section, .ab-say p, .ab-facts dl div, .cos, .roles li, .apply, .ct-ways .w>*, .ct-more .w>*, .cta .w').forEach((e) => { if (e.getBoundingClientRect().top < innerHeight * 0.95) return; e.classList.add('rise'); seen(e, () => e.classList.add('in'), 0.05); });
}
