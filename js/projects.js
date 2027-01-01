(function () {
  // 1 · Chaos → order: pieces fly into place when the frame scrolls into view.
  var frame = document.getElementById('chaos');
  if (frame && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { frame.classList.add('in'); io.disconnect(); } });
    }, { threshold: 0.35 });
    io.observe(frame);
  } else if (frame) { frame.classList.add('in'); }

  // 2 · Configurator: name, city, colour.
  var studio = document.getElementById('studio');
  if (!studio) return;
  var nameIn = document.getElementById('studioName');
  var cityIn = document.getElementById('studioCity');
  var defName = studio.querySelector('[data-name]').textContent;
  var defIni = (document.querySelector('[data-initial]') || {}).textContent || 'A';
  var cityDefault = studio.querySelector('[data-cityline]');
  var cityIn = cityIn || {value:'', addEventListener:function(){}};
  var todayText = document.documentElement.lang === 'en' ? 'Today, Thursday 19 November' : 'Oggi, giovedì 19 novembre';

  function apply() {
    var n = (nameIn.value || '').trim() || defName;
    var c = (cityIn.value || '').trim();
    document.querySelectorAll('[data-name]').forEach(function (el) { el.textContent = n; });
    var ini = nameIn.value.trim() ? (n.replace(/^(studio|clinica|centro|the)\s+/i, '').charAt(0).toUpperCase() || defIni) : defIni;
    document.querySelectorAll('[data-initial]').forEach(function (el) { el.textContent = ini; });
    if (cityDefault) cityDefault.textContent = (c ? c + ' · ' : '') + todayText;
  }
  nameIn.addEventListener('input', apply); cityIn.addEventListener('input', apply); apply();

  studio.querySelectorAll('.sw').forEach(function (b) {
    b.addEventListener('click', function () {
      studio.querySelectorAll('.sw').forEach(function (x) { x.classList.remove('on'); });
      b.classList.add('on');
      studio.style.setProperty('--acc', b.getAttribute('data-color'));
    });
  });

  // 3 · The connected pair: dashboard ↔ phone.
  var pair = studio.querySelector('.pair');
  if (!pair) return;
  var hint = studio.querySelector('[data-hint]');
  var hints = (hint.getAttribute('data-hints') || '').split('|');
  var state = { step: 0, wa: false };
  var waitText = pair.querySelector('[data-visitstate]').textContent;
  var confText = pair.querySelector('.vst.ok').textContent;

  function render() {
    pair.setAttribute('data-step', state.step);
    pair.setAttribute('data-wa', state.wa ? '1' : '0');
    pair.querySelectorAll('[data-show]').forEach(function (el) {
      var keys = el.getAttribute('data-show').split(' ');
      var on = keys.some(function (k) {
        if (k === 'wa') return state.wa;
        if (k === 'nowa') return !state.wa;
        return String(state.step) === k;
      });
      el.classList.toggle('show', on);
    });
    var vs = pair.querySelector('[data-visitstate]');
    vs.textContent = state.step >= 2 ? confText : waitText;
    vs.classList.toggle('ok', state.step >= 2);
    var idx = state.step === 0 ? 0 : state.step === 1 ? 1 : (state.wa ? 3 : 2);
    hint.textContent = hints[idx] || hints[0];
  }
  pair.addEventListener('click', function (e) {
    var b = e.target.closest('[data-act]'); if (!b) return;
    var a = b.getAttribute('data-act');
    if (a === 'visit') state.step = Math.max(state.step, 1);
    if (a === 'confirm') state.step = 2;
    if (a === 'wa') state.wa = true;
    render();
  });
  render();
})();
