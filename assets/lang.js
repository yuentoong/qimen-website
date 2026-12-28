// EN | 简体 language switch. Loaded in <head> on every page.
// Each page names its other-language twin in <link rel="alternate" hreflang="...">.
// English is the default; once a visitor picks 简体, English pages send them to the Chinese twin.
(function () {
  var KEY = 'qm.site.lang';
  var isZh = (document.documentElement.lang || '').indexOf('zh') === 0;
  var saved = null;
  try { saved = localStorage.getItem(KEY); } catch (e) {}
  if (!isZh && saved === 'zh') {
    var twin = document.querySelector('link[rel="alternate"][hreflang="zh-Hans"]');
    if (twin) { location.replace(twin.href + location.hash); return; }
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('.lang a[data-lang]');
    if (!a) return;
    try { localStorage.setItem(KEY, a.getAttribute('data-lang')); } catch (err) {}
  });
})();
