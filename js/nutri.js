(function () {
  document.documentElement.classList.add('js');
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)');

  // ---- Il giro di una visita
  var sec = document.querySelector('.nx-loop-sec');
  if (sec) {
    var track = sec.querySelector('.nx-track');
    var ring = sec.querySelector('.nx-ring');
    var arc = sec.querySelector('.nx-arc');
    var C = parseFloat(ring.getAttribute('data-c'));
    var nodes = [].slice.call(sec.querySelectorAll('.nx-node'));
    var groups = ['.nx-copy', '.nx-scene', '.nx-center', '.nx-label'].map(function (q) { return [].slice.call(sec.querySelectorAll(q)); });
    var n = nodes.length, cur = -1;
    var sticky = window.matchMedia('(min-width: 1000px) and (min-height: 860px)');
    var set = function (i) {
      if (i === cur) return;
      cur = i;
      groups.forEach(function (g) { g.forEach(function (el, k) { el.classList.toggle('on', k === i); }); });
      nodes.forEach(function (b, k) {
        b.classList.toggle('on', k === i);
        b.classList.toggle('done', k < i);
        b.setAttribute('aria-current', k === i ? 'step' : 'false');
      });
      arc.setAttribute('stroke-dasharray', (C * i / n).toFixed(1) + ' ' + C.toFixed(1));
    };
    var go = function (i) {
      i = (i + n) % n;
      if (sticky.matches && track) {
        var top = track.getBoundingClientRect().top + window.pageYOffset;
        var span = track.offsetHeight - window.innerHeight;
        window.scrollTo({ top: top + span * (i + 0.5) / n, behavior: reduce.matches ? 'auto' : 'smooth' });
      }
      set(i);
    };
    nodes.forEach(function (b, k) { b.addEventListener('click', function () { go(k); }); });
    sec.querySelectorAll('[data-go]').forEach(function (b) {
      b.addEventListener('click', function () { go(parseInt(b.getAttribute('data-go'), 10)); });
    });
    var onScroll = function () {
      if (!sticky.matches || !track) return;
      var r = track.getBoundingClientRect();
      var span = track.offsetHeight - window.innerHeight;
      if (span <= 0) return;
      var p = Math.min(Math.max(-r.top / span, 0), 0.9999);
      set(Math.floor(p * n));
    };
    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', onScroll);
    set(0);
    onScroll();
  }

  // ---- Provalo qui
  document.querySelectorAll('[data-tabs]').forEach(function (panel) {
    var img = panel.querySelector('[data-img]');
    var title = panel.querySelector('[data-title]');
    var desc = panel.querySelector('[data-desc]');
    var num = panel.querySelector('[data-n]');
    var tabs = [].slice.call(panel.querySelectorAll('.fx-tab'));
    tabs.forEach(function (tab, k) {
      var pre = new Image(); pre.src = tab.getAttribute('data-src');
      tab.addEventListener('click', function () {
        tabs.forEach(function (t2) { t2.classList.remove('on'); t2.setAttribute('aria-pressed', 'false'); });
        tab.classList.add('on'); tab.setAttribute('aria-pressed', 'true');
        img.classList.add('swap');
        setTimeout(function () {
          img.src = tab.getAttribute('data-src');
          img.alt = tab.getAttribute('data-alt');
          img.classList.remove('swap');
        }, reduce.matches ? 0 : 150);
        title.textContent = tab.getAttribute('data-title');
        desc.textContent = tab.getAttribute('data-desc');
        num.textContent = String(k + 1);
      });
    });
  });
})();
