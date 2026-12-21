// Arundel draft site: header, mobile menu, motion, age check.
(function () {
  var doc = document.documentElement;
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---- Sticky header: solid after ~40px of scroll
  var header = document.querySelector('.site-header');
  var hasHero = document.body.classList.contains('has-hero');
  if (header) {
    if (!hasHero) header.classList.add('solid');
    var ticking = false;
    var upd = function () {
      header.classList.toggle('scrolled', window.scrollY > 40);
      ticking = false;
    };
    window.addEventListener('scroll', function () {
      if (!ticking) { ticking = true; requestAnimationFrame(upd); }
    }, { passive: true });
    upd();
  }

  // ---- Mobile menu
  var btn = document.querySelector('.nav-toggle');
  var nav = document.getElementById('nav');
  function setMenu(open, refocus) {
    nav.classList.toggle('open', open);
    document.body.classList.toggle('menu-open', open);
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    btn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    if (open) { var a = nav.querySelector('a'); if (a) setTimeout(function () { a.focus(); }, 60); }
    else if (refocus) btn.focus();
  }
  if (btn && nav) {
    btn.addEventListener('click', function () { setMenu(!nav.classList.contains('open')); });
    nav.addEventListener('click', function (e) {
      if (e.target.closest('a')) setMenu(false);
    });
    document.addEventListener('keydown', function (e) {
      if (!nav.classList.contains('open')) return;
      if (e.key === 'Escape') { setMenu(false, true); return; }
      if (e.key === 'Tab') {
        var f = [btn].concat([].slice.call(nav.querySelectorAll('a')));
        var i = f.indexOf(document.activeElement);
        if (e.shiftKey && i <= 0) { f[f.length - 1].focus(); e.preventDefault(); }
        else if (!e.shiftKey && i === f.length - 1) { f[0].focus(); e.preventDefault(); }
      }
    });
    window.addEventListener('resize', function () {
      if (window.innerWidth > 1020 && nav.classList.contains('open')) setMenu(false);
    });
  }

  // ---- Scroll reveal
  if (!reduce && 'IntersectionObserver' in window) {
    var sel = '.section .center, .section .split > *, .card, .tier, .perk, .special, .step, .sched, .cta, .helper, .offer, .ev, .own-photo, .section .slot, .bottles figure, figure.then, .map, details';
    var els = [].slice.call(document.querySelectorAll(sel)).filter(function (el) {
      if (el.closest('.hero2, .hero, .age-gate, .site-header')) return false;
      if (el.classList.contains('slot') && el.closest('.card, .split > *')) return false;
      return true;
    });
    var io = new IntersectionObserver(function (ents) {
      ents.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
    els.forEach(function (el) {
      var sibs = [].slice.call(el.parentNode.children).filter(function (c) { return c.matches(sel); });
      var i = Math.max(0, sibs.indexOf(el));
      el.classList.add('rv');
      if (el.classList.contains('ev')) el.classList.add('rv-l');
      el.style.transitionDelay = Math.min(i, 6) * 80 + 'ms';
      io.observe(el);
    });
    // safety: never leave content hidden
    setTimeout(function () {
      document.querySelectorAll('.rv:not(.in)').forEach(function (el) {
        var r = el.getBoundingClientRect();
        if (r.top < window.innerHeight) el.classList.add('in');
      });
    }, 1500);
  }

  // ---- Page fade between internal pages
  if (!reduce) {
    window.addEventListener('pageshow', function () { doc.classList.remove('leaving'); });
    document.addEventListener('click', function (e) {
      if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      var a = e.target.closest && e.target.closest('a[href]');
      if (!a || (a.target && a.target !== '_self') || a.hasAttribute('download')) return;
      var h = a.getAttribute('href');
      if (!h || h.charAt(0) === '#' || /^(mailto:|tel:|sms:|javascript:)/i.test(h)) return;
      if (a.origin !== location.origin || a.pathname === location.pathname) return;
      e.preventDefault();
      doc.classList.add('leaving');
      setTimeout(function () { location.href = a.href; }, 180);
    });
  }

  // ---- Age check. The live site uses ageverify.com today; this is a simple
  // stand-in so the board can see how it looks. It remembers "yes" for 30 days.
  var gate = document.getElementById('age-gate');
  if (!gate) return;
  var KEY = 'arundel-age-ok';
  var ok = false;
  try { ok = Number(localStorage.getItem(KEY) || 0) > Date.now(); } catch (e) {}
  if (!ok) { gate.hidden = false; document.body.style.overflow = 'hidden'; }
  gate.querySelector('[data-age="yes"]').addEventListener('click', function () {
    try { localStorage.setItem(KEY, String(Date.now() + 30 * 864e5)); } catch (e) {}
    gate.hidden = true; document.body.style.overflow = '';
  });
  gate.querySelector('[data-age="no"]').addEventListener('click', function () {
    gate.querySelector('.no').style.display = 'block';
  });
})();

// ---- Wine page: "Find Arundel wine near me" store finder
(function () {
  var root = document.getElementById('finder');
  if (!root) return;
  var stores = [];
  try { stores = JSON.parse(root.getAttribute('data-stores') || '[]'); } catch (e) {}
  var go = document.getElementById('finder-go'), msg = document.getElementById('finder-msg');
  var q = document.getElementById('finder-q'), list = document.getElementById('finder-list');
  var more = document.getElementById('finder-more');
  var allList = document.getElementById('finder-all-list');
  var here = null, showAll = false, NEAR = 10;

  function town(a) { var p = a.split(','); return p.length > 1 ? p[p.length - 2].trim() : a; }
  stores.forEach(function (s) { s.t = town(s.a); s.k = (s.n + ' ' + s.a).toLowerCase(); });

  function miles(a, b, c, d) {
    var R = 3958.8, r = Math.PI / 180, dLa = (c - a) * r, dLn = (d - b) * r;
    var h = Math.sin(dLa / 2) * Math.sin(dLa / 2) + Math.cos(a * r) * Math.cos(c * r) * Math.sin(dLn / 2) * Math.sin(dLn / 2);
    return 2 * R * Math.asin(Math.sqrt(h));
  }
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]; }); }
  function row(s) {
    var d = (here && s.d != null) ? '<span class="fd">' + (s.d < 10 ? s.d.toFixed(1) : Math.round(s.d)) + ' mi</span>' : '';
    var url = 'https://www.google.com/maps/dir/?api=1&destination=' + encodeURIComponent(s.n + ', ' + s.a);
    return '<div class="finder-row"><div class="fi"><h4>' + esc(s.n) + '</h4><p class="fa">' + esc(s.a) + '</p></div>' + d +
      '<a class="fl" href="' + url + '" target="_blank" rel="noopener" aria-label="Directions to ' + esc(s.n) + '">Directions</a></div>';
  }
  function say(t, err) { msg.textContent = t || ''; msg.className = 'finder-msg' + (err ? ' err' : ''); }

  function render() {
    var term = q.value.trim().toLowerCase(), rows = stores.slice(), html = '';
    if (!term && !here) { list.innerHTML = ''; more.hidden = true; return; }
    if (term) rows = rows.filter(function (s) { return s.k.indexOf(term) > -1; });
    if (!rows.length) { list.innerHTML = '<p class="finder-empty">No stores match that. Try a nearby town, or clear the box.</p>'; more.hidden = true; return; }
    if (here && !term) {
      rows.sort(function (a, b) { return (a.d == null) - (b.d == null) || a.d - b.d; });
      var shown = showAll ? rows : rows.slice(0, NEAR);
      html = shown.map(row).join('');
      more.hidden = rows.length <= NEAR;
      more.textContent = showAll ? 'Show nearest 10' : 'Show all ' + rows.length + ' stores';
    } else if (here) {
      rows.sort(function (a, b) { return (a.d == null) - (b.d == null) || a.d - b.d; });
      html = rows.map(row).join(''); more.hidden = true;
    } else {
      list.innerHTML = ''; more.hidden = true; return;
    }
    list.innerHTML = html;
  }

  function located(lat, lng) {
    here = { lat: lat, lng: lng };
    stores.forEach(function (s) { s.d = (s.la == null || s.ln == null) ? null : miles(lat, lng, s.la, s.ln); });
    showAll = false;
    var near = stores.filter(function (s) { return s.d != null; }).sort(function (a, b) { return a.d - b.d; })[0];
    say(near ? 'Closest to you: ' + near.n + ', about ' + (near.d < 10 ? near.d.toFixed(1) : Math.round(near.d)) + ' miles away.' : 'Here are our stores.');
    render();
    list.scrollIntoView({ behavior: window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'nearest' });
  }

  go.addEventListener('click', function () {
    if (!('geolocation' in navigator)) { say('Your browser cannot share its location. Search by town or ZIP below instead.', true); return; }
    go.disabled = true; say('Finding you...');
    navigator.geolocation.getCurrentPosition(function (p) {
      go.disabled = false; located(p.coords.latitude, p.coords.longitude);
    }, function (err) {
      go.disabled = false; here = null; stores.forEach(function (s) { s.d = null; });
      if (err && err.code === 1) say('No problem. Location is off, so search by town or ZIP below, or browse the full list.', true);
      else if (err && err.code === 3) say('That took too long. Try again, or search by town or ZIP below.', true);
      else say('We could not find your location. Search by town or ZIP below instead.', true);
      render();
    }, { enableHighAccuracy: false, timeout: 12000, maximumAge: 300000 });
  });
  more.addEventListener('click', function () { showAll = !showAll; render(); });
  q.addEventListener('input', render);
  (function () {
    var by = {}, h = '';
    stores.forEach(function (s) { (by[s.t] = by[s.t] || []).push(s); });
    Object.keys(by).sort().forEach(function (t) { h += '<h3 class="finder-town">' + esc(t) + '</h3>' + by[t].map(row).join(''); });
    if (allList) allList.innerHTML = h;
  })();
  render();
})();

