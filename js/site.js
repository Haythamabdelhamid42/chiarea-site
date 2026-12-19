(function () {
  var nav = document.querySelector('.nav');
  var burger = document.querySelector('.burger');
  var links = document.querySelector('.nav-links');
  if (burger && links) {
    burger.addEventListener('click', function () {
      var open = links.classList.toggle('open');
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    links.querySelectorAll('a').forEach(function (a) {
      a.addEventListener('click', function () { links.classList.remove('open'); burger.setAttribute('aria-expanded', 'false'); });
    });
  }
  var onScroll = function () { if (nav) nav.classList.toggle('scrolled', window.scrollY > 8); };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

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
