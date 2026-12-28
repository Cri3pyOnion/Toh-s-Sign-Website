// Compliance guides. Without this script the checklist is a plain list and the contents links still work.
// Wrapped in a block so its names don't clash with main.js.
{
  // ---------- Documents checklist: tick what you have, then send the list on WhatsApp ----------
  const docs = document.querySelector('[data-docs]');
  if (docs) {
    const boxes = [...docs.querySelectorAll('input[type="checkbox"]')];
    const foot = docs.querySelector('.gd-docs-foot');
    const count = docs.querySelector('[data-docs-count]');
    const send = docs.querySelector('[data-docs-send]');
    const base = send.getAttribute('href').split('?text=')[0];
    const update = () => {
      const have = boxes.filter((b) => b.checked).map((b) => '- ' + b.closest('.gd-doc').querySelector('label').textContent.trim());
      const missing = boxes.filter((b) => !b.checked).map((b) => '- ' + b.closest('.gd-doc').querySelector('label').textContent.trim());
      count.textContent = docs.dataset.countText.replace('{n}', have.length).replace('{t}', boxes.length);
      const text = [docs.dataset.intro, ...(have.length ? ['', docs.dataset.have, ...have] : []), ...(missing.length ? ['', docs.dataset.missing, ...missing] : [])].join('\n');
      send.setAttribute('href', `${base}?text=${encodeURIComponent(text)}`);
    };
    // Ticks stay in this browser tab, by position, so the English and Chinese page share them.
    const KEY = `docs:${location.pathname.split('/').pop().replace(/(-zh)?(\.html)?$/, '')}`;
    const keep = () => { try { sessionStorage.setItem(KEY, JSON.stringify(boxes.flatMap((b, i) => (b.checked ? [i] : [])))); } catch { /* private mode: the list still works */ } };
    try { const was = JSON.parse(sessionStorage.getItem(KEY)); if (Array.isArray(was)) boxes.forEach((b, i) => { b.checked = was.includes(i); }); } catch { /* nothing kept */ }
    boxes.forEach((b) => b.addEventListener('change', () => { update(); keep(); }));
    foot.hidden = false;
    update();
    // Phones: every group folds up behind its heading, which becomes a button. On wider screens the groups are plain lists.
    const phone = window.matchMedia('(max-width: 40rem)');
    const folds = [...docs.querySelectorAll('.gd-docs-group')].map((g, k) => {
      const title = g.querySelector('.gd-docs-title'), list = g.querySelector('.gd-doc-list');
      if (!title) return null;
      const words = [...title.childNodes], b = document.createElement('button'), label = document.createElement('span');
      list.id = `docs-group-${k + 1}`;
      b.type = 'button'; b.className = 'gd-fold'; b.setAttribute('aria-controls', list.id);
      const plus = document.querySelector('.svc-plus')?.cloneNode(true);
      b.append(label, ...(plus ? [plus] : []));
      const set = (open) => { b.setAttribute('aria-expanded', String(open)); list.hidden = !open; };
      b.addEventListener('click', () => set(b.getAttribute('aria-expanded') !== 'true'));
      return (on) => { if (on) { label.append(...words); title.append(b); set(false); } else { b.remove(); title.append(...words); list.hidden = false; } };
    }).filter(Boolean);
    const fold = () => folds.forEach((f) => f(phone.matches));
    if (phone.matches) fold();
    phone.addEventListener('change', fold);
    // Announce the count when a box is ticked (set after the first update, so nothing is read out on load).
    count.setAttribute('aria-live', 'polite');
  }

  // ---------- Common questions: open on wide screens, folded behind the question on phones ----------
  const asks = [...document.querySelectorAll('.lp-faq details')];
  if (asks.length) {
    const small = window.matchMedia('(max-width: 40rem)');
    const settle = () => asks.forEach((q) => { q.open = !small.matches; });
    settle();
    small.addEventListener('change', settle);
    requestAnimationFrame(() => requestAnimationFrame(() => document.querySelector('.lp-faq').classList.add('is-live')));
  }

  // ---------- Contents: mark the section you are reading ----------
  const links = [...document.querySelectorAll('.gd-toc a, .lp-side a')];
  const secs = links.map((a) => document.querySelector(a.getAttribute('href'))).filter(Boolean);
  if (secs.length) {
    let now = null, queued = false, chosen = null; // chosen: a clicked link wins when the page can't scroll far enough
    const mark = () => {
      queued = false;
      const line = parseFloat(getComputedStyle(document.documentElement).scrollPaddingTop) + 40;
      const atEnd = window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 2;
      const at = atEnd ? chosen || secs.at(-1) : secs.findLast((s) => s.getBoundingClientRect().top < line) || secs[0];
      if (at === now) return;
      now = at;
      links.forEach((a) => {
        if (a.getAttribute('href') === '#' + at.id) a.setAttribute('aria-current', 'true');
        else a.removeAttribute('aria-current');
      });
    };
    window.addEventListener('scroll', () => { if (!queued) { queued = true; requestAnimationFrame(mark); } }, { passive: true });
    links.forEach((a) => a.addEventListener('click', () => { chosen = document.querySelector(a.getAttribute('href')); mark(); }));
    ['wheel', 'touchmove', 'keydown'].forEach((t) => window.addEventListener(t, () => { chosen = null; }, { passive: true }));
    mark();
  }
}
