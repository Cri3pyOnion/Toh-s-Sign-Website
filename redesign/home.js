// Homepage: the stage takes the colour of the service being read.
{
  const stage = document.querySelector('.stage');
  const scenes = [...document.querySelectorAll('.license')];
  let queued = false;
  const look = () => {
    queued = false;
    const h = window.innerHeight;
    let now = 'open';
    scenes.forEach((s) => { if (s.getBoundingClientRect().top < h * 0.55) now = s.dataset.license; });
    if (stage.dataset.scene !== now) stage.dataset.scene = now;
  };
  if (stage) {
    window.addEventListener('scroll', () => { if (!queued) { queued = true; requestAnimationFrame(look); } }, { passive: true });
    window.addEventListener('resize', look); look();
  }
}
