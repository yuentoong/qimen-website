// Day / night mode for every page. Loaded in <head> so the saved choice applies before the page draws.
// Choices: "auto" follows the visitor's device, "light" is Day, "dark" is Night.
(function () {
  var KEY = 'qm.site.theme';
  function saved() { try { return localStorage.getItem(KEY) || 'auto'; } catch (e) { return 'auto'; } }
  function isDark(t) { return t === 'dark' || (t === 'auto' && window.matchMedia && matchMedia('(prefers-color-scheme: dark)').matches); }
  function apply(t) {
    var root = document.documentElement;
    if (t === 'auto') root.removeAttribute('data-theme'); else root.setAttribute('data-theme', t);
    var meta = document.querySelector('meta[name=theme-color]');
    if (meta) meta.setAttribute('content', isDark(t) ? '#0e1312' : '#0f5e59');
    var btns = document.querySelectorAll('.themeSw button');
    for (var i = 0; i < btns.length; i++) btns[i].setAttribute('aria-checked', String(btns[i].getAttribute('data-t') === t));
  }
  var theme = saved();
  apply(theme);
  document.addEventListener('DOMContentLoaded', function () {
    apply(theme);
    document.addEventListener('click', function (e) {
      var b = e.target.closest && e.target.closest('.themeSw button');
      if (!b) return;
      theme = b.getAttribute('data-t');
      try { localStorage.setItem(KEY, theme); } catch (err) {}
      apply(theme);
    });
    if (window.matchMedia) {
      var mq = matchMedia('(prefers-color-scheme: dark)');
      if (mq.addEventListener) mq.addEventListener('change', function () { apply(theme); });
    }
  });
})();
