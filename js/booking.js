(function () {
  var el = document.getElementById('bk-i18n');
  if (!el) return;
  var T; try { T = JSON.parse(el.textContent); } catch (e) { return; }
  var SLOTS = ['09:30', '10:30', '11:30', '15:00', '16:30', '18:00'];
  var CAL = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15.5" rx="3"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg>';

  var day0 = new Date(); day0.setHours(0, 0, 0, 0);
  var first = new Date(day0); first.setDate(first.getDate() + 1);
  var last = new Date(day0); last.setDate(last.getDate() + 60);
  var wd = function (d) { return (d.getDay() + 6) % 7; };            // 0 = lunedì
  var open = function (d) { return d >= first && d <= last && wd(d) < 5; };
  while (!open(first)) first.setDate(first.getDate() + 1);
  var key = function (d) { return d.getFullYear() + '-' + (d.getMonth() + 1) + '-' + d.getDate(); };
  var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  var long = function (d) {
    var m = T.months[d.getMonth()];
    return T.days[wd(d)] + ' ' + d.getDate() + ' ' + (T.lower ? m.toLowerCase() : m);
  };
  var nextDays = function (n) {
    var out = [], d = new Date(first);
    while (out.length < n && d <= last) { if (open(d)) out.push(new Date(d)); d.setDate(d.getDate() + 1); }
    return out;
  };

  // ---- il calendario completo -------------------------------------------------
  function Booking(root, preset) {
    var st = { date: (preset && preset.date) || new Date(first), time: (preset && preset.time) || null };
    st.month = new Date(st.date.getFullYear(), st.date.getMonth(), 1);
    root.classList.add('bk');
    root.innerHTML =
      '<div class="bk-col"><p class="bk-k"><i>1</i>' + esc(T.s1) + '</p><div class="bk-cal"><div class="bk-cal-top"><b data-m></b><span><button type="button" data-nav="-1" aria-label="' + esc(T.prev) + '">‹</button><button type="button" data-nav="1" aria-label="' + esc(T.next) + '">›</button></span></div><div class="bk-grid" data-grid></div></div></div>' +
      '<div class="bk-col"><p class="bk-k"><i>2</i>' + esc(T.s2) + '</p><p class="bk-day" data-day></p><div class="bk-slots" data-slots></div><p class="bk-alt">' + esc(T.noslot) + '</p></div>' +
      '<div class="bk-col bk-form"><p class="bk-k"><i>3</i>' + esc(T.s3) + '</p><div class="bk-sum" data-sum></div>' +
      '<label>' + esc(T.name) + '<input type="text" data-f="name" autocomplete="name" placeholder="' + esc(T.name_ph) + '"></label>' +
      '<label>' + esc(T.contact) + '<input type="text" data-f="contact" placeholder="' + esc(T.contact_ph) + '"></label>' +
      '<label>' + esc(T.about) + '<textarea data-f="about" rows="2" placeholder="' + esc(T.about_ph) + '"></textarea></label>' +
      '<button type="button" class="bk-go" data-go>' + esc(T.submit) + '</button><p class="bk-note">' + esc(T.note) + ' <a href="#" data-mail>' + esc(T.mail) + ' →</a></p></div>';
    var q = function (s) { return root.querySelector(s); };
    var draw = function () {
      var y = st.month.getFullYear(), m = st.month.getMonth();
      q('[data-m]').textContent = T.months[m] + ' ' + y;
      var h = T.wd.map(function (w) { return '<span class="h">' + w + '</span>'; }).join('');
      var lead = wd(new Date(y, m, 1)), n = new Date(y, m + 1, 0).getDate();
      for (var i = 0; i < lead; i++) h += '<span></span>';
      for (var d = 1; d <= n; d++) {
        var dt = new Date(y, m, d), ok = open(dt), on = key(dt) === key(st.date);
        h += '<button type="button" data-d="' + d + '"' + (ok ? '' : ' disabled') + (on ? ' class="on" aria-pressed="true"' : '') + '>' + d + '</button>';
      }
      q('[data-grid]').innerHTML = h;
      q('[data-nav="-1"]').disabled = new Date(y, m, 1) <= new Date(first.getFullYear(), first.getMonth(), 1);
      q('[data-nav="1"]').disabled = new Date(y, m + 1, 1) > last;
      q('[data-day]').textContent = long(st.date) + ' · ' + T.tz;
      q('[data-slots]').innerHTML = SLOTS.map(function (t) { return '<button type="button" data-t="' + t + '"' + (t === st.time ? ' class="on" aria-pressed="true"' : '') + '>' + t + '</button>'; }).join('');
      q('[data-sum]').innerHTML = st.time
        ? '<div class="d"><span>' + T.wd3[wd(st.date)] + '</span><b>' + st.date.getDate() + '</b></div><div><b>' + esc(long(st.date)) + ' · ' + st.time + '</b><span>' + esc(T.dur) + '</span></div>'
        : '<div class="d off">' + CAL + '</div><div><b>' + esc(T.pick) + '</b><span>' + esc(T.dur) + '</span></div>';
      q('[data-go]').disabled = !st.time;
    };
    var text = function () {
      var v = function (k) { return (q('[data-f="' + k + '"]').value || '').trim(); };
      var lines = [T.msg, '', T.when + ': ' + long(st.date) + ' · ' + st.time + ' (' + T.tz + ')', T.name + ': ' + v('name'), T.contact + ': ' + v('contact')];
      if (v('about')) lines.push(T.about + ': ' + v('about'));
      return lines.join('\n');
    };
    var valid = function () {
      var bad = null;
      ['name', 'contact'].forEach(function (k) {
        var f = q('[data-f="' + k + '"]'), miss = !(f.value || '').trim();
        f.classList.toggle('err', miss);
        if (miss && !bad) bad = f;
      });
      if (bad) bad.focus();
      return !bad && !!st.time;
    };
    root.addEventListener('click', function (e) {
      var b = e.target.closest('button, a'); if (!b || !root.contains(b)) return;
      if (b.hasAttribute('data-nav')) { st.month = new Date(st.month.getFullYear(), st.month.getMonth() + (+b.getAttribute('data-nav')), 1); draw(); }
      else if (b.hasAttribute('data-d')) { st.date = new Date(st.month.getFullYear(), st.month.getMonth(), +b.getAttribute('data-d')); draw(); }
      else if (b.hasAttribute('data-t')) { st.time = b.getAttribute('data-t'); draw(); }
      else if (b.hasAttribute('data-go')) { if (valid()) window.open('https://wa.me/' + T.wa + '?text=' + encodeURIComponent(text()), '_blank', 'noopener'); }
      else if (b.hasAttribute('data-mail')) {
        e.preventDefault();
        if (!st.time) { q('[data-slots] button').focus(); return; }
        if (valid()) window.location.href = 'mailto:' + T.email + '?subject=' + encodeURIComponent(T.subject + ' · ' + long(st.date) + ' ' + st.time) + '&body=' + encodeURIComponent(text());
      }
    });
    root.addEventListener('input', function (e) { if (e.target.classList) e.target.classList.remove('err'); });
    draw();
    return { set: function (p) { if (p.date) { st.date = p.date; st.month = new Date(p.date.getFullYear(), p.date.getMonth(), 1); } if (p.time) st.time = p.time; draw(); } };
  }

  var inline = document.querySelector('[data-booking]');
  var inlineApi = inline ? Booking(inline) : null;

  // ---- finestra sopra la pagina ----------------------------------------------
  var modal = null, modalApi = null, lastFocus = null;
  var closeModal = function () {
    if (!modal) return;
    modal.classList.remove('open'); document.documentElement.classList.remove('bk-lock');
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  };
  var openModal = function (preset) {
    closePop();
    if (inline) {                                   // nella pagina Contatti il calendario è già lì
      if (preset) inlineApi.set(preset);
      inline.scrollIntoView({ behavior: 'smooth', block: 'center' });
      return;
    }
    if (!modal) {
      modal = document.createElement('div');
      modal.className = 'bk-modal'; modal.setAttribute('role', 'dialog'); modal.setAttribute('aria-modal', 'true'); modal.setAttribute('aria-label', T.title);
      modal.innerHTML = '<div class="bk-modal-in"><div class="bk-modal-top"><b>' + esc(T.title) + '</b><button type="button" class="bk-x" aria-label="' + esc(T.close) + '">×</button></div><div data-here></div></div>';
      document.body.appendChild(modal);
      modalApi = Booking(modal.querySelector('[data-here]'));
      modal.addEventListener('click', function (e) { if (e.target === modal || e.target.closest('.bk-x')) closeModal(); });
    }
    if (preset) modalApi.set(preset);
    lastFocus = document.activeElement;
    document.documentElement.classList.remove('nv-lock');
    var nav = document.querySelector('.nv'); if (nav) nav.classList.remove('open');
    modal.classList.add('open'); document.documentElement.classList.add('bk-lock');
    modal.querySelector('.bk-x').focus();
  };

  // ---- il riquadro del menu ---------------------------------------------------
  var pop = null, popSt = null;
  function closePop() { if (pop) pop.classList.remove('open'); }
  var drawPop = function () {
    var days = nextDays(5);
    pop.innerHTML = '<div class="bk-pop-top"><b>' + esc(T.cta) + '</b><span>' + esc(T.min) + '</span></div>' +
      '<div class="bk-pop-days">' + days.map(function (d, i) { return '<button type="button" data-i="' + i + '"' + (key(d) === key(popSt.date) ? ' class="on"' : '') + '><span>' + T.wd3[wd(d)] + '</span><b>' + d.getDate() + '</b></button>'; }).join('') + '</div>' +
      '<div class="bk-slots c3">' + SLOTS.map(function (t) { return '<button type="button" data-t="' + t + '"' + (t === popSt.time ? ' class="on"' : '') + '>' + t + '</button>'; }).join('') + '</div>' +
      '<button type="button" class="bk-go" data-cont' + (popSt.time ? '' : ' disabled') + '>' + (popSt.time ? esc(T.cont + ' ' + T.wd3[wd(popSt.date)].toLowerCase() + ' ' + popSt.date.getDate() + ' · ' + popSt.time) + ' →' : esc(T.pick)) + '</button>' +
      '<button type="button" class="bk-more" data-more>' + esc(T.more) + '</button>';
    pop._days = days;
  };
  var openPop = function (btn) {
    var pill = btn.closest('.nv-pill');
    if (!pop) {
      pop = document.createElement('div'); pop.className = 'bk-pop';
      pill.appendChild(pop);
      popSt = { date: new Date(first), time: null };
      pop.addEventListener('click', function (e) {
        var b = e.target.closest('button'); if (!b) return;
        if (b.hasAttribute('data-i')) { popSt.date = pop._days[+b.getAttribute('data-i')]; drawPop(); }
        else if (b.hasAttribute('data-t')) { popSt.time = b.getAttribute('data-t'); drawPop(); }
        else if (b.hasAttribute('data-cont')) openModal({ date: popSt.date, time: popSt.time });
        else if (b.hasAttribute('data-more')) openModal({ date: popSt.date });
      });
    }
    drawPop();
    pop.classList.toggle('open');
  };

  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-book]');
    if (b) {
      e.preventDefault();
      if (b.getAttribute('data-book') === 'pop' && window.innerWidth > 999 && !inline) openPop(b); else openModal();
      return;
    }
    var path = e.composedPath ? e.composedPath() : [];
    if (pop && pop.classList.contains('open') && path.indexOf(pop) < 0) closePop();
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { closePop(); closeModal(); } });

  // ---- telefono: barra fissa in basso ----------------------------------------
  if (!inline) {
    var bar = document.createElement('a');
    bar.className = 'bk-bar'; bar.href = (document.querySelector('.nv-cta') || {}).href || '#'; bar.setAttribute('data-book', '');
    bar.innerHTML = CAL + esc(T.cta);
    document.body.appendChild(bar);
    var shown = false;
    var tick = function () {
      var y = window.scrollY, nearEnd = y + window.innerHeight > document.documentElement.scrollHeight - 260;
      var on = y > 420 && !nearEnd;
      if (on !== shown) { shown = on; bar.classList.toggle('on', on); }
    };
    window.addEventListener('scroll', tick, { passive: true }); tick();
  }
})();
