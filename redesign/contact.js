// Contact page. The chat asks one question at a time and writes the WhatsApp message from the answers.
// The answers stay in this browser tab until it is closed (so a reload or a change of language loses nothing). Nothing is sent; the finished text only opens in WhatsApp.
{
  // Open or closed, in Malaysian time: Monday to Friday, 8:30 am to 6:00 pm.
  const now = document.querySelector('.ct-now');
  if (now) {
    const tick = () => {
      const p = Object.fromEntries(new Intl.DateTimeFormat('en-GB', { timeZone: 'Asia/Kuala_Lumpur', weekday: 'short', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }).formatToParts(new Date()).map((x) => [x.type, x.value]));
      const mins = Number(p.hour) * 60 + Number(p.minute), day = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'].indexOf(p.weekday);
      const open = day < 5 && mins >= 510 && mins < 1080;
      now.querySelector('.ct-state').textContent = open ? now.dataset.open : now.dataset.closed;
      now.querySelector('.ct-time').textContent = `${p.hour}:${p.minute}`;
      now.classList.toggle('is-open', open); now.classList.add('is-live'); now.querySelector('.ct-tz').hidden = false;
    };
    tick(); setInterval(tick, 30000);
  }

  const form = document.querySelector('.chat');
  if (form) {
    const turns = [...form.querySelectorAll('.turn')], view = form.querySelector('.ct-preview'), go = form.querySelector('.ct-go'), composer = form.querySelector('.composer'), said = form.querySelector('.ct-said');
    const [hello, ...labels] = view.dataset.parts.split('|');
    const write = () => {
      const f = new FormData(form);
      const lines = ['topic', 'place', 'stage', 'more'].map((k, i) => [labels[i], (f.get(k) || '').toString().trim()]).filter(([, v]) => v).map(([l, v]) => l + v);
      const text = [hello, ...lines].join('\n');
      view.textContent = text; go.href = `${go.href.split('?')[0]}?text=${encodeURIComponent(text)}`;
    };
    // Kept by position, not by wording, so the answers carry over between English and Chinese.
    const KEY = 'contact-chat', more = form.querySelector('textarea');
    const keep = () => { try { sessionStorage.setItem(KEY, JSON.stringify({ picks: turns.map((t) => [...t.querySelectorAll('input')].findIndex((i) => i.checked)), more: more.value })); } catch { /* private mode: the chat works without it */ } };
    const restore = () => {
      let was; try { was = JSON.parse(sessionStorage.getItem(KEY)); } catch { was = null; }
      if (!was?.picks) return;
      turns.forEach((t, k) => { const i = t.querySelectorAll('input')[was.picks[k]]; if (i) { i.checked = true; t.classList.add('is-done'); } });
      more.value = was.more || '';
    };
    const answered = (t) => !!t.querySelector('input:checked');
    const show = () => { let ok = true; turns.forEach((t) => { t.hidden = !ok; ok = ok && answered(t); }); };
    turns.forEach((t) => {
      // A click or tap folds the options down to the answer. Arrow keys keep them open until focus moves on.
      t.addEventListener('click', (e) => {
        if (!e.target.matches('input') || !(e.detail > 0)) return;
        const moved = [e.target.closest('.ct-pill'), composer, ...document.querySelectorAll('.ct-side, .ct-more, .lp-cta')].map((el) => [el, el.getBoundingClientRect()]);
        t.classList.add('is-done');
        // The answer and the message box glide to their new places instead of jumping there.
        if (!matchMedia('(prefers-reduced-motion: reduce)').matches) requestAnimationFrame(() => moved.forEach(([el, was]) => {
          const is = el.getBoundingClientRect(), x = was.left - is.left, y = was.top - is.top;
          if (x || y) el.animate([{ translate: `${x}px ${y}px` }, { translate: '0 0' }], { duration: 360, easing: 'cubic-bezier(0.16, 1, 0.3, 1)' });
        }));
      });
      t.addEventListener('focusout', (e) => { if (answered(t) && e.relatedTarget && !t.contains(e.relatedTarget)) t.classList.add('is-done'); });
      t.querySelector('.turn-edit')?.addEventListener('click', () => { t.classList.remove('is-done'); t.querySelector('input:checked')?.focus(); });
    });
    form.addEventListener('input', () => { show(); write(); keep(); });
    // Screen readers hear the finished message after each answer, not on every key press. After the last question the message box comes into view.
    form.addEventListener('change', (e) => {
      said.textContent = view.textContent;
      if (e.target.name === 'stage') setTimeout(() => composer.scrollIntoView({ block: 'nearest', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth' }), 380);
    });
    form.addEventListener('submit', (e) => e.preventDefault());
    restore(); show(); write();
  }
}
