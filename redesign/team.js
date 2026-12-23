// Our team page. Everything here only adds movement; the page reads the same without it.
// Wrapped in a block so its names don't clash with main.js.
{
  const motionOK = window.matchMedia('(prefers-reduced-motion: no-preference)').matches;
  const finePointer = window.matchMedia('(hover: hover) and (pointer: fine)').matches;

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
}
