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
