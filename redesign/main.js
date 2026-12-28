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
  btn.addEventListener('click', () => set(hover && !folded.matches ? true : !li.classList.contains('is-open')));
  if (hover) {
    li.addEventListener('pointerenter', () => { clearTimeout(wait); if (!folded.matches) set(true); });
    li.addEventListener('pointerleave', () => { if (!folded.matches) wait = setTimeout(() => set(false), 180); });
  }
  li.addEventListener('focusout', (e) => { if (!folded.matches && !li.contains(e.relatedTarget)) set(false); });
  document.addEventListener('click', (e) => { if (!folded.matches && !li.contains(e.target)) set(false); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !folded.matches && li.classList.contains('is-open')) { set(false); btn.focus(); } });
  menu?.addEventListener('menuclose', () => set(false));
  folded.addEventListener('change', () => set(false));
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
    b.addEventListener('click', () => { const open = b.getAttribute('aria-expanded') !== 'true'; folds.forEach((f) => f.set(false)); set(open); });
    return { set, use: (on) => { title.replaceChildren(on ? b : text); if (on) set(!!list.querySelector('[aria-current]')); else list.hidden = false; } };
  });
  const apply = () => folds.forEach((f) => f.use(phone.matches));
  apply();
  phone.addEventListener('change', apply);
}

// Masthead: always in view, a little slimmer once the page has moved.
const mast = document.querySelector('.mast');
let ticking = false;
const onScroll = () => { mast?.classList.toggle('is-slim', window.scrollY > 120); ticking = false; };
window.addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
onScroll();

if (motionOK && 'IntersectionObserver' in window) {
  // The team cards are held together and dealt out once, when they come into view.
  const hand = document.querySelector('.hand .people');
  if (hand && hand.getBoundingClientRect().top > window.innerHeight) {
    hand.classList.add('is-held');
    const deal = new IntersectionObserver(([e]) => { if (e.isIntersecting) { hand.classList.remove('is-held'); deal.disconnect(); } }, { threshold: 0.35 });
    deal.observe(hand);
  }

  // Hairlines and the engraving on navy bands draw once when they come into view. Text is never hidden.
  const draws = document.querySelectorAll('.licenses, .why-grid, .svc-cta, .section-field');
  const drawIO = new IntersectionObserver((entries) => entries.forEach((e) => {
    if (e.isIntersecting) { e.target.classList.add('is-drawn'); drawIO.unobserve(e.target); }
  }), { rootMargin: '0px 0px -15% 0px' });
  draws.forEach((el) => drawIO.observe(el));
  document.documentElement.classList.add('draw-on');

  // Figures count up once from zero; screen readers get the final value only.
  const figs = [...document.querySelectorAll('.figure dd')];
  figs.forEach((dd) => {
    const m = dd.textContent.trim().match(/^([\d,]+)(.*)$/);
    if (!m) return;
    const end = Number(m[1].replace(/,/g, ''));
    const suffix = m[2];
    const shown = document.createElement('span');
    shown.setAttribute('aria-hidden', 'true');
    shown.textContent = '0' + suffix;
    const real = document.createElement('span');
    real.className = 'visually-hidden';
    real.textContent = m[0];
    dd.replaceChildren(shown, real);
    dd._count = () => {
      const t0 = performance.now();
      const dur = 1400;
      const step = (now) => {
        const p = Math.min((now - t0) / dur, 1);
        const eased = 1 - Math.pow(2, -10 * p);
        shown.textContent = Math.round(end * (p === 1 ? 1 : eased)).toLocaleString('en-US') + suffix;
        if (p < 1) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    };
  });
  const countIO = new IntersectionObserver((entries) => entries.forEach((e) => {
    if (e.isIntersecting) { e.target._count?.(); countIO.unobserve(e.target); }
  }), { threshold: 0.4 });
  figs.forEach((dd) => countIO.observe(dd));
}
