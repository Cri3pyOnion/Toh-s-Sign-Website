// License check: one question at a time, then the results whose rule matches an answer.
// The second question only offers what fits the first answer. "None of these" clears the other ticks.
// The answers stay in this browser tab until it is closed (so a look at a license page, or a change of language, loses nothing). Nothing is sent until the WhatsApp button is pressed.
{
  const box = document.querySelector('.ck'), form = box?.querySelector('.ck-form');
  if (form) {
    const qs = [...form.querySelectorAll('.ck-q')], back = form.querySelector('.ck-back'), next = form.querySelector('.ck-next'), need = form.querySelector('.ck-need');
    const result = box.querySelector('.ck-result'), yours = result.querySelector('.ck-yours dl');
    const picked = (q) => [...q.querySelectorAll('input:checked')];
    const words = (q) => picked(q).map((i) => i.nextElementSibling.textContent.trim()).join(form.dataset.sep);
    let at = 0, changing = false, done = false, before = null; // before: the answers as they were when "Change" was pressed

    const KEY = 'license-check';
    const keep = () => { try { sessionStorage.setItem(KEY, JSON.stringify({ at, done, picks: qs.flatMap((q) => picked(q).map((i) => `${i.name}:${i.value}`)) })); } catch { /* private mode: the check works without it */ } };
    const kept = () => { try { return JSON.parse(sessionStorage.getItem(KEY)); } catch { return null; } };

    const fit = () => {
      const kind = picked(qs[0])[0]?.value;
      form.querySelectorAll('[data-for]').forEach((o) => { o.hidden = !!kind && !o.dataset.for.split(' ').includes(kind); if (o.hidden) o.querySelector('input').checked = false; });
    };
    const label = () => { back.textContent = changing ? back.dataset.keep : back.dataset.back; next.textContent = at === qs.length - 1 || (changing && at > 0) ? next.dataset.see : next.dataset.next; };
    const show = (i, focus = true) => {
      at = i; done = false; need.textContent = '';
      qs.forEach((q, k) => { q.hidden = k !== i; });
      back.hidden = i === 0 && !changing; label();
      form.hidden = false; result.hidden = true; box.classList.remove('is-done');
      if (focus) {
        qs[i].querySelector('legend').focus({ preventScroll: true }); // Move the page only when the question would start out of sight, under the header or low on the screen.
        const y = form.getBoundingClientRect().top; if (y < 80 || y > window.innerHeight * 0.5) form.scrollIntoView({ block: 'start' });
      }
      keep();
    };
    const finish = (focus = true) => {
      const have = new Set(qs.flatMap((q) => picked(q).map((i) => `${i.name}:${i.value}`)));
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
        dt.textContent = q.dataset.short; dd.textContent = words(q);
        hide.className = 'visually-hidden'; hide.textContent = ` ${q.dataset.short}`;
        b.type = 'button'; b.append(yours.dataset.change, hide); b.addEventListener('click', () => { changing = true; before = [...form.querySelectorAll('input:checked')]; show(i); });
        row.append(dt, dd, b); return row;
      }));
      result.querySelector('.ck-list').dataset.n = names.length; // one, two and four results get their own layout
      const send = result.querySelector('.ck-send');
      send.href = `${send.href.split('?')[0]}?text=${encodeURIComponent([form.dataset.intro, '', form.dataset.answers, ...qs.map((q) => `- ${words(q)}`), '', form.dataset.results, ...(names.length ? names : ['-'])].join('\n'))}`;
      changing = false; done = true;
      form.hidden = true; result.hidden = false; box.classList.add('is-done');
      if (focus) { window.scrollTo({ top: 0, behavior: 'instant' }); result.querySelector('h2').focus({ preventScroll: true }); }
      keep();
    };
    const go = () => {
      if (!picked(qs[at]).length) { need.textContent = qs[at].dataset.need; qs[at].querySelector('.ck-opt:not([hidden]) input').focus({ preventScroll: true }); return; }
      if (at === 0) fit();
      // After "Change" the result comes straight back. A new business type changes the second question, so that one is asked again.
      if (at === qs.length - 1 || (changing && at > 0)) finish(); else show(at + 1);
    };
    form.addEventListener('change', (e) => {
      const i = e.target;
      if (i.type === 'checkbox' && i.checked) picked(qs[at]).forEach((o) => { if (o !== i && (i.value === 'none' || o.value === 'none')) o.checked = false; });
      if (picked(qs[at]).length) need.textContent = '';
      keep();
    });
    form.addEventListener('submit', (e) => { e.preventDefault(); go(); });
    form.addEventListener('keydown', (e) => { if (e.key === 'Enter' && e.target.matches('input')) { e.preventDefault(); go(); } });
    next.addEventListener('click', go);
    back.addEventListener('click', () => {
      if (!changing) { show(at - 1); return; }
      form.reset(); before.forEach((i) => { i.checked = true; }); fit(); finish(); // back to the result, answers untouched
    });
    result.querySelector('.ck-again').addEventListener('click', () => { form.reset(); changing = false; fit(); show(0); });

    const was = kept();
    if (was?.picks) {
      form.reset();
      was.picks.forEach((x) => { const [n, v] = x.split(':'); const i = form.querySelector(`input[name="${n}"][value="${v}"]`); if (i) i.checked = true; });
      fit();
      const gap = qs.findIndex((q) => !picked(q).length); // never past a question without an answer
      if (was.done && gap < 0) finish(false); else show(gap < 0 ? was.at : Math.min(was.at, gap), false);
    } else show(0, false);
  }
}
