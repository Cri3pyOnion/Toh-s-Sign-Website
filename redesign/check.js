// License check: one question at a time, then the results whose rule matches an answer.
// The second question only offers what fits the first answer. "None of these" clears the other ticks.
// Every question and the result is a step in the browser’s own history, so the Back button of a phone or browser goes one question back, the same as Back on the page.
// The answers stay in this browser tab until it is closed (so a look at a license page, or a change of language, loses nothing). Nothing is sent until the WhatsApp button is pressed.
{
  const box = document.querySelector('.ck'), form = box?.querySelector('.ck-form');
  if (form) {
    const qs = [...form.querySelectorAll('.ck-q')], back = form.querySelector('.ck-back'), next = form.querySelector('.ck-next'), need = form.querySelector('.ck-need');
    const result = box.querySelector('.ck-result'), yours = result.querySelector('.ck-yours dl');
    const act = result.querySelector('.ck-act'), list = result.querySelector('.ck-list'), fold = result.querySelector('.ck-fold');
    const picked = (q) => [...q.querySelectorAll('input:checked')];
    const picks = () => qs.flatMap((q) => picked(q).map((i) => `${i.name}:${i.value}`));
    const put = (all) => { form.reset(); all.forEach((x) => { const [n, v] = x.split(':'); const i = form.querySelector(`input[name="${n}"][value="${v}"]`); if (i) i.checked = true; }); };
    const words = (q) => picked(q).map((i) => i.nextElementSibling.textContent.trim()).join(form.dataset.sep);
    // The bar with Next gets its own pane only while it floats over the answers.
    { const nav = form.querySelector('.ck-nav'), over = () => { const f = form.getBoundingClientRect(); nav.classList.toggle('over', !form.hidden && f.bottom - nav.getBoundingClientRect().bottom > 8); }; addEventListener('scroll', over, { passive: true }); new ResizeObserver(over).observe(form); addEventListener('resize', over); }
    // A tap or click on the answer of a one-answer question goes on by itself. From the keyboard the answers can be looked through first, so there Next does it.
    let going = 0; form.addEventListener('click', (e) => { if (!e.detail || !e.target.closest('.ck-opt') || !e.target.closest('.ck-q').querySelector('[type="radio"]')) return; const q = e.target.closest('.ck-q'); clearTimeout(going); going = setTimeout(() => { if (!q.hidden && !form.hidden && q.querySelector(':checked')) next.click(); }, 320); });
    let at = 0, changing = false, done = false, before = null; // before: the answers as they were when "Change" was pressed
    let rounds = {}; // the answers of every round: "Start again" begins a new one, and Back finds the earlier one with its answers

    const KEY = 'license-check';
    let last = null;
    const keep = () => { rounds[step.round] = picks(); last = JSON.stringify({ at, done, changing, before, round: step.round, rounds }); try { sessionStorage.setItem(KEY, last); } catch { /* private mode: the check works without it */ } };
    const kept = () => { try { return sessionStorage.getItem(KEY); } catch { return null; } };

    // ---------- History ----------
    // step: what the browser remembers with the entry on screen. at: the question, or END for the result · round: which round of answers it belongs to · n: how many entries of that round lie before this one ·
    // ch: reached with "Change" · up: how many entries back the result is, then · same: entries just before this one that show the same question (a jump to #main adds one).
    const END = qs.length;
    let step = { at: 0, round: 0, n: 0, up: 0, ch: false, same: 0 }, landing = null;
    const swap = (s) => { step = { ...step, ...s }; history.replaceState(step, ''); };
    const push = (s) => { step = { round: step.round, n: step.n + 1, up: 0, ch: false, same: 0, ...s }; history.scrollRestoration = 'manual'; history.pushState(step, ''); };
    // Goes k entries back and then does `then` there, whatever that entry showed before.
    const jump = (k, then) => { if (!k) { then(); return; } landing = then; history.scrollRestoration = 'manual'; history.go(-k); };

    const fit = () => {
      const kind = picked(qs[0])[0]?.value;
      form.querySelectorAll('[data-for]').forEach((o) => { o.hidden = !!kind && !o.dataset.for.split(' ').includes(kind); if (o.hidden) o.querySelector('input').checked = false; });
      form.querySelectorAll('.ck-group').forEach((g) => { g.hidden = !g.querySelector('.ck-opt:not([hidden])'); }); // a heading with nothing under it goes too
    };
    // The message under the question, and the same thing said to screen readers: on the question for a single choice, on each box when several may be ticked.
    const ask = (text) => {
      need.textContent = text;
      const q = qs[at];
      [q, ...q.querySelectorAll('[type="checkbox"]')].forEach((el) => { if (text) el.setAttribute('aria-invalid', 'true'); else el.removeAttribute('aria-invalid'); });
    };
    const label = () => { back.textContent = changing ? back.dataset.keep : back.dataset.back; next.textContent = at === END - 1 || (changing && at > 0) ? next.dataset.see : next.dataset.next; };
    // Tells the 3D object beside the questions (page.js) how far along the visitor is.
    const tell = () => box.dispatchEvent(new CustomEvent('step', { detail: { at, kind: picked(qs[0])[0]?.value } }));
    const show = (i, focus = true) => {
      ask(''); at = i; done = false;
      box.classList.toggle('is-under-way', i > 0); // the introduction is for the first question only
      qs.forEach((q, k) => { q.hidden = k !== i; });
      back.hidden = i === 0 && !changing; label();
      form.hidden = false; result.hidden = true; box.classList.remove('is-done');
      if (focus) {
        qs[i].querySelector('legend').focus({ preventScroll: true });
        // Every question starts at the same place, the top of the page. On a very low screen the title is skipped.
        window.scrollTo({ top: 0, behavior: 'instant' });
        if (form.getBoundingClientRect().top > window.innerHeight * 0.5) form.scrollIntoView({ block: 'start', behavior: 'instant' });
      }
      keep(); tell();
    };
    const finish = (focus = true) => {
      const have = new Set(picks());
      const applies = (el) => el.dataset.rule.split(' ').some((x) => have.has(x));
      const names = [], pages = new Set();
      result.querySelectorAll('.ck-r').forEach((r) => {
        r.hidden = !applies(r);
        if (!r.hidden) { names.push(`- ${r.querySelector('h3').textContent.trim()}`); pages.add(r.querySelector('a').getAttribute('href').split('#')[0]); }
      });
      const also = result.querySelector('.ck-also');
      also.querySelectorAll('li').forEach((li) => { li.hidden = !applies(li) || pages.has(li.querySelector('a').getAttribute('href')); });
      also.hidden = !also.querySelector('li:not([hidden])');
      result.querySelectorAll('[data-stage]').forEach((p) => { p.hidden = !have.has(`stage:${p.dataset.stage}`); });
      result.querySelectorAll('[data-where]').forEach((p) => { p.hidden = !have.has(`where:${p.dataset.where}`); });
      yours.replaceChildren(...qs.map((q, i) => {
        const row = document.createElement('div'), dt = document.createElement('dt'), dd = document.createElement('dd'), b = document.createElement('button'), hide = document.createElement('span');
        dt.textContent = q.dataset.short; dd.append(words(q));
        hide.className = 'vh'; hide.textContent = ` ${q.dataset.short}`;
        b.type = 'button'; b.append(yours.dataset.change, hide); b.addEventListener('click', () => { if (landing) return; before = picks(); changing = true; push({ at: i, ch: true, up: 1 }); show(i); });
        dd.append(' ', b); row.append(dt, dd); return row;
      }));
      const text = encodeURIComponent([form.dataset.intro, '', form.dataset.answers, ...qs.map((q) => `- ${words(q)}`), '', form.dataset.results, ...(names.length ? names : ['-'])].join('\n'));
      result.querySelectorAll('.ck-send').forEach((send) => { send.href = `${send.href.split('?')[0]}?text=${text}`; }); // one with the advice, one at the end
      changing = false; before = null; done = true; open(false);
      form.hidden = true; result.hidden = false; box.classList.add('is-done');
      if (focus) { window.scrollTo({ top: 0, behavior: 'instant' }); result.querySelector('h2').focus({ preventScroll: true }); }
      keep();
    };
    // The answers in short. On phones they are folded to one row, and the advice comes after the licenses, so the first license is on the first screen (page.css hides the rest).
    const open = (yes) => { fold.setAttribute('aria-expanded', String(yes)); fold.parentElement.classList.toggle('is-open', yes); };
    fold.addEventListener('click', () => open(fold.getAttribute('aria-expanded') !== 'true'));
    const phone = window.matchMedia('(max-width: 40rem)');
    const place = () => {
      const held = act.contains(document.activeElement) ? document.activeElement : null; // moving the card would drop the focus
      if (phone.matches) list.after(act); else list.before(act);
      if (held) held.focus({ preventScroll: true });
      if (held && document.activeElement !== held) result.querySelector('.ck-end .ck-send').focus({ preventScroll: true }); // on phones the card has no button, the last row has it
    };
    phone.addEventListener('change', place); place();

    // The result after "Change" is the entry the visitor came from, not a second one.
    const toResult = () => { const { n, up } = step; jump(up, () => { swap({ at: END, n: n - up, up: 0, ch: false, same: 0 }); finish(); }); };
    const go = () => {
      if (landing) return;
      if (!picked(qs[at]).length) { ask(qs[at].dataset.need); qs[at].querySelector('.ck-opt:not([hidden]) input').focus({ preventScroll: true }); return; }
      if (at === 0) fit();
      // After "Change" the result comes straight back. A new business type changes the second question, so that one is asked again.
      if (changing && at > 0) toResult();
      else if (at === END - 1) { push({ at: END }); finish(); }
      else { push({ at: at + 1, ch: changing, up: changing ? step.up + 1 : 0 }); show(at + 1); }
    };
    form.addEventListener('change', (e) => {
      const i = e.target;
      if (i.type === 'checkbox' && i.checked) picked(qs[at]).forEach((o) => { if (o !== i && (i.value === 'none' || o.value === 'none')) o.checked = false; });
      if (picked(qs[at]).length) ask('');
      keep(); tell();
    });
    form.addEventListener('submit', (e) => { e.preventDefault(); go(); });
    form.addEventListener('keydown', (e) => { if (e.key === 'Enter' && e.target.matches('input')) { e.preventDefault(); go(); } });
    next.addEventListener('click', go);
    back.addEventListener('click', () => {
      if (landing) return;
      if (changing) { put(before); fit(); toResult(); } // back to the result, answers untouched
      else if (step.n > step.same) { history.scrollRestoration = 'manual'; history.go(-1 - step.same); }
      else { swap({ at: at - 1, same: 0 }); show(at - 1); } // the page was opened at this question (after a change of language), so there is no earlier entry
    });
    result.querySelector('.ck-again').addEventListener('click', () => {
      if (landing) return;
      form.reset(); fit(); push({ at: 0, n: 0, round: Math.max(...Object.keys(rounds)) + 1 }); show(0); // a new entry, so Back returns to this result
    });

    // Shows the step an entry stands for. Leaving a change by going back leaves the answers as they were; a question without an answer is never passed.
    const follow = (s, focus) => {
      if (changing && (!s.ch || s.round !== step.round)) { put(before); changing = false; before = null; }
      if (s.round !== step.round) { rounds[step.round] = picks(); put(rounds[s.round] || []); }
      const fresh = s.ch && !changing;
      fit();
      const gap = qs.findIndex((q) => !picked(q).length);
      if (fresh && gap >= 0 && s.n > 0) { history.go(-s.n); return; } // that change belonged to answers since cleared
      if (gap >= 0 && s.at > gap && s.n >= s.at - gap) { history.go(gap - s.at); return; }
      if (fresh) before = picks();
      changing = s.ch; step = s;
      if (gap >= 0 && s.at > gap) swap({ at: gap });
      if (step.at === END) finish(focus); else show(step.at, focus);
    };
    window.addEventListener('popstate', ({ state }) => {
      if (landing) { const then = landing; landing = null; then(); return; }
      if (state?.at === undefined) { swap({ n: step.n + 1, up: step.ch ? step.up + 1 : 0, same: step.same + 1 }); return; } // a jump within the page, such as "Skip to content"
      follow(state, true);
    });
    const start = () => {
      let was; try { was = JSON.parse(kept()); } catch { was = null; }
      if (was?.rounds) rounds = was.rounds;
      // A reload, or a return from another page, finds the step in the history; anyone else starts where the answers stop.
      const here = history.state?.at === undefined ? null : history.state, round = here ? here.round || 0 : was?.round || 0;
      before = (round === was?.round && was.before) || null; changing = !!(before && was.changing); put(rounds[round] || []);
      if (!changing && was?.changing && was.before) rounds[was.round] = was.before;
      const own = here ? { ...here, round } : { ...step, round, at: was?.done ? END : was?.at || 0, ch: changing };
      history.replaceState(own, ''); step = own; follow(own, false);
    };
    start();
    document.documentElement.classList.remove('is-restoring'); // set in head.js: the question or the result is back, so it may show
    // Leaving for a license page and coming back finds the result where it was. The answers may have changed on the page in the other language meanwhile.
    window.addEventListener('pagehide', () => { history.scrollRestoration = 'auto'; });
    window.addEventListener('pageshow', (e) => { if (e.persisted && kept() !== last) start(); });
  }
}
