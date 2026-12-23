// Service pages: tap the situations that fit, then send them in one WhatsApp message. Without this script they
// are a plain list.
{
  const list = document.querySelector('.svc-sits[data-send]');
  const wa = document.querySelector('.svc-hero .btn-primary')?.getAttribute('href')?.split('?')[0];
  if (list && wa) {
    const items = [...list.children];
    const bar = document.createElement('div'); bar.className = 'svc-pick';
    const hint = document.createElement('p'); hint.textContent = list.dataset.hint;
    const send = document.createElement('a'); send.className = 'btn btn-ink'; send.target = '_blank'; send.rel = 'noopener'; send.hidden = true;
    bar.setAttribute('aria-live', 'polite'); bar.append(hint, send);
    const update = () => {
      const on = items.filter((li) => li.firstElementChild.getAttribute('aria-pressed') === 'true').map((li) => `- ${li.textContent.trim()}`);
      hint.hidden = on.length > 0; send.hidden = !on.length;
      send.textContent = list.dataset.send.replace('{n}', on.length);
      send.href = `${wa}?text=${encodeURIComponent([list.dataset.intro, ...on].join('\n'))}`;
    };
    items.forEach((li) => {
      const b = document.createElement('button'); b.type = 'button'; b.setAttribute('aria-pressed', 'false');
      b.append(...li.childNodes); li.append(b);
      b.addEventListener('click', () => { b.setAttribute('aria-pressed', String(b.getAttribute('aria-pressed') !== 'true')); update(); });
    });
    list.classList.add('is-live'); list.after(bar); update();
  }
  // Documents: each tick slides a page up out of the folder; when all are ticked the folder is sealed.
  const docs = document.querySelector('.sv-docs'), folder = docs?.querySelector('.folder');
  if (folder) {
    const boxes = [...docs.querySelectorAll('input[type="checkbox"]')], pages = [...folder.querySelectorAll('.pg')];
    const fill = () => {
      const part = boxes.filter((b) => b.checked).length / boxes.length;
      pages.forEach((p, k) => p.style.setProperty('--on', part > 0 && part >= k / pages.length ? 1 : 0));
      folder.style.setProperty('--fill', part.toFixed(3)); folder.style.setProperty('--full', part === 1 ? 1 : 0);
    };
    boxes.forEach((b) => b.addEventListener('change', fill)); fill();
  }

  // Process: the large number shows the step being read.
  const stepsBox = document.querySelector('.sv-steps');
  if (stepsBox) {
    const list = [...stepsBox.querySelectorAll('.sv-step')], big = stepsBox.querySelector('.sv-big'), digit = big.querySelector('span');
    let now = -1, queued = false;
    const read = () => {
      queued = false;
      const mid = window.innerHeight * 0.5;
      const at = Math.max(list.findLastIndex((s) => s.getBoundingClientRect().top < mid), 0);
      if (at === now) return;
      now = at;
      list.forEach((s, k) => s.classList.toggle('is-now', k === at));
      digit.textContent = at + 1; digit.classList.remove('is-new'); void digit.offsetWidth; digit.classList.add('is-new');
      big.classList.toggle('is-last', at === list.length - 1);
    };
    stepsBox.classList.add('is-live');
    window.addEventListener('scroll', () => { if (!queued) { queued = true; requestAnimationFrame(read); } }, { passive: true });
    read();
  }
}
