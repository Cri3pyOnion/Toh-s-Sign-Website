// Contact page. The chat asks one question at a time and writes the WhatsApp message from the answers.
// The answers stay in this browser tab until it is closed (so a reload or a change of language loses nothing). Nothing is sent; the finished text only opens in WhatsApp.
{
  // Open or closed, in Malaysian time: Monday to Friday, 8:30 am to 6:00 pm.
  const now = document.querySelector('.ct-now');
  if (now) {
    const tick = () => {
      const t = new Date(Date.now() + 288e5), mins = t.getUTCHours() * 60 + t.getUTCMinutes(), day = t.getUTCDay(); // Malaysia is 8 hours ahead all year; head.js does the same sum before the first paint
      const open = day > 0 && day < 6 && mins >= 510 && mins < 1080;
      now.querySelector('.ct-state').textContent = open ? now.dataset.open : now.dataset.closed;
      now.querySelector('.ct-time').textContent = t.toISOString().slice(11, 16);
      now.classList.toggle('is-open', open); now.classList.add('is-live');
      document.documentElement.classList.toggle('is-after-hours', !open); // shows the line that a message can still be sent
    };
    tick(); setInterval(tick, 30000);
  }

  const form = document.querySelector('.chat');
  if (form) {
    const turns = [...form.querySelectorAll('.turn')], view = form.querySelector('.ct-preview'), go = form.querySelector('.ct-go'), composer = form.querySelector('.composer'), said = form.querySelector('.ct-said');
    const [hello, ...labels] = view.dataset.parts.split('|');
    const write = () => {
      // Read from the fields themselves: collecting them with FormData makes the browser lay out the page, and this also runs while it loads.
      const lines = ['topic', 'place', 'stage', 'more'].map((k, i) => [labels[i], form.elements[k].value.trim()]).filter(([, v]) => v).map(([l, v]) => l + v);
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
    // The shared speed and curve (tokens.css), read at the first answer: asking for them while the page loads would make the browser work out every style early.
    let speed; const glide = () => { if (!speed) { const css = getComputedStyle(document.documentElement); speed = { duration: parseFloat(css.getPropertyValue('--dur-long')), easing: css.getPropertyValue('--ease-out').trim() }; } return speed; };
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
          if (x || y) el.animate([{ translate: `${x}px ${y}px` }, { translate: '0 0' }], glide());
        }));
      });
      t.addEventListener('focusout', (e) => { if (answered(t) && e.relatedTarget && !t.contains(e.relatedTarget)) t.classList.add('is-done'); });
      t.querySelector('.turn-edit')?.addEventListener('click', () => { t.classList.remove('is-done'); t.querySelector('input:checked')?.focus(); });
    });
    // A question that has just appeared comes into view, with the message box under it when both fit on the screen; after the last question, the message box itself. Focus stays where it is.
    const calm = matchMedia('(prefers-reduced-motion: reduce)');
    const reveal = (t) => setTimeout(() => {
      if (form.contains(document.activeElement) && document.activeElement.matches(':focus-visible')) return; // from the keyboard the chosen answer stays in view, and the Tab key brings the next question
      const from = t.getBoundingClientRect().top, to = composer.getBoundingClientRect().bottom, room = innerHeight - 120; // 120: the header and a little air
      (t === turns.at(-1) || to - from <= room ? composer : t).scrollIntoView({ block: 'nearest', behavior: calm.matches ? 'instant' : 'smooth' });
    }, calm.matches ? 0 : glide().duration); // after the answers have folded away
    form.addEventListener('input', () => {
      const waiting = turns.find((t) => t.hidden);
      show(); write(); keep();
      if (waiting && !waiting.hidden) reveal(waiting);
    });
    // Reached with the Tab key, the last question is brought in whole: for a text box the browser itself only makes sure that the first line shows.
    more.addEventListener('keyup', (e) => { if (e.key === 'Tab') more.closest('.turn').scrollIntoView({ block: 'nearest', behavior: 'instant' }); });
    // Screen readers hear the finished message after each answer, not on every key press.
    form.addEventListener('change', () => { said.textContent = view.textContent; });
    form.addEventListener('submit', (e) => e.preventDefault());
    restore(); show(); write();
    document.documentElement.classList.remove('is-restoring'); // set in head.js: the answers are back, so the chat may show
  }
}
