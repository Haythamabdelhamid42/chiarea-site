(function () {
  // 1 · Il giro: la scheda al centro dello schermo accende la sua vista nel palco.
  document.querySelectorAll('[data-scrolly]').forEach(function (root) {
    var steps = [].slice.call(root.querySelectorAll('.pp-step'));
    var views = [].slice.call(root.querySelectorAll('.pp-view'));
    var dots = [].slice.call(root.querySelectorAll('.pp-dots i'));
    var cur = 0;
    var set = function (i) {
      if (i === cur) return;
      cur = i;
      steps.forEach(function (el, k) { el.classList.toggle('on', k === i); });
      views.forEach(function (el, k) { el.classList.toggle('on', k === i); });
      dots.forEach(function (el, k) { el.classList.toggle('on', k === i); });
    };
    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (es) {
        es.forEach(function (e) { if (e.isIntersecting) set(+e.target.getAttribute('data-i')); });
      }, { rootMargin: '-48% 0px -48% 0px', threshold: 0 });
      steps.forEach(function (el) { io.observe(el); });
    }
    steps.forEach(function (el) {
      el.addEventListener('click', function () {
        if (window.innerWidth < 1000) return;
        var r = el.getBoundingClientRect();
        window.scrollTo({ top: window.scrollY + r.top + r.height / 2 - window.innerHeight / 2, behavior: 'smooth' });
      });
    });
  });

  // 2 · Provalo qui: le schede cambiano schermata e didascalia.
  document.querySelectorAll('[data-tabs]').forEach(function (panel) {
    var img = panel.querySelector('[data-img]');
    var title = panel.querySelector('[data-title]');
    var desc = panel.querySelector('[data-desc]');
    var tabs = [].slice.call(panel.querySelectorAll('.pp-tab'));
    tabs.forEach(function (b) {
      new Image().src = b.getAttribute('data-src');
      b.addEventListener('click', function () {
        if (b.classList.contains('on')) return;
        tabs.forEach(function (x) { x.classList.remove('on'); x.setAttribute('aria-pressed', 'false'); });
        b.classList.add('on'); b.setAttribute('aria-pressed', 'true');
        if (title) title.textContent = b.getAttribute('data-title');
        if (desc) desc.textContent = b.getAttribute('data-desc');
        if (!img) return;
        img.classList.add('fade');
        setTimeout(function () {
          img.removeAttribute('width'); img.removeAttribute('height');
          img.src = b.getAttribute('data-src'); img.alt = b.getAttribute('data-alt');
          var done = function () { img.classList.remove('fade'); };
          if (img.complete) done(); else { img.onload = done; img.onerror = done; }
        }, 160);
      });
    });
  });
})();
