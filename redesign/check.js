// License check: shows one question at a time, then the results whose rule matches an answer.
// "None of these" clears the other ticks. Nothing is stored or sent until the WhatsApp button is pressed.
{
  const box = document.querySelector('.ck'), form = box?.querySelector('.ck-form');
  if (form) {
    const qs = [...form.querySelectorAll('.ck-q')], back = form.querySelector('.ck-back'), next = form.querySelector('.ck-next');
    const result = box.querySelector('.ck-result');
    const picked = (q) => [...q.querySelectorAll('input:checked')];
    let at = 0;
    const show = (i, focus = true) => {
      at = i;
      qs.forEach((q, k) => { q.hidden = k !== i; });
      back.hidden = i === 0; next.textContent = i === qs.length - 1 ? next.dataset.see : next.dataset.next; next.disabled = !picked(qs[i]).length;
      if (focus) { qs[i].querySelector('legend').focus({ preventScroll: true }); form.scrollIntoView({ block: 'start' }); }
    };
    const finish = () => {
      const have = new Set(qs.flatMap((q) => picked(q).map((i) => `${i.name}:${i.value}`)));
      const names = [];
      result.querySelectorAll('.ck-r').forEach((r) => {
        r.hidden = !r.dataset.rule.split(' ').some((x) => have.has(x));
        if (!r.hidden) names.push(`- ${r.querySelector('h3').textContent.trim()}`);
      });
      result.querySelectorAll('[data-stage]').forEach((p) => { p.hidden = !have.has(`stage:${p.dataset.stage}`); });
      const answers = qs.map((q) => `- ${picked(q).map((i) => i.nextElementSibling.textContent.trim()).join(form.dataset.sep)}`);
      result.querySelector('.ck-list').dataset.n = names.length; // one, two and three results get their own layout
      const send = result.querySelector('.ck-send');
      send.href = `${send.href.split('?')[0]}?text=${encodeURIComponent([form.dataset.intro, '', form.dataset.answers, ...answers, '', form.dataset.results, ...(names.length ? names : ['-'])].join('\n'))}`;
      form.hidden = true; result.hidden = false; box.classList.add('is-done');
      window.scrollTo(0, 0); result.querySelector('h2').focus({ preventScroll: true });
    };
    form.addEventListener('change', (e) => {
      const i = e.target;
      if (i.type === 'checkbox' && i.checked) picked(qs[at]).forEach((o) => { if (o !== i && (i.value === 'none' || o.value === 'none')) o.checked = false; });
      next.disabled = !picked(qs[at]).length;
    });
    form.addEventListener('submit', (e) => { e.preventDefault(); if (!next.disabled) next.click(); });
    form.addEventListener('keydown', (e) => { if (e.key === 'Enter' && e.target.matches('input') && !next.disabled) { e.preventDefault(); next.click(); } });
    next.addEventListener('click', () => (at < qs.length - 1 ? show(at + 1) : finish()));
    back.addEventListener('click', () => show(at - 1));
    result.querySelector('.ck-again').addEventListener('click', () => { form.reset(); form.hidden = false; result.hidden = true; box.classList.remove('is-done'); show(0); });
    show(0, false);
  }
}
