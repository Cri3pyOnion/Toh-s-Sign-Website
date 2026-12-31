// License and guide pages (and the contents list of the legal pages). Without this script the checklist is a plain list and the contents links still work.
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
    // Each headed group shows how many of its own items are ticked, so ticks stay visible while it is folded.
    const tallies = [...docs.querySelectorAll('.gd-docs-group')].flatMap((g) => {
      const title = g.querySelector('.gd-docs-title');
      if (!title) return [];
      const out = document.createElement('span');
      out.className = 'gd-group-count';
      title.append(' ', out);
      return [{ out, own: [...g.querySelectorAll('input[type="checkbox"]')] }];
    });
    // A page that covers several kinds of business (data-pick): the first group is for everyone, any other counts only once something in it is ticked,
    // so a pet shop’s message does not ask about papers for importing meat.
    const groups = [...docs.querySelectorAll('.gd-docs-group')].map((g) => [...g.querySelectorAll('input[type="checkbox"]')]);
    const update = () => {
      const asked = 'pick' in docs.dataset ? groups.filter((own, k) => k === 0 || own.some((b) => b.checked)).flat() : boxes;
      const have = boxes.filter((b) => b.checked).map((b) => '- ' + b.closest('.gd-doc').querySelector('label').textContent.trim());
      const missing = asked.filter((b) => !b.checked).map((b) => '- ' + b.closest('.gd-doc').querySelector('label').textContent.trim());
      count.textContent = docs.dataset.countText.replace('{n}', have.length).replace('{t}', asked.length);
      tallies.forEach(({ out, own }) => { out.textContent = docs.dataset.groupText.replace('{n}', own.filter((b) => b.checked).length).replace('{t}', own.length); });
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
    // Phones: each group folds behind its heading, which becomes a button, and the first starts open. On wider screens the groups are plain lists.
    const phone = window.matchMedia('(max-width: 40rem)');
    const folds = [...docs.querySelectorAll('.gd-docs-group')].map((g, k) => {
      const title = g.querySelector('.gd-docs-title'), list = g.querySelector('.gd-doc-list');
      if (!title) return null;
      const tally = title.querySelector('.gd-group-count');
      const words = [...title.childNodes].filter((n) => n !== tally && n.textContent.trim()), b = document.createElement('button'), label = document.createElement('span');
      label.className = 'gd-fold-name';
      list.id = `docs-group-${k + 1}`;
      b.type = 'button'; b.className = 'gd-fold'; b.setAttribute('aria-controls', list.id);
      b.append(label);
      const set = (open) => { b.setAttribute('aria-expanded', String(open)); list.hidden = !open; };
      b.addEventListener('click', () => set(b.getAttribute('aria-expanded') !== 'true'));
      return (on) => {
        if (on) { label.append(...words); b.append(' ', tally); title.replaceChildren(b); set(k === 0); }
        else { title.replaceChildren(...words, ' ', tally); list.hidden = false; }
      };
    }).filter(Boolean);
    const fold = () => folds.forEach((f) => f(phone.matches));
    if (phone.matches) fold();
    phone.addEventListener('change', fold);
    // Announce the count when a box is ticked (set after the first update, so nothing is read out on load).
    count.setAttribute('aria-live', 'polite');
  }

  // ---------- Common questions: closed until pressed; the opening moves only once the page has settled ----------
  const asks = document.querySelector('.lp-faq');
  if (asks) requestAnimationFrame(() => requestAnimationFrame(() => asks.classList.add('is-live')));

  // ---------- Contents ----------
  const jump = document.querySelector('.lp-jump'), more = document.querySelector('.gd-sections'), panel = document.getElementById('gd-panel');
  // Phones and tablets: the button in the bottom bar opens the same list just above it.
  if (more && panel) {
    panel.append(document.querySelector('.lp-side ol').cloneNode(true));
    more.hidden = false;
    const isOpen = () => !panel.hidden;
    const set = (open) => { panel.hidden = !open; more.setAttribute('aria-expanded', String(open)); };
    more.addEventListener('click', () => set(!isOpen()));
    // A chosen link closes the list, and the browser then moves on to that part of the page, the keyboard position with it.
    panel.addEventListener('click', (e) => { if (e.target.closest('a')) { more.focus({ preventScroll: true }); set(false); } });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && isOpen()) { set(false); more.focus({ preventScroll: true }); } });
    document.addEventListener('pointerdown', (e) => {
      if (!isOpen() || panel.contains(e.target) || more.contains(e.target)) return;
      set(false);
      // A tap on something that takes no focus itself gives the focus back to the button.
      document.addEventListener('click', () => setTimeout(() => { if (document.activeElement === document.body) more.focus({ preventScroll: true }); }), { once: true });
    });
    // Moving on with the Tab key closes it too, so it never hides what comes next.
    panel.addEventListener('focusout', (e) => { if (isOpen() && e.relatedTarget && !panel.contains(e.relatedTarget) && e.relatedTarget !== more) set(false); });
    window.matchMedia('(max-width: 68rem)').addEventListener('change', () => set(false));
  }
  jump?.addEventListener('click', (e) => { if (e.target.closest('a')) jump.open = false; });

  // Mark the section being read, in every copy of the list. A section counts from the moment its top passes a line a little above the middle
  // of the window; the last one also once the end of the page is in view. The browser reports the crossings, so nothing is measured on scroll.
  const links = [...document.querySelectorAll(':is(.lp-side, .lp-jump, .gd-panel) a')];
  const secs = [...document.querySelectorAll('.lp-main > section[id]')];
  if (secs.length && 'IntersectionObserver' in window) {
    let now = null, atEnd = false, chosen = document.getElementById(location.hash.slice(1)); // chosen: a link just used wins until the visitor scrolls on
    if (!secs.includes(chosen)) chosen = null;
    const past = new Set();
    const mark = () => {
      const at = chosen || (atEnd ? secs.at(-1) : secs.findLast((s) => past.has(s))) || secs[0];
      if (at === now) return;
      now = at;
      links.forEach((a) => {
        if (a.getAttribute('href') === '#' + at.id) a.setAttribute('aria-current', 'true');
        else a.removeAttribute('aria-current');
      });
    };
    const line = new IntersectionObserver((all) => { all.forEach((e) => { if (e.isIntersecting) past.add(e.target); else past.delete(e.target); }); mark(); }, { rootMargin: '1000000px 0px -65% 0px' });
    secs.forEach((s) => line.observe(s));
    new IntersectionObserver(([e]) => { atEnd = e.isIntersecting; mark(); }, { threshold: 1 }).observe(document.querySelector('.foot-legal'));
    links.forEach((a) => a.addEventListener('click', () => { chosen = document.getElementById(a.hash.slice(1)); mark(); }));
    ['wheel', 'touchmove', 'keydown'].forEach((t) => window.addEventListener(t, () => { chosen = null; }, { passive: true }));
    mark();
  }
}
