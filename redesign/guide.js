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
    boxes.forEach((b) => b.addEventListener('change', update));
    foot.hidden = false;
    update();
    // Announce the count when a box is ticked (set after the first update, so nothing is read out on load).
    count.setAttribute('aria-live', 'polite');
  }

  // ---------- Contents: mark the section you are reading ----------
  const links = [...document.querySelectorAll('.gd-toc a')];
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
