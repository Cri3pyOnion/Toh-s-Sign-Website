// Homepage: the stage takes the colour of the service being read. An observer reports when a service crosses the line
// just below the middle of the screen, so nothing has to be measured while scrolling.
// The area above the screen counts too, which keeps jumps to a link correct.
{
  const stage = document.querySelector('.stage');
  const scenes = [...document.querySelectorAll('.license')];
  const passed = new Set(), base = stage?.dataset.scene;
  if (stage) {
    const eye = new IntersectionObserver((seen) => {
      seen.forEach((e) => { if (e.isIntersecting) passed.add(e.target); else passed.delete(e.target); });
      const now = scenes.findLast((s) => passed.has(s))?.dataset.license || base;
      if (stage.dataset.scene !== now) stage.dataset.scene = now;
    }, { rootMargin: '200000px 0px -45% 0px' });
    scenes.forEach((s) => eye.observe(s));
  }
}

// The big curves above About and Contact flatten as they rise. Only while they are near the screen.
if (window.matchMedia('(prefers-reduced-motion: no-preference)').matches) {
  const curves = document.querySelectorAll('.home #about, .home #contact');
  let queued = false; const near = new Set();
  const bend = () => { queued = false; near.forEach((c) => c.style.setProperty('--arc', Math.min(Math.max(c.getBoundingClientRect().top / window.innerHeight, 0), 1).toFixed(3))); };
  const eye = new IntersectionObserver((seen) => { seen.forEach((e) => { if (e.isIntersecting) near.add(e.target); else near.delete(e.target); }); bend(); }, { rootMargin: '20% 0px' });
  curves.forEach((c) => eye.observe(c));
  window.addEventListener('scroll', () => { if (!queued && near.size) { queued = true; requestAnimationFrame(bend); } }, { passive: true });
}

// Licenses and approvals: on wide screens the plate beside the list shows the line being pointed at or focused.
{
  const scope = document.querySelector('.scope'), view = scope?.querySelector('.scope-view');
  const wide = window.matchMedia('(min-width: 64.01rem) and (hover: hover)');
  if (view) {
    const links = [...scope.querySelectorAll('.scope-list a')], plates = view.querySelector('.scope-plates'), text = view.querySelector('.scope-now');
    let now = null, wait = 0;
    const show = (a) => {
      if (a === now) return;
      now = a; links.forEach((l) => l.classList.toggle('is-now', l === a));
      const plate = document.createElement('div'), img = new Image(400, 380);
      plate.className = 'plate'; plate.dataset.service = a.dataset.service; img.alt = ''; img.src = `assets/images/art-${a.dataset.art}.svg`;
      plate.append(img); plates.append(plate); text.textContent = a.querySelector('.scope-text').textContent;
      // The plate underneath stays until the new one has covered it.
      setTimeout(() => { while (plates.children.length > 1 && plates.lastChild !== plates.firstChild && plates.firstChild !== plate) plates.firstChild.remove(); }, 700);
    };
    const set = () => { scope.classList.toggle('is-live', wide.matches); view.hidden = !wide.matches; if (wide.matches && !now) show(links[0]); };
    links.forEach((a) => {
      a.addEventListener('pointerenter', () => { clearTimeout(wait); wait = setTimeout(() => show(a), 60); });
      a.addEventListener('focus', () => show(a));
    });
    wide.addEventListener('change', set); set();
  }
}

// The directory: typing in the box narrows the list to matching licenses.
{
  const dir = document.querySelector('.dir'), box = dir?.querySelector('.dir-find');
  if (box) {
    const list = dir.querySelector('.dir-groups'), input = box.querySelector('input'), none = dir.querySelector('.dir-none'), groups = [...dir.querySelectorAll('.dir-group')];
    box.hidden = false;
    input.addEventListener('input', () => {
      const q = input.value.trim().toLowerCase();
      let shown = 0;
      list.classList.toggle('is-filtered', !!q);
      groups.forEach((g) => {
        const inTitle = g.querySelector('h3').textContent.toLowerCase().includes(q);
        let n = 0;
        g.querySelectorAll('li').forEach((li) => { const on = !q || inTitle || `${li.textContent} ${li.dataset.find}`.toLowerCase().includes(q); li.hidden = !on; if (on) n += 1; });
        g.hidden = !n; shown += n;
      });
      none.hidden = shown > 0;
    });
  }
}
