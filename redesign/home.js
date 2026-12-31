// The homepage directory: the search box, and the covers that lift to show each group’s list.
{
  const dir = document.querySelector('.dir'), box = dir?.querySelector('.dir-find');
  if (box) {
    const list = dir.querySelector('.dir-groups'), input = box.querySelector('input'), none = dir.querySelector('.dir-none'), count = dir.querySelector('.dir-count');
    const ask = none.querySelector('a'), groups = [...dir.querySelectorAll('.dir-group')];

    // ---------- Search ----------
    // Lower case, no accents, one spelling of "license".
    const plain = (s) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/licen[cs]e?s?\b/g, 'license').replace(/[’'"().,/&-]+/g, ' ');
    // Words that say nothing about which license is wanted.
    const filler = new Set('license permit permits lesen permohonan approval approvals certificate application apply applying registration register get need needs want how to for a an the my our in at of and with open opening new renew renewal renewing expired start starting run running i we is do kl selangor kuala lumpur malaysia'.split(' '));
    const fillerZh = /执照|牌照|准证|许可证|许可|证书|申请|办理|审批|需要|续期|更新|如何|怎么|怎样|什么|哪些|想要|我要|我想|[我想开做办的吗]|牌$/g;
    const notOurs = /\bwork (permit|pass|visa)s?\b|工作准证/; // asked for, but not something this site handles
    const zh = /[\u3400-\u9fff]+/g;
    // One wrong, missing, extra or swapped letter.
    const near = (a, b) => {
      if (Math.abs(a.length - b.length) > 1) return false;
      let i = 0; while (i < a.length && a[i] === b[i]) i += 1;
      const x = a.slice(i), y = b.slice(i);
      return x.slice(1) === y.slice(1) || x.slice(1) === y || x === y.slice(1) || (x[0] === y[1] && x[1] === y[0] && x.slice(2) === y.slice(2));
    };
    const items = groups.flatMap((g) => [...g.querySelectorAll('li')].map((li) => {
      const text = plain(`${li.textContent} ${g.querySelector('h3').textContent} ${li.dataset.find}`);
      return { li, text, solid: text.replace(/\s+/g, ''), words: text.replace(zh, ' ').split(/\s+/).filter(Boolean) };
    }));
    // Chinese has no spaces: the whole phrase first, then without the filler, then in pairs of characters.
    const known = (w) => items.some((it) => it.text.includes(w));
    const split = (run) => {
      if (known(run)) return [run];
      const parts = run.replace(fillerZh, ' ').split(' ').filter(Boolean);
      return parts.flatMap((w) => {
        if (known(w)) return [w];
        const pairs = [...w].slice(1).map((c, i) => w[i] + c).filter(known);
        return pairs.length ? pairs : [w];
      });
    };
    const hits = (it, w) => {
      if (/[\u3400-\u9fff]/.test(w)) return it.text.includes(w);
      return it.words.some((x) => x.startsWith(w) || (x.length > 3 && w.startsWith(x) && w.length - x.length < 3) || (w.length > 4 && near(w, x)));
    };
    const search = () => {
      const typed = input.value.trim(), q = plain(typed), latin = q.replace(zh, ' ').split(/\s+/).filter(Boolean);
      const words = [...latin.filter((w) => !filler.has(w)), ...(q.match(zh) || []).flatMap(split)];
      const solid = latin.join('');
      let found = items;
      if (words.length) {
        const score = items.map((it) => (solid.length > 4 && it.solid.includes(solid) ? words.length : words.filter((w) => hits(it, w)).length));
        const best = Math.max(...score); // every word if some page has them all, otherwise the pages that fit most of them
        found = best && !notOurs.test(q) ? items.filter((_, i) => score[i] === best) : [];
      }
      const on = words.length > 0, shown = new Set(found.map((it) => it.li));
      list.classList.toggle('is-filtered', on);
      items.forEach((it) => { it.li.hidden = !shown.has(it.li); });
      groups.forEach((g) => { g.hidden = !g.querySelector('li:not([hidden])'); });
      count.textContent = !on ? '' : !found.length ? count.dataset.zero : found.length === 1 ? count.dataset.one : count.dataset.many.replace('{n}', found.length);
      none.hidden = found.length > 0;
      ask.href = `${ask.href.split('?')[0]}?text=${encodeURIComponent(ask.dataset.text + typed)}`;
    };
    box.hidden = false;
    input.addEventListener('input', search);
    // Enter opens the only match, or moves to the first of several.
    input.addEventListener('keydown', (ev) => {
      if (ev.key !== 'Enter' || ev.isComposing || !input.value.trim()) return;
      search();
      const links = [...list.querySelectorAll('li:not([hidden]) a')];
      ev.preventDefault();
      if (links.length === 1) links[0].click(); else (links[0] || ask).focus();
    });
    // The "Search all licenses" link in the menu of every page lands here.
    const land = () => { if (location.hash === '#search') { dir.scrollIntoView({ block: 'start', behavior: 'instant' }); input.focus({ preventScroll: true }); } };
    window.addEventListener('hashchange', land); land();
    if (document.readyState !== 'complete') window.addEventListener('load', () => setTimeout(land), { once: true }); // the browser’s own jump to #search clears the focus while loading
    document.querySelectorAll('.sub-find').forEach((a) => a.addEventListener('click', () => setTimeout(land))); // again, when the address already ends in #search
    if (input.value) search(); // the browser may put the words back after "Back"

    // ---------- Covers: each group sits behind a cover that lifts to show its list ----------
    // On a wide screen the cover lifts while the pointer is on the group or the keyboard is in its list, and stays up after a tap or Enter.
    // On a phone the cover is a row, and a tap opens or closes the list under it.
    const wide = window.matchMedia('(min-width: 40.0625rem)'), calm = window.matchMedia('(prefers-reduced-motion: reduce)');
    list.classList.add('has-covers');
    // A drawing plays its animation when it loads, so it is loaded again to play again. Its file is fetched once and kept as text;
    // the changing note at the end makes each picture a new one to the browser without asking the server.
    const files = new Map();
    const file = (src) => { if (!files.has(src)) files.set(src, fetch(src, { cache: 'force-cache' }).then((r) => (r.ok ? r.text() : '')).catch(() => '')); return files.get(src); };
    const covers = groups.map((g) => {
      const b = g.querySelector('.dir-cover'), ul = g.querySelector('ul'), arts = [...b.querySelectorAll('img')].map((img) => [img, img.getAttribute('src')]);
      const on = { tap: false, point: false, keys: false };
      let turn = 0;
      const replay = () => {
        if (calm.matches) return;
        turn += 1; const now = turn;
        arts.forEach(([img, src]) => file(src).then((svg) => { if (svg && now === turn) img.src = `data:image/svg+xml,${encodeURIComponent(`${svg}<!--${now}-->`)}`; }));
      };
      const show = () => {
        const up = on.tap || on.point || on.keys;
        if (up === g.classList.contains('is-up')) return;
        g.classList.toggle('is-up', up); b.setAttribute('aria-expanded', String(up));
        b.tabIndex = up && wide.matches ? -1 : 0; // a lifted cover is on its way out of sight, so the Tab key passes it by
        if (!up) g.classList.remove('is-keys');
        if (!up && wide.matches) replay();
      };
      b.hidden = false;
      g.addEventListener('click', (ev) => {
        // Pointing at the box has already begun to lift its cover, so with a mouse a click anywhere in the box counts as one on the cover, except on a license.
        if (!b.contains(ev.target) && (!on.point || ev.target.closest('a') || list.classList.contains('is-filtered'))) return;
        g.classList.toggle('is-keys', ev.detail === 0);
        if (wide.matches) covers.forEach((c) => { c.on.tap = c.g === g; c.show(); }); else { on.tap = !on.tap; show(); } // a tablet keeps one group open at a time
        // The cover is about to be hidden, so the focus moves on into the list. From the keyboard the list shows at once (is-keys).
        if (wide.matches) ul.querySelector('a').focus({ preventScroll: true, ...(ev.detail > 0 && { focusVisible: false }) }); // no ring after a click
      });
      g.addEventListener('pointerenter', (ev) => { if (ev.pointerType === 'mouse' && wide.matches) { on.point = true; show(); } });
      g.addEventListener('pointerleave', () => { on.point = false; show(); });
      ul.addEventListener('focusin', () => { on.keys = true; show(); });
      ul.addEventListener('focusout', (ev) => { on.keys = ul.contains(ev.relatedTarget); show(); });
      // Moving on to something else on the page closes the group. (Nothing focused at all, as when the window loses focus, leaves it open.)
      g.addEventListener('focusout', (ev) => { if (wide.matches && ev.relatedTarget && !g.contains(ev.relatedTarget)) { on.tap = false; on.keys = false; show(); } });
      g.addEventListener('keydown', (ev) => { if (ev.key === 'Escape' && g.classList.contains('is-up')) { on.tap = false; on.point = false; on.keys = false; show(); b.focus(); } }); // closes under a resting pointer too
      return { g, b, on, show, replay };
    });
    wide.addEventListener('change', () => covers.forEach((c) => { c.b.tabIndex = c.g.classList.contains('is-up') && wide.matches ? -1 : 0; }));
    // A name that takes two lines would leave its picture shorter than its neighbours’, so all six covers keep room for the tallest name.
    // Everything is measured first and written afterwards, so the page is laid out once.
    const names = covers.map(({ g }) => g.querySelector('.dir-cover-words'));
    let room = 0;
    const even = () => {
      if (list.classList.contains('is-filtered')) return;
      const gap = parseFloat(getComputedStyle(names[0]).rowGap); // between the name and the count, whatever room is being kept already
      const tallest = Math.ceil(gap + Math.max(...names.map((n) => n.firstElementChild.getBoundingClientRect().height + n.lastElementChild.getBoundingClientRect().height)));
      if (tallest !== room) { room = tallest; list.style.setProperty('--words', `${room}px`); }
    };
    if ('ResizeObserver' in window) new ResizeObserver(even).observe(list); else even(); // the observer’s first call comes before the first paint
    if (document.fonts) document.fonts.ready.then(even);
    // The drawing on a cover moves when the cover first comes into view.
    if ('IntersectionObserver' in window) {
      const seen = new IntersectionObserver((all) => all.forEach((e) => { if (e.isIntersecting) { covers.find((c) => c.g === e.target).replay(); seen.unobserve(e.target); } }), { threshold: 0.4 });
      covers.forEach((c) => seen.observe(c.g));
    }
    // Phones and tablets: while the list passes the bottom right corner, the round WhatsApp button steps aside so it never covers a row’s arrow (calm.css).
    const chat = document.querySelector('.wa-float');
    if (chat && 'IntersectionObserver' in window) new IntersectionObserver(([e]) => chat.classList.toggle('is-clear', e.isIntersecting), { rootMargin: '-88% 0px 0px 0px' }).observe(list);
    // A link from the footer or a license page to one group opens it.
    const jump = () => { const c = covers.find(({ g }) => `#${g.id}` === location.hash); if (c) { c.on.tap = true; c.show(); c.g.scrollIntoView({ block: 'start', behavior: 'instant' }); } };
    window.addEventListener('hashchange', jump); jump();
  }
}

// ---------- Selected clients: two rows of logos that glide past each other ----------
// Not for a visitor who asks for less motion (head.js marks that with "still"): they keep the even grid.
{
  const run = document.querySelector('.cloud-run'), still = document.documentElement.classList.contains('still');
  if (run && !still) {
    const first = run.querySelector('.cloud'), second = first.cloneNode(false);
    // The list is written first row, second row, first row, …, so every logo stays where the stylesheet had already put it.
    [...first.children].forEach((li, i) => { if (i % 2) second.append(li); });
    run.append(second);
    // Each row is followed by a copy of itself, kept from screen readers, so that it can run on without a seam.
    [first, second].forEach((row) => row.append(...[...row.children].map((li) => { const c = li.cloneNode(true); c.setAttribute('aria-hidden', 'true'); c.firstElementChild.alt = ''; return c; })));
    run.classList.add('is-live');
    if ('IntersectionObserver' in window) new IntersectionObserver((all) => run.classList.toggle('is-away', !all.at(-1).isIntersecting)).observe(run);
  }
}

// ---------- Google reviews: a wall of cards in two columns, one gliding up and one down (one column on a phone) ----------
// Not for a visitor who asks for less motion: they keep the plain grid.
{
  const view = document.querySelector('.rv-view');
  if (view && !document.documentElement.classList.contains('still') && 'IntersectionObserver' in window && 'ResizeObserver' in window && view.animate) {
    const left = view.querySelector('.rv-cards'), right = left.cloneNode(false), phone = window.matchMedia('(max-width: 44rem)');
    const cards = [...left.children], SPEED = 26; // pixels a second
    // Each column is followed by a copy of itself, so that it runs on without a seam. A copy opens the review too, but only the real card is read out or tabbed to.
    const twin = new Map(cards.map((li) => {
      const c = li.cloneNode(true);
      c.setAttribute('aria-hidden', 'true'); c.querySelectorAll('a').forEach((a) => { a.tabIndex = -1; });
      return [li, c];
    }));
    left.after(right);
    const cols = [left, right].map((ul, i) => {
      const steps = [{ transform: 'translateY(0)' }, { transform: 'translateY(-50%)' }];
      return { ul, down: i === 1, run: ul.animate(i ? steps.reverse() : steps, { duration: 60000, iterations: Infinity }) };
    });
    const deal = () => {
      const one = phone.matches;
      cols.forEach(({ ul }, i) => { const own = one ? (i ? [] : cards) : cards.filter((_, k) => k % 2 === i); ul.replaceChildren(...own, ...own.map((li) => twin.get(li))); });
      right.hidden = one;
    };
    deal(); phone.addEventListener('change', deal);
    // The same speed in both columns, whatever their length, and the same place in the round when the page changes size.
    const pace = () => cols.forEach(({ ul, run }) => {
      const was = run.effect.getTiming().duration, now = Math.max((ul.offsetHeight / 2 / SPEED) * 1000, 1000);
      if (ul.hidden || Math.abs(now - was) < 1) return;
      const at = ((run.currentTime || 0) % was) / was; run.effect.updateTiming({ duration: now }); run.currentTime = at * now;
    });
    const size = new ResizeObserver(pace); cols.forEach(({ ul }) => size.observe(ul)); pace();
    view.classList.add('is-live');
    // It never rests for a mouse or a finger. Only while someone tabs through the cards does it wait, and then it picks up speed gently.
    let keys = false, rate = 1, raf = 0, last = 0;
    const speed = (r) => { rate = r; cols.forEach(({ run }) => { run.playbackRate = r; }); };
    const ramp = (t) => { speed(Math.min(rate + Math.min(t - (last || t - 16), 50) / 350, 1)); last = t; raf = rate < 1 ? requestAnimationFrame(ramp) : 0; };
    // From the keyboard: the card in focus is brought into the wall, and everything waits.
    view.addEventListener('focusin', (e) => {
      const li = e.target.closest('.rv-card');
      if (!li || !e.target.matches(':focus-visible')) return;
      keys = true; cancelAnimationFrame(raf); raf = 0; speed(0);
      const box = view.getBoundingClientRect(), r = li.getBoundingClientRect(), edge = box.height * 0.09;
      if (r.top >= box.top + edge && r.bottom <= box.bottom - edge) return;
      const { ul, down, run } = cols.find((c) => c.ul.contains(li)), half = ul.offsetHeight / 2, part = Math.max(li.offsetTop - edge - 8, 0) / half;
      run.currentTime = Math.min(down ? 1 - part : part, 0.99999) * run.effect.getTiming().duration; // a whole round would start again from the other end
      requestAnimationFrame(() => li.scrollIntoView({ block: 'nearest', behavior: 'instant' })); // the browser had already scrolled to where the card was
    });
    view.addEventListener('focusout', (e) => { if (keys && !view.contains(e.relatedTarget)) { keys = false; last = 0; raf = requestAnimationFrame(ramp); } });
    new IntersectionObserver((all) => cols.forEach(({ run }) => { if (all.at(-1).isIntersecting) run.play(); else run.pause(); })).observe(view);
  }
}

// ---------- The record: the digits of each figure roll up to their place the first time the figures are on screen, on every load ----------
// The real figure stays in the page for screen readers all the while, and is put back as plain text when its digits have stopped.
{
  const record = document.querySelector('.figures');
  if (record && !document.documentElement.classList.contains('still') && 'IntersectionObserver' in window && record.animate) {
    const span = (name, text) => { const s = document.createElement('span'); s.className = name; s.textContent = text; return s; };
    const figures = [...record.querySelectorAll('dd')].map((dd) => {
      const text = dd.textContent, reels = span('fig-reels', '');
      reels.setAttribute('aria-hidden', 'true');
      let place = 0;
      [...text].forEach((c) => {
        if (c < '0' || c > '9') { reels.append(span('fig-mark', c)); return; }
        const reel = span('fig-reel', ''), strip = span('fig-strip', ''), last = Number(c) + 10 * (1 + Math.min(place, 2)); // the further right, the more turns
        for (let n = 0; n <= last; n += 1) strip.append(span('', String(n % 10)));
        reel.append(strip); reels.append(reel); place += 1;
      });
      dd.replaceChildren(span('visually-hidden', text), reels);
      return { dd, text, strips: [...reels.querySelectorAll('.fig-strip')] };
    });
    record.classList.add('is-set');
    const roll = () => {
      record.classList.add('is-in');
      figures.forEach(({ dd, text, strips }, i) => {
        const runs = strips.map((strip, k) => strip.animate(
          { transform: ['translateY(0)', `translateY(${-100 * (strip.children.length - 1) / strip.children.length}%)`] },
          { duration: 1900 + k * 110, delay: 200 + i * 140, easing: 'cubic-bezier(0.4, 0.1, 0.15, 1)', fill: 'both' }));
        Promise.all(runs.map((r) => r.finished)).then(() => { dd.textContent = text; }, () => { dd.textContent = text; });
      });
    };
    const eye = new IntersectionObserver(([e]) => { if (e.isIntersecting) { eye.disconnect(); roll(); } }, { threshold: 0.4 });
    eye.observe(record);
    window.addEventListener('beforeprint', () => { eye.disconnect(); record.classList.add('is-in'); figures.forEach(({ dd, text }) => { dd.textContent = text; }); }, { once: true });
  }
}
