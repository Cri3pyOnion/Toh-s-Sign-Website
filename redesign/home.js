// Homepage: the stage takes the colour of the service being read, and the big curves flatten as they rise.
{
  const stage = document.querySelector('.stage');
  const scenes = [...document.querySelectorAll('.license')];
  const curves = document.querySelectorAll('#about, #contact');
  const calm = !window.matchMedia('(prefers-reduced-motion: no-preference)').matches;
  let queued = false;
  const look = () => {
    queued = false;
    const h = window.innerHeight;
    let now = 'open';
    scenes.forEach((s) => { if (s.getBoundingClientRect().top < h * 0.55) now = s.dataset.license; });
    if (stage.dataset.scene !== now) stage.dataset.scene = now;
    if (!calm) curves.forEach((c) => c.style.setProperty('--arc', Math.min(Math.max(c.getBoundingClientRect().top / h, 0), 1).toFixed(3)));
  };
  if (stage) {
    window.addEventListener('scroll', () => { if (!queued) { queued = true; requestAnimationFrame(look); } }, { passive: true });
    window.addEventListener('resize', look); look();
  }
}
