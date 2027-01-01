(function () {
  var nav = document.querySelector('.nv');
  if (nav) {
    var root = document.documentElement;
    var burger = nav.querySelector('.nv-burger');
    var setOpen = function (open) {
      nav.classList.toggle('open', open);
      root.classList.toggle('nv-lock', open);
      if (burger) burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    };
    if (burger) burger.addEventListener('click', function () { setOpen(!nav.classList.contains('open')); });
    nav.querySelectorAll('.nv-sheet a').forEach(function (a) { a.addEventListener('click', function () { setOpen(false); }); });

    var drop = nav.querySelector('.nv-drop');
    var chev = nav.querySelector('.nv-chev');
    var setDrop = function (open) {
      if (!drop) return;
      drop.classList.toggle('open', open);
      if (chev) chev.setAttribute('aria-expanded', open ? 'true' : 'false');
    };
    if (chev) chev.addEventListener('click', function (e) { e.stopPropagation(); setDrop(!drop.classList.contains('open')); });
    document.addEventListener('click', function (e) { if (drop && !drop.contains(e.target)) setDrop(false); });
    document.addEventListener('keydown', function (e) {
      if (e.key !== 'Escape') return;
      setDrop(false); setOpen(false);
      if (document.activeElement && nav.contains(document.activeElement)) document.activeElement.blur();
    });
    window.addEventListener('resize', function () { if (window.innerWidth > 999) setOpen(false); });

    // La barra diventa scura quando sotto c'è una sezione scura.
    var isDark = function (el) {
      while (el && el !== document.documentElement) {
        var c = getComputedStyle(el).backgroundColor;
        var m = c && c.match(/rgba?\(([^)]+)\)/);
        if (m) {
          var p = m[1].split(',').map(parseFloat);
          if (p.length < 4 || p[3] > 0.5) return (0.2126 * p[0] + 0.7152 * p[1] + 0.0722 * p[2]) < 90;
        }
        el = el.parentElement;
      }
      return false;
    };
    var ticking = false;
    var update = function () {
      ticking = false;
      var els = document.elementsFromPoint(window.innerWidth / 2, 48);
      for (var i = 0; i < els.length; i++) {
        if (!nav.contains(els[i])) { nav.classList.toggle('dark', isDark(els[i])); break; }
      }
    };
    var onScroll = function () { if (!ticking) { ticking = true; requestAnimationFrame(update); } };
    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', onScroll);
    update();
  }

  // Contact form: no backend yet — opens WhatsApp with the message prefilled.
  var form = document.querySelector('form[data-wa]');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var f = new FormData(form);
      var lines = [];
      form.querySelectorAll('[name]').forEach(function (el) {
        var v = (f.get(el.name) || '').toString().trim();
        if (v) lines.push(el.getAttribute('data-label') + ': ' + v);
      });
      var text = (form.getAttribute('data-intro') || '') + '\n' + lines.join('\n');
      window.open('https://wa.me/' + form.getAttribute('data-wa') + '?text=' + encodeURIComponent(text), '_blank', 'noopener');
    });
  }
})();
