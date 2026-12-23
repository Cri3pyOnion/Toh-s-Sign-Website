// Subpages. Every part reads the same without this script; it only adds picking, progress and movement.
{
  // Situations: pick the ones that fit, then send them in one WhatsApp message.
  const list = document.querySelector('.svc-sits[data-send]');
  const wa = document.querySelector('.svc-actions .btn-primary')?.getAttribute('href')?.split('?')[0];
  if (list && wa) {
    const items = [...list.children];
    const bar = document.createElement('div'); bar.className = 'svc-pick';
    const hint = document.createElement('p'); hint.className = 'sv-note'; hint.textContent = list.dataset.hint;
    const send = document.createElement('a'); send.className = 'btn btn-ink'; send.target = '_blank'; send.rel = 'noopener'; send.hidden = true;
    bar.setAttribute('aria-live', 'polite'); bar.append(send);
    const update = () => {
      const on = items.filter((li) => li.firstElementChild.getAttribute('aria-pressed') === 'true').map((li) => `- ${li.textContent.trim()}`);
      send.hidden = !on.length;
      send.textContent = list.dataset.send.replace('{n}', on.length);
      send.href = `${wa}?text=${encodeURIComponent([list.dataset.intro, ...on].join('\n'))}`;
    };
    items.forEach((li) => {
      const b = document.createElement('button'); b.type = 'button'; b.setAttribute('aria-pressed', 'false');
      b.append(...li.childNodes); li.append(b);
      b.addEventListener('click', () => { b.setAttribute('aria-pressed', String(b.getAttribute('aria-pressed') !== 'true')); update(); });
    });
    list.classList.add('is-live'); document.querySelector('.sv-sits-side').append(hint); list.after(bar); update();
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

  // What is being read: the process number and the promise picture follow the scroll.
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
  const steps = [...document.querySelectorAll('.sv-step')], big = document.querySelector('.sv-big'), digit = big?.querySelector('span');
  if (digit) {
    document.querySelector('.sv-steps').classList.add('is-live');
    follow(steps, 0.5, (at) => {
      steps.forEach((s, k) => s.classList.toggle('is-now', k === at));
      digit.textContent = at + 1; digit.classList.remove('is-new'); void digit.offsetWidth; digit.classList.add('is-new');
      big.classList.toggle('is-last', at === steps.length - 1);
    });
  }
  const swap = document.querySelector('.swap');
  if (swap) {
    const items = [...swap.querySelectorAll('.promise')], stage = swap.querySelector('.swap-stage');
    // The stage gets its own copy of each plate; the pictures inside the list are for small screens.
    const plates = items.map((it) => { const c = it.querySelector('.plate').cloneNode(true); c.querySelector('img').loading = 'eager'; return stage.appendChild(c); });
    swap.classList.add('is-live');
    follow(items, 0.55, (at) => plates.forEach((p, k) => p.classList.toggle('is-on', k <= at)));
  }
}
