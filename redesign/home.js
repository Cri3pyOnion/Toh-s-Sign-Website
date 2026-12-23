// Homepage: the stage takes the colour of the service being read. An observer reports when a service crosses the line
// just below the middle of the screen, so nothing has to be measured while scrolling.
// The area above the screen counts too, which keeps jumps to a link correct.
{
  const stage = document.querySelector('.stage');
  const scenes = [...document.querySelectorAll('.license')];
  const passed = new Set();
  if (stage) {
    const eye = new IntersectionObserver((seen) => {
      seen.forEach((e) => { if (e.isIntersecting) passed.add(e.target); else passed.delete(e.target); });
      const now = scenes.findLast((s) => passed.has(s))?.dataset.license || 'open';
      if (stage.dataset.scene !== now) stage.dataset.scene = now;
    }, { rootMargin: '200000px 0px -45% 0px' });
    scenes.forEach((s) => eye.observe(s));
  }
}
