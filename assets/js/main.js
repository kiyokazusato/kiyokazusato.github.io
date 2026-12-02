(function () {
  'use strict';
  var root = document.documentElement;
  var KEY = 'theme';

  function syncThemeButton() {
    var btn = document.querySelector('.theme-toggle');
    if (!btn) return;
    var dark = root.getAttribute('data-theme') === 'dark';
    btn.setAttribute('aria-pressed', dark ? 'true' : 'false');
    btn.setAttribute('aria-label', dark ? 'ライトモードに切り替え' : 'ダークモードに切り替え');
  }

  function download(filename, text, type) {
    var blob = new Blob([text], { type: type || 'text/plain;charset=utf-8' });
    var url = URL.createObjectURL(blob);
    var a = document.createElement('a');
    a.href = url; a.download = filename;
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(url); }, 1000);
  }

  function initFilters() {
    var form = document.getElementById('pub-filters');
    if (!form) return;
    var items = Array.prototype.slice.call(document.querySelectorAll('[data-pub]'));
    var count = document.getElementById('result-count');
    var empty = document.getElementById('no-results');
    function apply() {
      var q = (form.q.value || '').trim().toLowerCase();
      var selects = Array.prototype.slice.call(form.querySelectorAll('select'));
      var n = 0;
      items.forEach(function (el) {
        var cite = el.querySelector('.pub-cite');
        var text = (cite ? cite.textContent : el.textContent) + ' ' + (el.dataset.venue || '');
        var ok = (!q || text.toLowerCase().indexOf(q) !== -1) && selects.every(function (s) {
          return !s.value || el.dataset[s.name] === s.value;
        });
        el.hidden = !ok;
        if (ok) n++;
      });
      if (count) count.textContent = n + ' 件';
      if (empty) empty.hidden = n !== 0;
      document.querySelectorAll('[data-pub-group]').forEach(function (g) {
        g.hidden = !g.querySelector('[data-pub]:not([hidden])');
      });
    }
    form.addEventListener('input', apply);
    form.addEventListener('change', apply);
    form.addEventListener('submit', function (e) { e.preventDefault(); });
    apply();
  }

  document.addEventListener('DOMContentLoaded', function () {
    syncThemeButton();
    var themeBtn = document.querySelector('.theme-toggle');
    if (themeBtn) themeBtn.addEventListener('click', function () {
      var next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      try { localStorage.setItem(KEY, next); } catch (e) {}
      syncThemeButton();
    });

    var menuBtn = document.querySelector('.menu-toggle');
    var links = document.getElementById('nav-links');
    if (menuBtn && links) {
      menuBtn.addEventListener('click', function () {
        var open = links.classList.toggle('open');
        menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
        menuBtn.setAttribute('aria-label', open ? 'メニューを閉じる' : 'メニューを開く');
      });
      document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape' && links.classList.contains('open')) {
          links.classList.remove('open');
          menuBtn.setAttribute('aria-expanded', 'false');
          menuBtn.focus();
        }
      });
    }

    document.addEventListener('click', function (e) {
      var el = e.target.closest('[data-cite]');
      if (el) {
        var src = document.getElementById(el.getAttribute('data-src'));
        if (!src) return;
        var kind = el.getAttribute('data-cite');
        download(el.getAttribute('data-file'), src.textContent.trim() + '\n',
          kind === 'ris' ? 'application/x-research-info-systems' : 'application/x-bibtex');
      }
      var cp = e.target.closest('[data-copy]');
      if (cp) {
        var node = document.getElementById(cp.getAttribute('data-copy'));
        if (node && navigator.clipboard) {
          var label = cp.textContent;
          navigator.clipboard.writeText(node.textContent.replace(/\s+/g, ' ').trim()).then(function () {
            cp.textContent = 'Copied';
            setTimeout(function () { cp.textContent = label; }, 1500);
          });
        }
      }
      if (e.target.closest('[data-print]')) window.print();
    });

    initFilters();

    var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var reveals = document.querySelectorAll('.reveal');
    if (!reduce && 'IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
        });
      }, { rootMargin: '0px 0px -8% 0px' });
      reveals.forEach(function (el) { io.observe(el); });
    } else {
      reveals.forEach(function (el) { el.classList.add('in'); });
    }
  });
})();

/* Research Agenda Map: 関連ノードの強調 */
(function () {
  var svg = document.querySelector('.agenda-map');
  if (!svg) return;
  var all = svg.querySelectorAll('[data-t]');
  function focus(t) {
    svg.classList.add('is-focus');
    all.forEach(function (el) { el.classList.toggle('on', el.getAttribute('data-t') === t); });
  }
  function clear() { svg.classList.remove('is-focus'); all.forEach(function (el) { el.classList.remove('on'); }); }
  svg.querySelectorAll('.hm-node').forEach(function (n) {
    var t = n.getAttribute('data-t');
    n.addEventListener('mouseenter', function () { focus(t); });
    n.addEventListener('focus', function () { focus(t); });
    n.addEventListener('mouseleave', clear);
    n.addEventListener('blur', clear);
  });
})();

/* Featured research: Abstract の開閉 */
(function () {
  document.querySelectorAll('[data-toggle-abs]').forEach(function (b) {
    b.addEventListener('click', function () {
      var el = document.getElementById(b.getAttribute('aria-controls'));
      if (!el) return;
      var open = el.hasAttribute('hidden');
      if (open) el.removeAttribute('hidden'); else el.setAttribute('hidden', '');
      b.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  });
})();
