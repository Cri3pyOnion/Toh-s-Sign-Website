// Runs in <head> before first paint (kept in a file so the Content Security Policy needs no inline script).
document.documentElement.classList.replace('no-js', 'js');
// Reduced motion, data saver and very small devices get the still license on the homepage (the same tests as in cert.js), so that picture can load at once.
if (!matchMedia('(prefers-reduced-motion: no-preference)').matches || (navigator.connection && navigator.connection.saveData) || (navigator.deviceMemory || 8) <= 2 || (navigator.hardwareConcurrency || 8) <= 2) document.documentElement.classList.add('still');
// Contact page: outside office hours (Monday to Friday, 8:30 am to 6:00 pm in Malaysia, 8 hours ahead all year) one more line is shown, so the page knows before it is drawn.
(function () {
  var t = new Date(Date.now() + 288e5), day = t.getUTCDay(), mins = t.getUTCHours() * 60 + t.getUTCMinutes();
  if (day < 1 || day > 5 || mins < 510 || mins >= 1080) document.documentElement.classList.add('is-after-hours');
})();
// Contact chat and license check, for a visitor whose answers are kept in this tab: what those answers change stays out of sight (contact.css, check.css) until
// contact.js or check.js has put them back, so the page is not first drawn without them and then moved. If that script never comes, it shows all the same.
(function () {
  var root = document.documentElement, page = /\/(contact|check)(-zh)?(\.html)?$/.exec(location.pathname), waiting = false;
  if (!page) return;
  try {
    var was = JSON.parse(sessionStorage.getItem(page[1] === 'contact' ? 'contact-chat' : 'license-check')), step = history.state;
    waiting = page[1] === 'contact' ? was.picks.some(function (i) { return i >= 0; })
      : was.changing || (step && step.at !== undefined ? step.at : was.done ? 1 : was.at) > 0; // on the first question nothing moves
  } catch (e) { /* nothing kept, or storage is off */ }
  if (!waiting) return;
  var reveal = function () { root.classList.remove('is-restoring'); };
  root.classList.add('is-restoring');
  document.addEventListener('DOMContentLoaded', reveal); setTimeout(reveal, 3000);
})();
// Language. The site opens in English. A visitor whose system is set to Chinese is taken to the Chinese page instead, and so is one who chose 中文
// on an earlier visit. Any link to the other language is remembered and wins over the system setting. A Chinese page is never swapped for English.
// The swap happens only on entering the site: a page reached from another page here was the visitor’s own choice, even if storage could not keep it.
(function () {
  var saved = null;
  try { saved = localStorage.getItem('lang'); } catch (e) { /* storage is off: the system setting decides */ }
  document.addEventListener('click', function (e) {
    var a = e.target.closest ? e.target.closest('a[hreflang]') : null;
    if (a && a.host === location.host) try { localStorage.setItem('lang', a.hreflang.slice(0, 2)); } catch (x) { /* nothing to remember it in */ }
  });
  if (document.documentElement.lang.slice(0, 2) !== 'en') return;
  var first = String((navigator.languages && navigator.languages[0]) || navigator.language || '').slice(0, 2).toLowerCase();
  var own = document.querySelector('link[rel="alternate"][hreflang="en"]'), other = document.querySelector('link[rel="alternate"][hreflang^="zh"]');
  var file = function (h) { h = h.split('/').pop(); return h === 'index.html' ? '' : h; };
  if (!own || !other || saved === 'en') return;
  // Back or Forward to an English page shows that page: swapping it again would make the button seem to do nothing.
  var visit = performance.getEntriesByType && performance.getEntriesByType('navigation')[0];
  if (visit && visit.type === 'back_forward') return;
  var here = file(location.pathname) === file(own.getAttribute('href')), inside = document.referrer.indexOf(location.origin + '/') === 0;
  // The page-not-found page is served at any wrong address, and that was nobody’s choice, so a visitor coming from a Chinese page here gets it in Chinese as well.
  // Its links are full paths, so the Chinese one is reached from wherever that is; the wrong address has nothing to carry over.
  if (!here && file(own.getAttribute('href')) === '404.html') {
    if (saved === 'zh' || first === 'zh' || (inside && /[/-]zh\.html$/.test(document.referrer.split(/[?#]/)[0]))) location.replace(other.href);
  } else if (here && !inside && (saved === 'zh' || first === 'zh')) location.replace(other.getAttribute('href') + location.search + location.hash);
})();
