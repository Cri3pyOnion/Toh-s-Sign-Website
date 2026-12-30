// Runs in <head> before first paint (kept in a file so the Content Security Policy needs no inline script).
document.documentElement.classList.replace('no-js', 'js');
// Language. The site opens in English. A visitor whose system is set to Chinese is taken to the Chinese page instead, and so is one who chose 中文
// on an earlier visit. Choosing EN or 中文 in the menu is remembered and wins over the system setting. A Chinese page is never swapped for English.
(function () {
  var saved = null;
  try { saved = localStorage.getItem('lang'); } catch (e) { /* storage is off: the system setting decides */ }
  document.addEventListener('click', function (e) {
    var a = e.target.closest ? e.target.closest('.lang a[hreflang]') : null;
    if (a) try { localStorage.setItem('lang', a.hreflang.slice(0, 2)); } catch (x) { /* nothing to remember it in */ }
  });
  if (document.documentElement.lang.slice(0, 2) !== 'en') return;
  var first = String((navigator.languages && navigator.languages[0]) || navigator.language || '').slice(0, 2).toLowerCase();
  if (saved !== 'zh' && (saved === 'en' || first !== 'zh')) return;
  // Only from the page’s own address: the page-not-found page is served at any wrong address, where a relative link would lead nowhere.
  var own = document.querySelector('link[rel="alternate"][hreflang="en"]'), other = document.querySelector('link[rel="alternate"][hreflang^="zh"]');
  var file = function (h) { h = h.split('/').pop(); return h === 'index.html' ? '' : h; };
  if (own && other && file(location.pathname) === file(own.getAttribute('href'))) location.replace(other.getAttribute('href') + location.search + location.hash);
})();