// ---- Wine page: shop filters, size switch, "More about this wine"
(function () {
  var grid = document.getElementById('wine-grid'), bar = document.getElementById('wc-filters');
  if (!grid) return;
  var cards = [].slice.call(grid.querySelectorAll('.wine-card')), st = document.getElementById('wc-status');
  var chips = bar ? [].slice.call(bar.querySelectorAll('.wc-chip')) : [];
  if (bar) bar.hidden = false;
  [].forEach.call(grid.querySelectorAll('.wc-sizes'), function (g) { g.hidden = false; });
  [].forEach.call(grid.querySelectorAll('.wc-morebtn'), function (b) { b.hidden = false; });

  chips.forEach(function (c) {
    c.addEventListener('click', function () {
      var f = c.getAttribute('data-filter'), n = 0;
      chips.forEach(function (x) { x.setAttribute('aria-pressed', x === c ? 'true' : 'false'); });
      cards.forEach(function (card) {
        var show = f === 'all' || card.getAttribute('data-group') === f;
        if (show) n++;
        clearTimeout(card._t);
        if (show) {
          if (card.hidden) { card.classList.add('is-fading'); card.hidden = false; void card.offsetWidth; }
          card.classList.remove('is-fading');
        } else if (!card.hidden) {
          card.classList.add('is-fading');
          card._t = setTimeout(function () { card.hidden = true; }, 180);
        }
      });
      if (st) st.textContent = 'Showing ' + n + (n === 1 ? ' wine' : ' wines') + (f === 'all' ? '.' : ' in ' + c.textContent + '.');
    });
  });

  [].forEach.call(grid.querySelectorAll('.wc-sizes'), function (g) {
    var card = g.closest('.wine-card');
    [].forEach.call(g.querySelectorAll('.wc-sz'), function (b) {
      b.addEventListener('click', function () {
        var id = b.getAttribute('data-vid');
        [].forEach.call(g.querySelectorAll('.wc-sz'), function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
        [].forEach.call(card.querySelectorAll('.wc-variant'), function (v) { v.classList.toggle('is-off', v.getAttribute('data-vid') !== id); });
      });
    });
  });

  [].forEach.call(grid.querySelectorAll('.wc-morebtn'), function (b) {
    var d = b.parentNode.querySelector('.wc-desc');
    b.addEventListener('click', function () {
      var open = d.classList.toggle('open');
      b.setAttribute('aria-expanded', open ? 'true' : 'false');
      b.textContent = open ? 'Show less' : 'More about this wine';
    });
  });
})();
