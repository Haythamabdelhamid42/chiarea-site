(function () {
  document.documentElement.classList.add('js');
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)');

  // ---- Una giornata al club
  var day = document.querySelector('.fx-day');
  if (day) {
    var track = day.querySelector('.fx-day-track');
    var chips = [].slice.call(day.querySelectorAll('.fx-chip'));
    var steps = [].slice.call(day.querySelectorAll('.fx-step'));
    var n = steps.length, cur = 0;
    var sticky = window.matchMedia('(min-width: 1000px) and (min-height: 800px)');
    var set = function (i) {
      if (i === cur) return;
      cur = i;
      steps.forEach(function (s, k) { s.classList.toggle('on', k === i); });
      chips.forEach(function (c, k) {
        c.classList.toggle('on', k === i);
        c.classList.toggle('done', k < i);
        c.setAttribute('aria-current', k === i ? 'step' : 'false');
      });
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
    chips.forEach(function (c, k) { c.addEventListener('click', function () { go(k); }); });
    day.querySelectorAll('[data-go]').forEach(function (b) {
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
    chips.forEach(function (c, k) { c.setAttribute('aria-current', k === 0 ? 'step' : 'false'); });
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
      // warm the cache so switching is instant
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
