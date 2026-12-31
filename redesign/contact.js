// Contact page. The form writes the WhatsApp message, and the phone beside it shows each line as it is added.
// The answers stay in this browser tab until it is closed (so a reload or a change of language loses nothing). Nothing is sent; the finished text only opens in WhatsApp.
{
  const form = document.querySelector('.ask'), view = document.querySelector('.ct-preview'), phone = document.querySelector('.fone-in'), spot = document.querySelector('.spot');
  if (form && view) {
    const go = form.querySelector('.ct-go'), said = form.querySelector('.ct-said'), more = form.elements.more, picks = ['topic', 'place', 'stage'].map((n) => form.elements[n]);
    const [hello, ...labels] = view.dataset.parts.split('|'); let shown = [hello], text = hello;
    const write = (quiet) => {
      const lines = [hello, ...[...picks, more].map((f, i) => [labels[i], f.value.trim()]).filter(([, v]) => v).map(([l, v]) => l + v)];
      text = lines.join('\n'); go.href = `${go.href.split('?')[0]}?text=${encodeURIComponent(text)}`;
      // Only a line that is new or changed is written again; the details follow the typing without an effect.
      view.replaceChildren(...lines.map((l) => { const s = document.createElement('span'); s.textContent = l; if (!quiet && !still && !shown.includes(l) && !l.startsWith(labels[3])) s.className = 'new'; return s; }));
      shown = lines;
    };
    // Kept by position, not by wording, so the answers carry over between English and Chinese.
    const KEY = 'contact-chat', keep = () => { try { sessionStorage.setItem(KEY, JSON.stringify({ picks: picks.map((p) => p.selectedIndex - 1), more: more.value })); } catch { /* private mode: the form works without it */ } };
    try { const was = JSON.parse(sessionStorage.getItem(KEY)); if (was?.picks) { picks.forEach((p, i) => { p.selectedIndex = Math.max(0, Math.min(p.length - 1, (was.picks[i] ?? -1) + 1)); }); more.value = was.more || ''; } } catch { /* nothing kept */ }
    form.addEventListener('input', () => { write(); keep(); });
    // Screen readers hear the finished message after each answer, not on every key press.
    form.addEventListener('change', () => { said.textContent = text; });
    form.addEventListener('submit', (e) => e.preventDefault());
    write(true);
  }
  // The phone turns a little towards the mouse and the light on its glass goes with it.
  if (phone && !still && matchMedia('(hover:hover)').matches) {
    const light = phone.querySelector('.shine'); let mx = null, my = 0, x = 0.5, y = 0.3, last = performance.now();
    addEventListener('pointermove', (e) => { if (e.pointerType === 'mouse') { mx = e.clientX / innerWidth; my = e.clientY / innerHeight; } }, { passive: true });
    loop(phone, (now) => {
      const dt = Math.min(120, now - last), k = 1 - Math.exp(-dt / 180); last = now; if (mx === null || motion.held || Math.abs(mx - x) + Math.abs(my - y) < 0.0005) return;
      x += (mx - x) * k; y += (my - y) * k;
      phone.style.setProperty('--ry', ((x - 0.5) * 22).toFixed(2)); phone.style.setProperty('--rx', ((0.5 - y) * 10).toFixed(2)); light.style.setProperty('--px', `${(x * 100).toFixed(1)}%`); light.style.setProperty('--py', `${(y * 100).toFixed(1)}%`);
    });
  }
  if (spot) seen(spot, () => spot.classList.add('on'), 0.25);
}
