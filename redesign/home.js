// The homepage directory: the search box and, on phones, groups that fold.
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

    // ---------- Phones: each group folds behind its heading ----------
    const phone = window.matchMedia('(max-width: 40rem)');
    const folds = groups.map((g) => {
      const h = g.querySelector('h3'), ul = g.querySelector('ul'), words = h.textContent, b = document.createElement('button');
      ul.id = `${g.id}-list`; b.type = 'button'; b.className = 'dir-fold'; b.textContent = words;
      b.setAttribute('aria-controls', ul.id);
      const open = (on) => { g.classList.toggle('is-open', on); b.setAttribute('aria-expanded', String(on)); };
      b.addEventListener('click', () => open(!g.classList.contains('is-open')));
      open(false);
      return { g, h, b, words, open };
    });
    const settle = () => folds.forEach(({ h, b, words }) => { if (phone.matches) h.replaceChildren(b); else h.replaceChildren(words); });
    phone.addEventListener('change', settle); settle();
    // A link from the footer or a license page to one group opens it.
    const jump = () => { const f = folds.find(({ g }) => `#${g.id}` === location.hash); if (f && phone.matches) { f.open(true); f.g.scrollIntoView({ block: 'start', behavior: 'instant' }); } };
    window.addEventListener('hashchange', jump); jump();
  }
}
