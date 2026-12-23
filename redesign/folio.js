// Subpages. Every part reads the same without this script; it only adds picking, progress and movement.
{
  // Situations: pick the ones that fit, then send them in one WhatsApp message.
  const list = document.querySelector('.svc-sits[data-send]');
  const wa = document.querySelector('.svc-actions .btn-primary')?.getAttribute('href')?.split('?')[0];
  if (list && wa) {
    const items = [...list.children];
    const bar = document.createElement('div'); bar.className = 'svc-pick';
    const hint = document.createElement('p'); hint.className = 'sv-note'; hint.textContent = list.dataset.hint;
    // The message as it will arrive on WhatsApp. It repeats what is picked, so it is not read out again.
    const note = document.createElement('div'); note.className = 'wa-note'; note.setAttribute('aria-hidden', 'true');
    const first = document.createElement('p'), lines = document.createElement('ul'), wait = document.createElement('div');
    first.textContent = list.dataset.intro; wait.className = 'wa-wait'; wait.append(...[0, 1, 2].map(() => document.createElement('i')));
    note.append(first, lines, wait);
    const send = document.createElement('a'); send.className = 'btn'; send.target = '_blank'; send.rel = 'noopener'; send.hidden = true;
    const live = document.createElement('div'); live.setAttribute('aria-live', 'polite'); live.append(send);
    bar.append(hint, note, live);
    const update = () => {
      const picked = items.filter((li) => li.firstElementChild.getAttribute('aria-pressed') === 'true');
      items.forEach((li, k) => {
        const line = lines.querySelector(`[data-k="${k}"]`), on = picked.includes(li);
        if (on && !line) {
          const n = document.createElement('li'); n.dataset.k = k; n.textContent = li.textContent.trim();
          lines.insertBefore(n, [...lines.children].find((l) => Number(l.dataset.k) > k) || null);
        } else if (!on) line?.remove();
      });
      send.hidden = !picked.length; wait.hidden = picked.length === items.length;
      send.textContent = list.dataset.send.replace('{n}', picked.length);
      send.href = `${wa}?text=${encodeURIComponent([list.dataset.intro, ...picked.map((li) => `- ${li.textContent.trim()}`)].join('\n'))}`;
    };
    items.forEach((li) => {
      const b = document.createElement('button'); b.type = 'button'; b.setAttribute('aria-pressed', 'false');
      b.append(...li.childNodes); li.append(b);
      b.addEventListener('click', () => { b.setAttribute('aria-pressed', String(b.getAttribute('aria-pressed') !== 'true')); update(); });
    });
    list.classList.add('is-live'); document.querySelector('.sv-sits .container').append(bar); update();
  }

  // Documents: the certificate fills with writing as items are ticked, and is sealed when all are ready.
  const dossier = document.querySelector('.dossier');
  if (dossier) {
    const boxes = [...document.querySelectorAll('.gd-doc input')];
    const fill = () => {
      const part = boxes.filter((b) => b.checked).length / boxes.length;
      dossier.style.setProperty('--fill', part.toFixed(3)); dossier.style.setProperty('--full', part === 1 ? 1 : 0);
    };
    boxes.forEach((b) => b.addEventListener('change', fill)); fill();
  }

  // What is being read: the promise picture follows the scroll.
  const follow = (parts, line, onChange) => {
    let now = -1, queued = false;
    const read = () => {
      queued = false;
      const mark = window.innerHeight * line;
      const at = Math.max(parts.findLastIndex((s) => s.getBoundingClientRect().top < mark), 0);
      if (at !== now) { now = at; onChange(at); }
    };
    window.addEventListener('scroll', () => { if (!queued) { queued = true; requestAnimationFrame(read); } }, { passive: true });
    read();
  };
  const swap = document.querySelector('.swap');
  if (swap) {
    const items = [...swap.querySelectorAll('.promise')], stage = swap.querySelector('.swap-stage');
    // The stage gets its own copy of each plate; the pictures inside the list are for small screens.
    const plates = items.map((it) => { const c = it.querySelector('.plate').cloneNode(true); c.querySelector('img').loading = 'eager'; return stage.appendChild(c); });
    swap.classList.add('is-live');
    follow(items, 0.55, (at) => {
      swap.dataset.service = items[at].dataset.service;
      plates.forEach((p, k) => { p.classList.toggle('is-on', k === at); p.classList.toggle('is-past', k < at); });
    });
  }
}
