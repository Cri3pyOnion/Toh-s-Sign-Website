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
    const covers = groups.map((g) => {
      const b = g.querySelector('.dir-cover'), ul = g.querySelector('ul'), arts = [...b.querySelectorAll('img')].map((img) => [img, img.getAttribute('src')]);
      const on = { tap: false, point: false, keys: false };
      let turn = 0;
      const replay = () => { if (!calm.matches) { turn += 1; arts.forEach(([img, src]) => { img.src = `${src}?play=${turn}`; }); } }; // a fresh address plays the drawing’s own animation again
      const show = () => {
        const up = on.tap || on.point || on.keys;
        if (up === g.classList.contains('is-up')) return;
        g.classList.toggle('is-up', up); b.setAttribute('aria-expanded', String(up));
        if (!up && wide.matches) replay();
      };
      b.hidden = false;
      b.addEventListener('click', (ev) => {
        if (wide.matches) covers.forEach((c) => { c.on.tap = c.g === g; c.show(); }); else { on.tap = !on.tap; show(); } // a tablet keeps one group open at a time
        if (wide.matches && ev.detail === 0) ul.querySelector('a').focus(); // opened from the keyboard: carry on into the list
      });
      g.addEventListener('pointerenter', (ev) => { if (ev.pointerType === 'mouse' && wide.matches) { on.point = true; show(); } });
      g.addEventListener('pointerleave', () => { on.point = false; show(); });
      ul.addEventListener('focusin', () => { on.keys = true; show(); });
      ul.addEventListener('focusout', (ev) => { on.keys = ul.contains(ev.relatedTarget); show(); });
      g.addEventListener('keydown', (ev) => { if (ev.key === 'Escape' && g.classList.contains('is-up')) { on.tap = false; on.keys = false; show(); b.focus(); } });
      return { g, on, show, replay };
    });
    // A name that takes two lines would leave its picture shorter than its neighbours’, so the covers in one row all keep room for that row’s tallest name.
    const names = covers.map(({ g }) => [g, g.querySelector('.dir-cover-words')]);
    const even = () => {
      names.forEach(([g]) => g.style.removeProperty('--words')); if (!wide.matches) return;
      const rows = new Map(); names.forEach(([g, n]) => rows.set(g.offsetTop, Math.max(rows.get(g.offsetTop) || 0, n.offsetHeight)));
      names.forEach(([g]) => g.style.setProperty('--words', `${rows.get(g.offsetTop)}px`));
    };
    even(); if ('ResizeObserver' in window) new ResizeObserver(even).observe(list); if (document.fonts) document.fonts.ready.then(even);
    // The drawing on a cover moves when the cover first comes into view.
    if ('IntersectionObserver' in window) {
      const seen = new IntersectionObserver((all) => all.forEach((e) => { if (e.isIntersecting) { covers.find((c) => c.g === e.target).replay(); seen.unobserve(e.target); } }), { threshold: 0.4 });
      covers.forEach((c) => seen.observe(c.g));
    }
    // A link from the footer or a license page to one group opens it.
    const jump = () => { const c = covers.find(({ g }) => `#${g.id}` === location.hash); if (c) { c.on.tap = true; c.show(); c.g.scrollIntoView({ block: 'start', behavior: 'instant' }); } };
    window.addEventListener('hashchange', jump); jump();
  }
}
