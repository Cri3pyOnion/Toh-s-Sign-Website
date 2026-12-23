// Phone menu toggle. Without this script the links show inline.
const toggle = document.querySelector('.menu-toggle');
const menu = document.getElementById('menu');

if (toggle && menu) {
  const setOpen = (open) => {
    toggle.setAttribute('aria-expanded', String(open));
    toggle.textContent = open ? (toggle.dataset.close || 'Close') : (toggle.dataset.open || 'Menu');
    menu.classList.toggle('is-open', open);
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

// Services list in the menu: opens on hover or click. In the phone menu it is always shown (styles.css).
document.querySelectorAll('.has-sub').forEach((li) => {
  const btn = li.querySelector('.sub-toggle'), hover = window.matchMedia('(hover: hover)').matches;
  let wait = 0;
  const set = (on) => { li.classList.toggle('is-open', on); btn.setAttribute('aria-expanded', String(on)); };
  btn.addEventListener('click', () => set(hover ? true : !li.classList.contains('is-open')));
  if (hover) {
    li.addEventListener('pointerenter', () => { clearTimeout(wait); set(true); });
    li.addEventListener('pointerleave', () => { wait = setTimeout(() => set(false), 180); });
  }
  li.addEventListener('focusout', (e) => { if (!li.contains(e.relatedTarget)) set(false); });
  document.addEventListener('click', (e) => { if (!li.contains(e.target)) set(false); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && li.classList.contains('is-open')) { set(false); btn.focus(); } });
});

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
