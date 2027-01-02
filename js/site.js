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
        if (!nav.contains(els[i])) { nav.classList.toggle('dark', isDark(els[i].closest('section, footer') || els[i])); break; }
      }
    };
    var onScroll = function () { if (!ticking) { ticking = true; requestAnimationFrame(update); } };
    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', onScroll);
    update();
  }

  // Entrata allo scroll: gli elementi con [data-rv] salgono quando entrano nello schermo.
  var rv = [].slice.call(document.querySelectorAll('[data-rv]'));
  if (rv.length) {
    if ('IntersectionObserver' in window) {
      var rio = new IntersectionObserver(function (es) {
        es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); rio.unobserve(e.target); } });
      }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
      rv.forEach(function (el) { rio.observe(el); });
    } else { rv.forEach(function (el) { el.classList.add('in'); }); }
  }

  // Parallasse leggera delle schermate nel palco dell'hero.
  var px = document.querySelector('[data-parallax]');
  if (px && !(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches)) {
    var pt = false;
    var pu = function () {
      pt = false;
      var r = px.getBoundingClientRect();
      var v = Math.max(0, Math.min(1, (window.innerHeight - r.top) / (window.innerHeight + r.height)));
      px.style.setProperty('--sy', (v - 0.35).toFixed(3));
    };
    window.addEventListener('scroll', function () { if (!pt) { pt = true; requestAnimationFrame(pu); } }, { passive: true });
    pu();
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

  // Portfolio: filtri per tipo di lavoro.
  var pfb = [].slice.call(document.querySelectorAll('[data-pf]'));
  pfb.forEach(function (b) {
    b.addEventListener('click', function () {
      var f = b.getAttribute('data-pf');
      pfb.forEach(function (o) { var on = o === b; o.classList.toggle('on', on); o.setAttribute('aria-pressed', on ? 'true' : 'false'); });
      [].slice.call(document.querySelectorAll('.pf-card')).forEach(function (c) {
        var show = f === 'all' || c.getAttribute('data-cat') === f;
        c.hidden = !show; if (show) c.classList.add('in');
      });
    });
  });
})();
