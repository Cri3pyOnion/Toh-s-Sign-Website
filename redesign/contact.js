// Contact page. The chat asks one question at a time and writes the WhatsApp message from the answers.
// Nothing is stored or sent here; the finished text only opens in WhatsApp.
{
  // Open or closed, in Malaysian time: Monday to Friday, 8:30 am to 6:00 pm.
  const now = document.querySelector('.ct-now'), week = document.querySelector('.week');
  if (now) {
    const tick = () => {
      const p = Object.fromEntries(new Intl.DateTimeFormat('en-GB', { timeZone: 'Asia/Kuala_Lumpur', weekday: 'short', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }).formatToParts(new Date()).map((x) => [x.type, x.value]));
      const mins = Number(p.hour) * 60 + Number(p.minute), day = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'].indexOf(p.weekday);
      const open = day < 5 && mins >= 510 && mins < 1080;
      now.querySelector('.ct-state').textContent = open ? now.dataset.open : now.dataset.closed;
      now.querySelector('.ct-time').textContent = `${p.hour}:${p.minute}`;
      now.classList.toggle('is-open', open); now.classList.add('is-live'); now.querySelector('.ct-tz').hidden = false;
      week?.querySelectorAll('li').forEach((li, i) => li.classList.toggle('is-today', i === day));
    };
    tick(); setInterval(tick, 30000);
  }

  const form = document.querySelector('.chat');
  if (form) {
    const turns = [...form.querySelectorAll('.turn')], view = form.querySelector('.ct-preview'), go = form.querySelector('.ct-go');
    const [hello, ...labels] = view.dataset.parts.split('|');
    const write = () => {
      const f = new FormData(form);
      const lines = ['topic', 'place', 'stage', 'more'].map((k, i) => [labels[i], (f.get(k) || '').toString().trim()]).filter(([, v]) => v).map(([l, v]) => l + v);
      const text = [hello, ...lines].join('\n');
      view.textContent = text; go.href = `${go.href.split('?')[0]}?text=${encodeURIComponent(text)}`;
    };
    const answered = (t) => !!t.querySelector('input:checked');
    const show = () => { let ok = true; turns.forEach((t) => { t.hidden = !ok; ok = ok && answered(t); }); };
    turns.forEach((t) => {
      // A click or tap folds the options down to the answer. Arrow keys keep them open until focus moves on.
      t.addEventListener('click', (e) => { if (e.target.matches('input') && e.detail > 0) t.classList.add('is-done'); });
      t.addEventListener('focusout', (e) => { if (answered(t) && e.relatedTarget && !t.contains(e.relatedTarget)) t.classList.add('is-done'); });
      t.querySelector('.turn-edit')?.addEventListener('click', () => { t.classList.remove('is-done'); t.querySelector('input:checked')?.focus(); });
    });
    form.addEventListener('input', () => { show(); write(); });
    form.addEventListener('submit', (e) => e.preventDefault());
    show(); write();
  }
}
