// Homepage scenes. Everything they show is already in the page; the script moves it.
{
  const $ = (i) => document.getElementById(i), phone = matchMedia('(max-width:560px)').matches;
  const prog = (e) => { const r = e.getBoundingClientRect(); return clamp(-r.top / (r.height - innerHeight || 1)); };
  const near = (e) => { const r = e.getBoundingClientRect(); return r.top < innerHeight * 1.1 && r.bottom > -innerHeight * 0.1; };
  const to = (e, p, smooth = true) => { const r = e.getBoundingClientRect(); scrollTo({ top: scrollY + r.top + p * (r.height - innerHeight), behavior: still || !smooth ? 'instant' : 'smooth' }); };
  const follow = (now, goal, dt, ms) => now + (goal - now) * (still ? 1 : 1 - Math.exp(-dt / ms));

  // ---------- The city: the film holds the picture (top half) and its cut-out shape (bottom half); both are joined here so the page gradient shows behind it ----------
  {
    const c = $('film'), hold = $('pause'), slow = navigator.connection?.saveData, g = !still && !phone && !slow && c.getContext('webgl', { alpha: true, premultipliedAlpha: true, antialias: false });
    if (!g) c.remove(); else {
      const P = g.createProgram(), sh = (t, s) => { const o = g.createShader(t); g.shaderSource(o, s); g.compileShader(o); g.attachShader(P, o); };
      sh(g.VERTEX_SHADER, 'attribute vec2 a;varying vec2 u;void main(){u=a*.5+.5;gl_Position=vec4(a,0,1);}');
      sh(g.FRAGMENT_SHADER, 'precision mediump float;varying vec2 u;uniform sampler2D T;void main(){float y=clamp(u.y,.002,.998)*.5;float m=clamp((texture2D(T,vec2(u.x,y)).g-.03)/.94,0.,1.);vec3 k=texture2D(T,vec2(u.x,y+.5)).rgb;gl_FragColor=vec4(min(k,vec3(m)),m);}');
      g.linkProgram(P); g.useProgram(P); g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW); const a = g.getAttribLocation(P, 'a'); g.enableVertexAttribArray(a); g.vertexAttribPointer(a, 2, g.FLOAT, false, 0, 0);
      g.bindTexture(g.TEXTURE_2D, g.createTexture()); for (const [k, w] of [[g.TEXTURE_MIN_FILTER, g.LINEAR], [g.TEXTURE_MAG_FILTER, g.LINEAR], [g.TEXTURE_WRAP_S, g.CLAMP_TO_EDGE], [g.TEXTURE_WRAP_T, g.CLAMP_TO_EDGE]]) g.texParameteri(g.TEXTURE_2D, k, w); g.pixelStorei(g.UNPACK_FLIP_Y_WEBGL, true);
      const v = document.createElement('video'); v.muted = v.loop = v.playsInline = true; v.src = 'assets/city/city.mp4'; let held = false, seenAt = -1, shown = true; const play = () => v.play().catch(() => {});
      const draw = () => { if (shown && v.readyState > 1 && v.currentTime !== seenAt) { seenAt = v.currentTime; g.texImage2D(g.TEXTURE_2D, 0, g.RGB, g.RGB, g.UNSIGNED_BYTE, v); g.drawArrays(g.TRIANGLES, 0, 3); c.parentNode.classList.add('live'); hold.hidden = false; } requestAnimationFrame(draw); }; draw(); play();
      hold.onclick = () => { held = !held; if (held) v.pause(); else play(); hold.setAttribute('aria-label', held ? hold.dataset.play : hold.dataset.pause); hold.querySelector('path').setAttribute('d', held ? 'M3 1.5v13l11-6.5z' : 'M3 2h3.5v12H3zM9.5 2H13v12H9.5z'); };
      new IntersectionObserver((x) => { shown = x.at(-1).isIntersecting; if (!held) { if (shown) play(); else v.pause(); } }).observe(c);
    }
  }

  // ---------- Numbers: they move every time they come into view ----------
  const watch = (el, on, off, at = 0.35) => { let was = false; new IntersectionObserver((v) => { const e = v.at(-1); if (!was && e.isIntersecting && e.intersectionRatio >= at) { was = true; on(); } else if (was && !e.isIntersecting) { was = false; off(); } }, { threshold: [0, at] }).observe(el); };
  if (!still) {
    // The four figures: each digit rolls to its place.
    const reels = []; document.querySelectorAll('.fig dd').forEach((d, n) => {
      const s = d.textContent, od = document.createElement('span'); od.className = 'od'; od.setAttribute('role', 'img'); od.setAttribute('aria-label', s);
      [...s].forEach((c, i) => { const box = document.createElement('span'); if (/\d/.test(c)) { const reel = document.createElement('i'); reel.style.transitionDelay = `${n * 90 + i * 70}ms`; for (const x of '01234567890123456789') { const b = document.createElement('b'); b.textContent = x; reel.append(b); } reels.push([reel, 10 + +c]); box.append(reel); } else box.textContent = c; od.append(box); });
      d.replaceChildren(od);
    });
    const turn = (on) => reels.forEach(([r, k]) => { r.style.transitionProperty = on ? '' : 'none'; r.style.transform = on ? `translateY(${-k * 1.1}em)` : ''; });
    watch(document.querySelector('.fig dl'), () => turn(true), () => turn(false), 0.15);
    // The rating and how often each thing is mentioned: they count up, and the bars grow with them.
    const count = (el, to, places, ms) => { let raf = 0; el.setAttribute('role', 'img'); el.setAttribute('aria-label', to.toFixed(places)); const zero = () => { cancelAnimationFrame(raf); el.textContent = (0).toFixed(places); }; zero(); return [() => { const t0 = performance.now(), go = (t) => { const k = clamp((t - t0) / ms); el.textContent = (to * (1 - (1 - k) ** 4)).toFixed(places); if (k < 1) raf = requestAnimationFrame(go); }; raf = requestAnimationFrame(go); }, zero]; };
    watch($('score'), ...count($('score'), 4.9, 1, 2200));
    const said = $('said'), all = [...said.querySelectorAll('b')].map((b) => count(b, +b.dataset.n, 0, 1700)); said.classList.add('off');
    watch(said, () => { said.classList.remove('off'); all.forEach(([go]) => go()); }, () => { said.classList.add('off'); all.forEach(([, zero]) => zero()); });
  }

  // ---------- Find your license: a card opens while pointed at, and stays open after a tap, a click or Enter. One card is open at a time. ----------
  {
    const F = $('services'), grid = $('kinds'), cv = $('shape'), view = window.Shapes?.(cv), res = $('res'), q = $('q'), box = q.closest('.q'), wide = matchMedia('(min-width:1000px)');
    const cards = [...grid.querySelectorAll('.kind')].map((el) => ({ el, key: el.dataset.key, btn: el.querySelector('button'), list: el.querySelector('.kl'), li: [...el.querySelectorAll('li')], p: 0, came: 0 }));
    let point = null, tap = null, cur = null, busy = 0, timer = 0, came = still;
    const show = () => { const next = point || tap; if (next === cur) return; cur = next; busy = performance.now() + 1600; for (const c of cards) { const on = c === cur; c.el.classList.toggle('on', on); c.btn.setAttribute('aria-expanded', String(on)); c.list.inert = !on; } for (const r of grid.querySelectorAll('.krow')) r.classList.toggle('has', !!cur && r.contains(cur.el)); };
    for (const c of cards) {
      c.list.inert = true;
      c.el.addEventListener('pointerenter', (e) => { if (e.pointerType !== 'mouse' || !wide.matches) return; clearTimeout(timer); timer = setTimeout(() => { point = c; show(); }, cur ? 140 : 60); });
      c.el.addEventListener('pointerleave', (e) => { if (e.pointerType !== 'mouse') return; clearTimeout(timer); timer = setTimeout(() => { point = null; show(); }, 220); });
      c.el.addEventListener('click', (e) => {
        if (e.target.closest('a') || (!e.target.closest('button') && c === cur)) return;
        const shut = tap === c; tap = shut ? null : c; if (shut) point = null; show(); if (!shut && e.detail === 0) c.li[0].querySelector('a').focus({ preventScroll: true });
      });
      c.el.addEventListener('focusout', (e) => { if (wide.matches && e.relatedTarget && !c.el.contains(e.relatedTarget) && tap === c) { tap = null; show(); } });
      c.el.addEventListener('keydown', (e) => { if (e.key === 'Escape' && c === cur) { tap = point = null; show(); c.btn.focus(); } });
    }
    document.addEventListener('pointerdown', (e) => { if (wide.matches && tap && !grid.contains(e.target) && !box.contains(e.target)) { tap = null; show(); } });

    // ---------- Search: English, Chinese and common Malay words; one wrong letter is forgiven ----------
    const plain = (s) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/licen[cs]e?s?\b/g, 'license').replace(/[’'"“”().,/&-]+/g, ' ');
    const filler = new Set('license permit permits lesen permohonan approval approvals certificate application apply applying registration register get need needs want how to for a an the my our in at of and with open opening new renew renewal renewing expired start starting run running i we is do kl selangor kuala lumpur malaysia'.split(' '));
    const fillerZh = /执照|牌照|准证|许可证|许可|证书|申请|办理|审批|需要|续期|更新|如何|怎么|怎样|什么|哪些|想要|我要|我想|[我想开做办的吗]|牌$/g, notOurs = /\bwork (permit|pass|visa)s?\b|工作准证/, zh = /[\u3400-\u9fff]+/g;
    const close = (a, b) => { if (Math.abs(a.length - b.length) > 1) return false; let i = 0; while (i < a.length && a[i] === b[i]) i += 1; const x = a.slice(i), y = b.slice(i); return x.slice(1) === y.slice(1) || x.slice(1) === y || x === y.slice(1) || (x[0] === y[1] && x[1] === y[0] && x.slice(2) === y.slice(2)); };
    const items = cards.flatMap((c) => c.li.map((li) => { const name = plain(li.textContent), text = plain(`${li.textContent} ${c.btn.textContent} ${li.dataset.find}`); return { c, li, name, text, solid: text.replace(/\s+/g, ''), words: text.replace(zh, ' ').split(/\s+/).filter(Boolean) }; }));
    const known = (w) => items.some((it) => it.text.includes(w));
    const split = (run) => (known(run) ? [run] : run.replace(fillerZh, ' ').split(' ').filter(Boolean).flatMap((w) => { if (known(w)) return [w]; const pairs = [...w].slice(1).map((ch, i) => w[i] + ch).filter(known); return pairs.length ? pairs : [w]; }));
    const hits = (it, w) => (/[\u3400-\u9fff]/.test(w) ? it.text.includes(w) : it.words.some((x) => x.startsWith(w) || (x.length > 3 && w.startsWith(x) && w.length - x.length < 3) || (w.length > 4 && close(w, x))));
    const ask = res.querySelector('.none a'), out = res.querySelector('ul');
    const search = () => {
      const typed = q.value.trim(), t = plain(typed), latin = t.replace(zh, ' ').split(/\s+/).filter(Boolean), words = [...latin.filter((w) => !filler.has(w)), ...(t.match(zh) || []).flatMap(split)], solid = latin.join('');
      for (const it of items) it.li.classList.remove('hit'); busy = performance.now() + 1600;
      if (!words.length) { res.hidden = true; tap = null; show(); return; }
      const score = items.map((it) => (solid.length > 4 && it.solid.includes(solid) ? words.length : words.filter((w) => hits(it, w)).length)), best = Math.max(...score); // every word if some license has them all, otherwise the ones that fit most of them
      const found = best && !notOurs.test(t) ? items.filter((_, i) => score[i] === best).sort((a, b) => words.some((w) => b.name.includes(w)) - words.some((w) => a.name.includes(w))) : [];
      for (const f of found) f.li.classList.add('hit');
      out.replaceChildren(...found.slice(0, 7).map((f) => { const li = document.createElement('li'), a = f.li.querySelector('a').cloneNode(true), s = document.createElement('small'); s.textContent = f.c.btn.textContent; a.append(s); li.append(a); li.addEventListener('pointerenter', () => { tap = f.c; show(); }); return li; }));
      const extra = found.length - 7; res.querySelector('p').textContent = found.length === 1 ? res.dataset.one : found.length ? res.dataset.many.replace('{n}', found.length) : ''; res.querySelector('.more').textContent = extra > 0 ? res.dataset.more.replace('{n}', extra) : '';
      res.querySelector('.none').hidden = !!found.length; out.hidden = !found.length; ask.href = `${ask.href.split('?')[0]}?text=${encodeURIComponent(ask.dataset.text + typed)}`; res.hidden = false; tap = found[0]?.c || null; point = null; show();
    };
    box.hidden = false; q.addEventListener('input', search); q.addEventListener('focus', () => { if (q.value.trim() && res.hidden) search(); });
    // Enter opens the only match, or moves to the first of several. Escape clears.
    box.addEventListener('keydown', (e) => { if (e.key === 'Escape') { q.value = ''; search(); q.focus(); } else if (e.key === 'Enter' && e.target === q && !e.isComposing && q.value.trim()) { e.preventDefault(); const l = [...res.querySelectorAll('a')].filter((a) => a.checkVisibility()); if (l.length === 1 && !out.hidden) l[0].click(); else l[0]?.focus(); } });
    document.addEventListener('pointerdown', (e) => { if (!box.contains(e.target)) res.hidden = true; });
    // Links from the menu and the footer: #dir-… opens that card, #search puts the cursor in the search box.
    const arrive = (smooth) => { const c = cards.find((x) => `#${x.el.id}` === location.hash), how = still || !smooth ? 'instant' : 'smooth'; if (c) { tap = c; show(); c.el.scrollIntoView({ block: wide.matches ? 'center' : 'start', behavior: how }); } else if (location.hash === '#search') { F.scrollIntoView({ block: 'start', behavior: how }); q.focus({ preventScroll: true }); } };
    addEventListener('hashchange', () => arrive(true)); if (location.hash) { arrive(false); if (document.readyState !== 'complete') addEventListener('load', () => setTimeout(() => arrive(false)), { once: true }); }
    document.addEventListener('click', (e) => { const a = e.target.closest('a[href*="#dir-"],a[href$="#search"]'); if (a && a.hash === location.hash && a.pathname === location.pathname) { e.preventDefault(); arrive(true); } });

    // On a phone or tablet the round WhatsApp button steps aside while the cards pass under it, so it never covers their arrows.
    const chat = document.querySelector('.float'); if (chat) new IntersectionObserver((v) => chat.classList.toggle('aside', v.at(-1).isIntersecting && !wide.matches), { rootMargin: '-86% 0px 0px 0px' }).observe(grid);

    // ---------- The six objects, on one canvas behind the words ----------
    if (view) {
      const todo = cards.map((c) => c.key); let last = performance.now(), odd = false;
      const build = () => { if (todo.length) { view.get(todo.shift()); setTimeout(build, 30); } }; (window.requestIdleCallback || setTimeout)(build); // made one by one, so the page never stops for them
      if (!still) seen(grid, () => { came = true; busy = performance.now() + 3000; }, 0.12);
      const paint = (now) => {
        const gone = still ? 1e4 : Math.max(1, now - last), dt = still ? 1e4 : Math.min(120, gone); last = now; const rem = parseFloat(getComputedStyle(document.documentElement).fontSize), g = grid.getBoundingClientRect(), big = wide.matches; view.clear();
        cards.forEach((c, i) => {
          c.came = follow(c.came, came && now > busy - 3000 + i * 130 ? 1 : 0, dt, 420); c.p = follow(c.p, c === cur ? 1 : 0, gone, c === cur ? 100 : 240);
          const k = clamp(c.p), see = clamp(c.came * 1.5) * (1 - k); if (see < 0.02) return; // an open card shows only its list
          const r = c.el.getBoundingClientRect(), s = (0.55 + 0.45 * c.came) * (1 - k * 0.3);
          view.draw({ key: c.key, x: (big ? r.left + r.width / 2 : r.left + 3.7 * rem) - g.left, y: (big ? r.top + 12.95 * rem : r.top + 3 * rem) - g.top, height: (big ? 14.2 : 5) * rem * s, width: (big ? 10.5 : 5) * rem * s, turn: (1 - c.came) * 2.4 + i * 0.12 + k * 1.4, alpha: see, time: still ? 0.6 : now / 1000 + i });
        });
      };
      if (still) { let once = 0; const again = () => { cancelAnimationFrame(once); once = requestAnimationFrame(() => paint(performance.now())); }; new ResizeObserver(again).observe(grid); new MutationObserver(again).observe(grid, { attributes: true, subtree: true, attributeFilter: ['class'] }); again(); }
      else { const frame = (now) => { requestAnimationFrame(frame); if (document.hidden || !near(grid)) return; odd = !odd; if (now < busy || odd) paint(now); }; requestAnimationFrame(frame); } // at rest every other frame is enough
    }
  }

  // ---------- The application moves through its six steps ----------
  {
    const D = $('doc'), st = [...$('steps').children], prom = $('why'), go = (i) => { D.dataset.s = i; st.forEach((l, k) => { l.classList.toggle('on', k === i); l.classList.toggle('past', k < i); }); };
    go(0); st.forEach((l, i) => l.addEventListener('click', () => (still ? go(i) : to(prom, (i + 0.5) / 6))));
    const frame = () => { requestAnimationFrame(frame); if (document.hidden || !near(prom)) return; const p = prog(prom) * 6, i = Math.min(5, Math.floor(p)); if (+D.dataset.s !== i) go(i); D.style.setProperty('--q', (p - i).toFixed(3)); };
    if (!still) requestAnimationFrame(frame);
  }

  // ---------- Reviews: two columns glide past each other, one up and one down (one column on a phone). They wait for a pointer or the Tab key. ----------
  if (!still) {
    const wall = $('wall'), left = wall.querySelector('.revs'), right = left.cloneNode(false), one = matchMedia('(max-width:620px)'), cards = [...left.children];
    // Each column is followed by a copy of itself, so it runs on without a seam. Only the real card is read out or reached with the Tab key.
    const twin = new Map(cards.map((li) => { const c = li.cloneNode(true); c.setAttribute('aria-hidden', 'true'); c.querySelector('a').tabIndex = -1; return [li, c]; })); left.after(right); wall.classList.add('live');
    const cols = [left, right].map((ul, i) => { const s = [{ transform: 'translateY(0)' }, { transform: 'translateY(-50%)' }]; return { ul, down: i === 1, run: ul.animate(i ? s.reverse() : s, { duration: 60000, iterations: Infinity }) }; });
    const deal = () => { cols.forEach(({ ul }, i) => { const own = one.matches ? (i ? [] : cards) : cards.filter((_, k) => k % 2 === i); ul.replaceChildren(...own, ...own.map((li) => twin.get(li))); }); right.hidden = one.matches; }; deal(); one.addEventListener('change', deal);
    const size = new ResizeObserver(() => cols.forEach(({ ul, run }) => { const was = run.effect.getTiming().duration, now = Math.max(ul.offsetHeight / 2 / 28 * 1000, 1000); if (ul.hidden || Math.abs(now - was) < 1) return; const k = ((run.currentTime || 0) % was) / was; run.effect.updateTiming({ duration: now }); run.currentTime = k * now; })); cols.forEach(({ ul }) => size.observe(ul));
    let rate = 1, goal = 1, raf = 0; const ramp = () => { rate += (goal - rate) * 0.12; if (Math.abs(goal - rate) < 0.02) rate = goal; cols.forEach(({ run }) => { run.playbackRate = rate; }); raf = rate === goal ? 0 : requestAnimationFrame(ramp); }, pace = (g) => { goal = g; raf ||= requestAnimationFrame(ramp); };
    wall.addEventListener('pointerenter', (e) => { if (e.pointerType === 'mouse') pace(0); }); wall.addEventListener('pointerleave', () => pace(1));
    wall.addEventListener('focusin', (e) => {
      const li = e.target.closest('.rv'); if (!li || !e.target.matches(':focus-visible')) return; goal = rate = 0; cols.forEach(({ run }) => { run.playbackRate = 0; });
      const { ul, down, run } = cols.find((c) => c.ul.contains(li)), part = Math.max(li.offsetTop - wall.clientHeight * 0.15, 0) / (ul.offsetHeight / 2); run.currentTime = Math.min(down ? 1 - part : part, 0.9999) * run.effect.getTiming().duration; wall.scrollTop = 0;
    });
    wall.addEventListener('focusout', (e) => { if (!wall.contains(e.relatedTarget)) pace(1); });
    new IntersectionObserver((v) => cols.forEach(({ run }) => (v.at(-1).isIntersecting ? run.play() : run.pause()))).observe(wall);
  }
}
