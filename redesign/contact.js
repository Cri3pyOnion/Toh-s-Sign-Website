// Contact page: "open now" in Malaysian time (Monday to Friday, 8:30 am to 6:00 pm), and the message builder.
// Nothing is stored or sent here; the finished text only opens in WhatsApp.
{
  const now = document.querySelector('.ct-now');
  if (now) {
    const tick = () => {
      const p = Object.fromEntries(new Intl.DateTimeFormat('en-GB', { timeZone: 'Asia/Kuala_Lumpur', weekday: 'short', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }).formatToParts(new Date()).map((x) => [x.type, x.value]));
      const mins = Number(p.hour) * 60 + Number(p.minute);
      const open = !['Sat', 'Sun'].includes(p.weekday) && mins >= 510 && mins < 1080;
      now.textContent = `${open ? now.dataset.open : now.dataset.closed} · ${p.hour}:${p.minute} ${now.dataset.tz}`;
      now.classList.toggle('is-open', open); now.hidden = false;
    };
    tick(); setInterval(tick, 30000);
  }
  const box = document.querySelector('.ct-build');
  if (box) {
    const form = box.querySelector('form'), view = box.querySelector('.ct-preview'), go = box.querySelector('.ct-go');
    const [hello, ...labels] = view.dataset.parts.split('|');
    const write = () => {
      const f = new FormData(form);
      const lines = ['topic', 'place', 'stage', 'more'].map((k, i) => [labels[i], (f.get(k) || '').toString().trim()]).filter(([, v]) => v).map(([l, v]) => l + v);
      const text = [hello, ...(lines.length ? ['', ...lines] : [])].join('\n');
      view.textContent = text; go.href = `${go.href.split('?')[0]}?text=${encodeURIComponent(text)}`;
    };
    form.addEventListener('input', write); form.addEventListener('submit', (e) => e.preventDefault());
    box.hidden = false; write();
  }
}
