// Our team page. Everything here only adds movement; the page reads the same without it.
// Wrapped in a block so its names don't clash with main.js.
{
  const motionOK = window.matchMedia('(prefers-reduced-motion: no-preference)').matches;
  const finePointer = window.matchMedia('(hover: hover) and (pointer: fine)').matches;

  document.querySelectorAll('.wall-tile a').forEach((a, i) => a.style.setProperty('--i', i));

  // ---------- Certificates tilt a little toward the mouse ----------
  if (finePointer && motionOK) {
    document.querySelectorAll('.co-card').forEach((card) => {
      card.addEventListener('pointermove', (e) => {
        const r = card.getBoundingClientRect();
        const px = (e.clientX - r.left) / r.width - 0.5;
        const py = (e.clientY - r.top) / r.height - 0.5;
        card.style.setProperty('--ry', `${(px * 6).toFixed(2)}deg`);
        card.style.setProperty('--rx', `${(-py * 6).toFixed(2)}deg`);
      });
      card.addEventListener('pointerleave', () => { card.style.setProperty('--ry', '0deg'); card.style.setProperty('--rx', '0deg'); });
    });
  }

  // ---------- Scroll reveals ----------
  if (motionOK && 'IntersectionObserver' in window) {
    const groups = [['.tm-head'], ['.member'], ['.co-card'], ['.t-join-row'], ['.pager-link']];
    const targets = [];
    groups.forEach((sels) => {
      document.querySelectorAll(sels.join(',')).forEach((el, i) => {
        el.dataset.reveal = '';
        el.style.setProperty('--i', Math.min(i, 8));
        targets.push(el);
      });
    });
    const io = new IntersectionObserver((entries) => entries.forEach((e) => {
      if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); }
    }), { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
    targets.forEach((el) => {
      if (el.getBoundingClientRect().top < window.innerHeight * 0.92) el.classList.add('is-in');
      io.observe(el);
    });
    document.documentElement.classList.add('reveal-on');
  }
}
