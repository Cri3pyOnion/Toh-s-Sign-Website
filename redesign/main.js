// Phone menu toggle. Without this script the links show inline.
const toggle = document.querySelector('.menu-toggle');
const menu = document.getElementById('menu');

if (toggle && menu) {
  const setOpen = (open) => {
    toggle.setAttribute('aria-expanded', String(open));
    toggle.textContent = open ? (toggle.dataset.close || 'Close') : (toggle.dataset.open || 'Menu');
    menu.classList.toggle('is-open', open);
    if (!open) menu.dispatchEvent(new Event('menuclose')); // Services folds up again
  };
  toggle.addEventListener('click', () => setOpen(toggle.getAttribute('aria-expanded') !== 'true'));
  menu.addEventListener('click', (e) => { if (e.target.closest('a')) setOpen(false); });
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') { setOpen(false); toggle.focus(); }
  });
}

// ---------- Motion ----------
// Everything below only adds movement; the page reads the same without it.
const motionOK = window.matchMedia('(prefers-reduced-motion: no-preference)').matches;

// Services list in the menu: on the wide bar it opens on hover or click. In the phone and tablet menu it is a row that
// a tap or Enter opens and closes, and it stays as it is until then or until the menu closes.
document.querySelectorAll('.has-sub').forEach((li) => {
  const btn = li.querySelector('.sub-toggle'), hover = window.matchMedia('(hover: hover)').matches;
  const folded = window.matchMedia('(max-width: 68rem)');
  let wait = 0;
  const set = (on) => { li.classList.toggle('is-open', on); btn.setAttribute('aria-expanded', String(on)); };
  // The mouse has already opened it by hovering, so a click keeps it open; the keyboard (detail 0) opens and closes it.
  btn.addEventListener('click', (e) => set(hover && !folded.matches && e.detail > 0 ? true : !li.classList.contains('is-open')));
  if (hover) {
    li.addEventListener('pointerenter', () => { clearTimeout(wait); if (!folded.matches) set(true); });
    li.addEventListener('pointerleave', () => { if (!folded.matches) wait = setTimeout(() => set(false), 180); });
  }
  li.addEventListener('focusout', (e) => { if (!folded.matches && !li.contains(e.relatedTarget)) set(false); });
  document.addEventListener('click', (e) => { if (!folded.matches && !li.contains(e.target)) set(false); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !folded.matches && li.classList.contains('is-open')) { set(false); btn.focus(); } });
  menu?.addEventListener('menuclose', () => set(false));
  folded.addEventListener('change', () => set(false));
  window.addEventListener('pageshow', (e) => { if (e.persisted) set(false); }); // coming back with the Back button
});

// Phone menu: under Services, each group of licenses folds up behind its title. On wider screens the lists are always open.
{
  const phone = window.matchMedia('(max-width: 43.75rem)');
  const folds = [...document.querySelectorAll('.sub-col')].map((col, i) => {
    const title = col.querySelector('.sub-title'), list = col.querySelector('ul'), text = title.textContent, b = document.createElement('button');
    list.id = `sub-list-${i + 1}`;
    b.type = 'button'; b.className = 'sub-fold'; b.textContent = text; b.setAttribute('aria-controls', list.id);
    const arrow = document.querySelector('.sub-toggle .ico')?.cloneNode(true);
    if (arrow) b.append(arrow);
    const set = (open) => { b.setAttribute('aria-expanded', String(open)); list.hidden = !open; };
    b.addEventListener('click', () => {
      set(b.getAttribute('aria-expanded') !== 'true'); // the other groups stay as they are, so the tapped row never moves
    });
    return { set, use: (on) => { title.replaceChildren(on ? b : text); if (on) set(!!list.querySelector('[aria-current]')); else list.hidden = false; } };
  });
  const apply = () => folds.forEach((f) => f.use(phone.matches));
  apply();
  phone.addEventListener('change', apply);
}

if (motionOK && 'IntersectionObserver' in window) {
  // The team cards are held together and dealt out once, when they come into view.
  const hand = document.querySelector('.hand .people');
  if (hand && hand.getBoundingClientRect().top > window.innerHeight) {
    hand.classList.add('is-held');
    const deal = new IntersectionObserver(([e]) => { if (e.isIntersecting) { hand.classList.remove('is-held'); deal.disconnect(); } }, { threshold: 0.35 });
    deal.observe(hand);
  }

  // The letter rises out of its envelope once (About, Careers).
  const letter = document.querySelector('.cr-envelope');
  if (letter && letter.getBoundingClientRect().top > window.innerHeight) {
    letter.classList.add('is-held');
    const post = new IntersectionObserver(([e]) => { if (e.isIntersecting) { letter.classList.remove('is-held'); post.disconnect(); } }, { threshold: 0.6 });
    post.observe(letter);
  }

  // The record: each number rises into place once. The real figure is always what is shown, never a number on its way there.
  const record = document.querySelector('.figures');
  if (record && record.getBoundingClientRect().top > window.innerHeight) {
    const rise = new IntersectionObserver(([e]) => { if (e.isIntersecting) { record.classList.add('is-in'); rise.disconnect(); } });
    rise.observe(record);
  }
}
