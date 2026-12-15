// Compliance guides. Without this script the checklist is a plain list and the contents links still work.
// Wrapped in a block so its names don't clash with main.js.
{
  const motionOK = window.matchMedia('(prefers-reduced-motion: no-preference)').matches;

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
      const text = [docs.dataset.intro, '', docs.dataset.have, ...(have.length ? have : ['-']), '', docs.dataset.missing, ...(missing.length ? missing : ['-'])].join('\n');
      send.setAttribute('href', `${base}?text=${encodeURIComponent(text)}`);
    };
    boxes.forEach((b) => b.addEventListener('change', update));
    foot.hidden = false;
    update();
    // Announce the count when a box is ticked (set after the first update, so nothing is read out on load).
    count.setAttribute('aria-live', 'polite');
  }

  // ---------- Contents: mark the section you are reading ----------
  const links = [...document.querySelectorAll('.gd-toc a')];
  const secs = links.map((a) => document.querySelector(a.getAttribute('href'))).filter(Boolean);
  if (links.length && 'IntersectionObserver' in window) {
    const seen = new Map();
    const spy = new IntersectionObserver((entries) => {
      entries.forEach((e) => seen.set(e.target.id, e.isIntersecting));
      const first = secs.find((s) => seen.get(s.id));
      if (!first) return;
      links.forEach((a) => {
        if (a.getAttribute('href') === '#' + first.id) a.setAttribute('aria-current', 'true');
        else a.removeAttribute('aria-current');
      });
    }, { rootMargin: '-20% 0px -70% 0px' });
    secs.forEach((s) => spy.observe(s));
  }

  // ---------- Scroll reveals ----------
  if (motionOK && 'IntersectionObserver' in window) {
    const groups = [['.gd-sec'], ['.gd-step'], ['.gd-rel li']];
    const targets = [];
    groups.forEach((sels) => {
      document.querySelectorAll(sels.join(',')).forEach((el, i) => {
        el.dataset.reveal = '';
        el.style.setProperty('--i', Math.min(i, 6));
        targets.push(el);
      });
    });
    const io = new IntersectionObserver((entries) => entries.forEach((e) => {
      if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); }
    }), { rootMargin: '0px 0px -6% 0px', threshold: 0.05 });
    targets.forEach((el) => {
      if (el.getBoundingClientRect().top < window.innerHeight * 0.92) el.classList.add('is-in');
      io.observe(el);
    });
    document.documentElement.classList.add('reveal-on');
  }
}
