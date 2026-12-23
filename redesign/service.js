// Service pages: tap the situations that fit, then send them in one WhatsApp message. Without this script they
// are a plain list. The drawing in the opening also leans a little toward the pointer.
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
  const art = document.querySelector('.svc-art');
  if (art && window.matchMedia('(prefers-reduced-motion: no-preference) and (hover: hover) and (pointer: fine)').matches) {
    window.addEventListener('pointermove', (e) => {
      art.style.setProperty('--tx', (e.clientX / window.innerWidth - 0.5).toFixed(3)); art.style.setProperty('--ty', (e.clientY / window.innerHeight - 0.5).toFixed(3));
    }, { passive: true });
  }
}
