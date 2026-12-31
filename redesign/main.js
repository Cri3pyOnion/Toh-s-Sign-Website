// Phone and tablet menu. Without this script the links show inline.
const toggle = document.querySelector('.menu-toggle');
const menu = document.getElementById('menu');

if (toggle && menu) {
  const bar = toggle.closest('.mast'), isOpen = () => toggle.getAttribute('aria-expanded') === 'true';
  let behind = [];
  const setOpen = (open) => {
    toggle.setAttribute('aria-expanded', String(open));
    toggle.textContent = open ? (toggle.dataset.close || 'Close') : (toggle.dataset.open || 'Menu');
    menu.classList.toggle('is-open', open);
    if (open) { // the page behind can’t be reached until the menu closes, by keyboard, by screen reader or by a stray tap
      behind = [...document.body.children].filter((el) => !el.contains(menu) && !el.inert);
    }
    behind.forEach((el) => { el.inert = open; });
    if (!open) { behind = []; menu.dispatchEvent(new Event('menuclose')); } // Services folds up again
  };
  toggle.addEventListener('click', () => setOpen(!isOpen()));
  menu.addEventListener('click', (e) => { if (e.target.closest('a')) setOpen(false); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && isOpen()) { setOpen(false); toggle.focus(); } });
  // A tap beside the menu closes it, and so does focus moving out of the header.
  document.addEventListener('click', (e) => { if (isOpen() && !bar.contains(e.target)) setOpen(false); });
  bar.addEventListener('focusout', (e) => { if (isOpen() && e.relatedTarget && !bar.contains(e.relatedTarget)) setOpen(false); });
  // Widening the window brings back the full bar, and the Back button brings back a page as it was left: the menu closes in both cases.
  const narrow = window.matchMedia('(max-width: 68rem)');
  narrow.addEventListener('change', () => { if (!narrow.matches && isOpen()) setOpen(false); });
  window.addEventListener('pageshow', (e) => { if (e.persisted && isOpen()) setOpen(false); });
}

// ---------- Header order ----------
// The wide bar shows the links before the language switch and WhatsApp, so there they come in that order in the page too and the Tab key
// follows the eye in every browser. Narrower, the buttons come before the menu, as chrome.py writes them.
{
  const actions = document.querySelector('.mast-actions'), links = document.querySelector('.mast-nav');
  if (actions && links) {
    const wide = window.matchMedia('(min-width: 68.0625rem)');
    const place = () => {
      if (wide.matches ? links.nextElementSibling === actions : actions.nextElementSibling === links) return;
      const held = document.activeElement;
      if (wide.matches) links.after(actions); else links.before(actions);
      if (actions.contains(held)) held.focus({ preventScroll: true }); // moving an element drops its focus
    };
    place();
    wide.addEventListener('change', place);
  }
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
  // Something below the first screen waits in its starting place and moves once, when enough of it (share) is in view. The observer’s first
  // report says where it is, so nothing has to be measured while the page is still being drawn. What is in view already just stays as it is.
  const once = (el, share, wait, go) => {
    if (!el) return;
    let first = true;
    const eye = new IntersectionObserver((all) => {
      const e = all.at(-1);
      if (first && !e.isIntersecting && e.boundingClientRect.top > (e.rootBounds ? e.rootBounds.height : window.innerHeight)) wait();
      else if (e.isIntersecting) { if (!first) go(); eye.disconnect(); }
      else if (first) eye.disconnect();
      first = false;
    }, { threshold: share });
    eye.observe(el);
  };
  const held = (el, share) => once(el, share, () => el.classList.add('is-held'), () => el.classList.remove('is-held'));
  held(document.querySelector('.hand .people'), 0.35); // the team cards are held together, then dealt out
  held(document.querySelector('.cr-envelope'), 0.6); // the letter rises out of its envelope (About)
  // The record: each number rises into place. The real figure is always what is shown, never a number on its way there.
  const record = document.querySelector('.figures');
  once(record, 0, () => {}, () => record.classList.add('is-in'));
}

// ---------- The round WhatsApp button ----------
// It steps aside while another WhatsApp button or link on the page itself is in view, and comes back when none is.
{
  const chat = document.querySelector('.wa-float'), others = document.querySelectorAll('main a[href*="//wa.me/"]');
  if (chat && others.length && 'IntersectionObserver' in window) {
    const seen = new Set();
    chat.classList.add('is-dup'); // out of sight until the first report, so it does not show for a moment and go again
    const eye = new IntersectionObserver((all) => {
      all.forEach((e) => { if (e.isIntersecting) seen.add(e.target); else seen.delete(e.target); });
      chat.classList.toggle('is-dup', seen.size > 0);
    }, { rootMargin: '-72px 0px 0px 0px', threshold: 0.5 }); // 72px: what is under the menu bar is not in view
    others.forEach((a) => eye.observe(a));
  }
}
