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

  // ---------- Figures: each digit rolls to its number ----------
  if (!still) document.querySelectorAll('.fig dd').forEach((d, n) => {
    const s = d.textContent, od = document.createElement('span'), reels = []; od.className = 'od'; od.setAttribute('role', 'img'); od.setAttribute('aria-label', s);
    [...s].forEach((c, i) => { const box = document.createElement('span'); if (/\d/.test(c)) { const reel = document.createElement('i'); reel.style.transitionDelay = `${n * 90 + i * 70}ms`; for (const x of '01234567890123456789') { const b = document.createElement('b'); b.textContent = x; reel.append(b); } reels.push([reel, 10 + +c]); box.append(reel); } else box.textContent = c; od.append(box); });
    d.replaceChildren(od); seen(d, () => reels.forEach(([r, k]) => { r.style.transform = `translateY(${-k * 1.1}em)`; }));
  });

  // ---------- Find your license: one 3D object for each group, in as many pieces as it has licenses ----------
  {
    const F = $('services'), cv = $('shape'), view = window.Shapes?.(cv), tabsBox = $('tabs'), tabs = [...tabsBox.children], res = $('res'), kinds = [...document.querySelectorAll('.kind[data-key]')], q = $('q'), N = kinds.length;
    const lists = kinds.map((k) => [...k.querySelectorAll('li')]);
    tabsBox.hidden = false; q.parentElement.hidden = false;
    let cur = -1, hot = -1, found = null, pos = 0, want = 0, mx = 0, tx = 0, last = performance.now(), wake = false;
    const S = kinds.map(() => ({ in: 0, apart: 0 }));
    const show = (i) => {
      cur = i; hot = -1; tabs.forEach((b, k) => b.setAttribute('aria-pressed', String(k === i))); // while searching, the tab shows which group the object belongs to
      kinds.forEach((k, n) => { const on = n === i && !found; k.classList.toggle('on', on); k.inert = !on; });
    };
    const pick = (i, smooth) => { if (still) { want = i; show(i); } else to(F, (i + 0.42) / N, smooth); };
    tabs.forEach((b, i) => b.addEventListener('click', () => { if (found) { q.value = ''; search(); } pick(i); }));
    kinds.forEach((k, n) => lists[n].forEach((li, i) => { const on = () => { hot = lists[n].length - 1 - i; }, off = () => { hot = -1; }; li.addEventListener('pointerenter', on); li.addEventListener('pointerleave', off); li.addEventListener('focusin', on); li.addEventListener('focusout', off); }));
    // Search: English, Chinese and common Malay words. The object is the group with the first match, its matching pieces pulled out in gold.
    const plain = (s) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
    const all = kinds.flatMap((k, n) => lists[n].map((li, i) => ({ n, z: lists[n].length - 1 - i, li, name: plain(li.textContent), text: plain(`${li.textContent} ${li.dataset.find} ${k.querySelector('h3').textContent}`) })));
    const search = () => {
      const words = plain(q.value).trim().split(/\s+/).filter(Boolean);
      if (!words.length) { found = null; res.hidden = true; res.classList.remove('on'); show(still ? Math.max(cur, 0) : Math.min(N - 1, Math.floor(prog(F) * N))); return; }
      found = all.filter((x) => words.every((w) => x.text.includes(w))).sort((a, b) => words.every((w) => b.name.includes(w)) - words.every((w) => a.name.includes(w)));
      const extra = found.length - 8, list = res.querySelector('ul');
      list.replaceChildren(...found.slice(0, 8).map((x) => { const li = document.createElement('li'), a = x.li.querySelector('a').cloneNode(true), s = document.createElement('small'), box = document.createElement('span'); box.append(...a.childNodes); s.textContent = kinds[x.n].querySelector('h3').textContent; box.append(s); a.append(box); li.append(a); li.addEventListener('pointerenter', () => { want = x.n; hot = x.z; focusOn(x.n); }); return li; }));
      res.querySelector('p').textContent = found.length === 1 ? res.dataset.one : res.dataset.many.replace('{n}', found.length); res.querySelector('.more').textContent = extra > 0 ? res.dataset.more.replace('{n}', extra) : '';
      const none = res.querySelector('.none'); none.hidden = !!found.length; list.hidden = !found.length; const a = none.querySelector('a'); a.href = `${a.href.split('?')[0]}?text=${encodeURIComponent(a.dataset.text + q.value.trim())}`;
      res.hidden = false; res.classList.add('on'); if (found.length) { want = found[0].n; focusOn(want); }
    };
    const focusOn = (i) => { const h = hot; show(i); hot = h; };
    q.addEventListener('input', search); q.addEventListener('keydown', (e) => { if (e.key === 'Escape' && q.value) { q.value = ''; search(); } });
    F.addEventListener('pointermove', (e) => { mx = e.clientX / innerWidth * 2 - 1; });
    // Links from the menu and the footer: #dir-… opens that group, #search puts the cursor in the search box.
    const arrive = (smooth) => { const k = kinds.findIndex((x) => `#${x.id}` === location.hash); if (k >= 0) { if (found) { q.value = ''; search(); } pick(k, smooth); } else if (location.hash === '#search') { to(F, 0.07, smooth); q.focus({ preventScroll: true }); } else if (location.hash === '#services') to(F, 0.07, smooth); };
    addEventListener('hashchange', () => arrive(true)); addEventListener('load', () => { if (location.hash) arrive(false); }); if (location.hash) arrive(false);
    document.addEventListener('click', (e) => { const a = e.target.closest('a[href*="#dir-"],a[href$="#services"],a[href$="#search"]'); if (a && a.hash === location.hash && a.pathname === location.pathname) { e.preventDefault(); arrive(true); } });
    show(0);
    const ease = (x) => 1 - (1 - x) ** 3;
    const frame = (now) => {
      const dt = Math.min(120, Math.max(1, now - last)); last = now; requestAnimationFrame(frame);
      if (!near(F) || document.hidden) return;
      if (!still) { const p = prog(F) * N; tabs.forEach((b, i) => b.style.setProperty('--f', found ? (i === cur ? 1 : 0) : clamp(p - i))); if (!found) { const i = Math.min(N - 1, Math.floor(p)); if (i !== cur) show(i); } } else tabs.forEach((b, i) => b.style.setProperty('--f', i === cur ? 1 : 0));
      if (!view) return;
      tx = follow(tx, mx, dt, 160); view.clear();
      const box = cv.getBoundingClientRect(), list = found ? res.querySelector('ul') : kinds[cur].querySelector('ul'), r = list.getBoundingClientRect(), edge = kinds[cur].getBoundingClientRect();
      const top = found ? edge.top + 60 : r.top, H = (found ? edge.height - 60 : r.height), left = document.querySelector('.fin').getBoundingClientRect().left, space = edge.left - left, x = left + space * (innerWidth > 860 ? 0.46 : 0.45), y = top - box.top + H / 2, wide = space * (innerWidth > 860 ? 0.82 : 0.9);
      S.forEach((s, i) => {
        const on = i === cur ? 1 : 0; s.in = follow(s.in, on, dt, on ? 260 : 150); s.apart = follow(s.apart, on && s.in > 0.72 ? 1 : 0, dt, 260);
        if (s.in < 0.02) { s.side = null; return; }
        s.side ??= on ? 1 : -1; if (!on) s.side = i < cur ? -1 : 1; const k = ease(clamp(s.in)), m = view.get(kinds[i].dataset.key), h = Math.min(H * 0.99, wide / 0.56 * 1.25);
        const pull = found ? found.filter((f) => f.n === i).map((f) => f.z) : [];
        view.draw({ key: kinds[i].dataset.key, x: x + (1 - k) * s.side * space * 1.1, y: y + (1 - k) * H * 0.06, height: H * 0.99, width: wide, apart: ease(s.apart), turn: tx * 0.5 + (1 - k) * s.side * 2.2, hot: found && hot < 0 ? pull : hot, ease: still ? 1 : 1 - Math.exp(-dt / 110), alpha: clamp((s.in - 0.05) * 1.6), back: (1 - k) * 2.6, time: still ? 0.6 : now / 1000 });
        if (on && !found) { const f = Math.min(1, wide / (H * 0.99) / 0.56); lists[i].forEach((li, n) => li.style.setProperty('--l', `${Math.max(10, edge.left - x - m.wide[lists[i].length - 1 - n] * H * f * 0.98 - 4).toFixed(0)}px`)); }
      });
    };
    requestAnimationFrame(frame);
  }

  // ---------- The application moves through its six steps, and the reviews fly past ----------
  {
    const D = $('doc'), st = [...$('steps').children], prom = $('why'), go = (i) => { D.dataset.s = i; st.forEach((l, k) => l.classList.toggle('on', k === i)); };
    go(0); st.forEach((l, i) => l.addEventListener('click', () => (still ? go(i) : to(prom, (i + 0.5) / 6))));
    const V = $('reviews'), box = $('fly'), score = $('score'), cards = [...box.querySelectorAll('.rv')], words = [...box.querySelectorAll('.said li')], it = [];
    cards.forEach((e, i) => it.push({ e, at: 1 + i * 0.78, s: i % 2 ? -1 : 1 })); words.forEach((e, i) => it.push({ e, at: 0.62 + i * 1.56, s: i % 2 ? 1 : -1, w: true }));
    const end = 1 + (cards.length - 1) * 0.78, span = end + 0.2; let rp = 0, last = performance.now();
    const frame = (now) => {
      const dt = Math.min(120, now - last); last = now; requestAnimationFrame(frame); if (document.hidden) return;
      if (near(prom)) { const p = prog(prom) * 6, i = Math.min(5, Math.floor(p)); if (+D.dataset.s !== i) go(i); D.style.setProperty('--q', (p - i).toFixed(3)); }
      if (!near(V)) return;
      rp = follow(rp, prog(V) * span, dt, 130); const W = innerWidth, H = box.clientHeight, wide = W > 860;
      for (const x of it) {
        const t = rp - x.at, a = Math.abs(t), stay = x.at >= end - 0.01, z = x.w ? t * 1900 : t < 0 ? -2600 * a ** 1.7 : stay ? 0 : 1500 * a ** 1.8, o = clamp(t < 0 ? (x.w ? 1.15 - a * 3.2 : 1.35 - a * 2.1) : stay ? 1 : 1.35 - a * (x.w ? 3.2 : 2.7));
        x.e.style.visibility = o > 0.01 ? 'visible' : 'hidden'; x.e.style.opacity = o; if (!x.w) x.e.style.pointerEvents = o > 0.6 ? 'auto' : 'none';
        const sx = x.w ? x.s * (wide ? W * 0.27 : W * 0.13) : x.s * (wide ? W * 0.17 : W * 0.03), sy = x.w ? (x.s > 0 ? -1 : 1) * H * (wide ? 0.27 : 0.29) : H * 0.15;
        x.e.style.transform = `translate3d(${sx}px,${sy}px,${z}px) rotateY(${x.w ? 0 : -x.s * (wide ? 9 : 4) + clamp(t, -1, 1) * -x.s * 22}deg)`; x.e.style.zIndex = Math.round(1000 + z / 10);
      }
      const k = clamp(rp / 0.7); score.style.transform = `translateY(-50%) translate3d(0,${-k * H * (wide ? 0.13 : 0.15)}px,${-k * (wide ? 760 : 330)}px) scale(${0.82 + 0.18 * clamp(1 - V.getBoundingClientRect().top / H)})`; score.style.opacity = 1 - 0.45 * k; score.style.setProperty('--o', clamp(1 - rp / 0.3));
    };
    if (!still) {
      requestAnimationFrame(frame);
      cards.forEach((c, i) => c.addEventListener('focusin', () => { if (c.querySelector('a').matches(':focus-visible')) to(V, it[i].at / span); })); // the Tab key brings each card forward
    }
  }

  // ---------- The enquiry: three choices write the WhatsApp message. It shows a few by itself until someone touches it. ----------
  {
    const box = $('sn'), pk = [...box.querySelectorAll('.pk')], v = { b: 0, p: 0, n: 1 }, text = (e) => e.querySelector('select').options; let mine = false;
    const put = (e, roll) => {
      const k = e.dataset.k, s = e.firstElementChild, sel = e.querySelector('select'); s.textContent = text(e)[v[k]].textContent; sel.selectedIndex = v[k]; e.style.width = `${Math.ceil(s.getBoundingClientRect().width + 1)}px`;
      if (roll && !still) { e.classList.remove('sw'); void e.offsetWidth; e.classList.add('sw'); }
      const m = pk.reduce((t, x) => t.replace(`{${x.dataset.k}}`, text(x)[v[x.dataset.k]].textContent), box.dataset.say); $('mt').textContent = m; $('ms').href = `${$('ms').href.split('?')[0]}?text=${encodeURIComponent(m)}`;
    };
    pk.forEach((e) => { const s = e.querySelector('select'); for (const n of ['pointerdown', 'focus']) s.addEventListener(n, () => { mine = true; }); s.addEventListener('change', () => { mine = true; v[e.dataset.k] = s.selectedIndex; put(e, true); }); });
    const all = () => pk.forEach((e) => put(e)); all(); document.fonts?.ready.then(all); addEventListener('resize', all); addEventListener('pageshow', all);
    if (!still) { let n = 0; setInterval(() => { if (mine || !near(box) || document.hidden) return; const e = pk[[0, 2, 1, 2][n++ % 4]], k = e.dataset.k; v[k] = (v[k] + 1) % text(e).length; put(e, true); }, 2600); }
  }
}
