/* ------------------------------------------------------------------
   main.js — défilement fluide, entrées animées, compteurs, copie email
   La page est entièrement lisible sans JavaScript : tout ici est
   de l'embellissement, jamais du contenu.
------------------------------------------------------------------ */
(function () {
  'use strict';

  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* --- défilement fluide sur les ancres --- */
  document.querySelectorAll('a[href^="#"]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      var target = document.querySelector(a.getAttribute('href'));
      if (!target) return;
      e.preventDefault();
      target.scrollIntoView({
        behavior: reduce ? 'auto' : 'smooth',
        block: 'start'
      });
    });
  });

  if (reduce) return;

  /* --- rejoue les graphiques quand la section entre à l'écran --- */
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        entry.target.classList.add('is-in');
        io.unobserve(entry.target);
      });
    }, { threshold: 0.3 });

    document.querySelectorAll('[data-animate]').forEach(function (el) {
      io.observe(el);
    });
  }

  /* --- compteurs qui montent --- */
  function countUp(el) {
    var end = parseFloat(el.getAttribute('data-count'));
    var suffix = el.getAttribute('data-suffix') || '';
    var start = null;

    function step(ts) {
      if (!start) start = ts;
      var k = Math.min((ts - start) / 900, 1);
      var eased = 1 - Math.pow(1 - k, 3);
      el.textContent = Math.round(end * eased) + suffix;
      if (k < 1) requestAnimationFrame(step);
    }

    el.textContent = '0' + suffix;
    requestAnimationFrame(step);
  }

  var counters = document.querySelectorAll('[data-count]');
  if ('IntersectionObserver' in window) {
    var ioCount = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        countUp(entry.target);
        ioCount.unobserve(entry.target);
      });
    }, { threshold: 0.6 });
    counters.forEach(function (el) { ioCount.observe(el); });
  } else {
    counters.forEach(countUp);
  }

  /* --- copier l'adresse email --- */
  var btn = document.getElementById('copy');
  if (!btn) return;

  btn.addEventListener('click', function () {
    var node = document.getElementById('mail');
    var text = node.textContent.trim();

    function flash(message) {
      btn.textContent = message;
      setTimeout(function () { btn.textContent = 'Copier'; }, 1600);
    }

    function selectInstead() {
      var range = document.createRange();
      range.selectNodeContents(node);
      var sel = window.getSelection();
      sel.removeAllRanges();
      sel.addRange(range);
      flash('Sélectionné');
    }

    try {
      navigator.clipboard.writeText(text).then(function () {
        flash('Copié');
      }, selectInstead);
    } catch (err) {
      selectInstead();
    }
  });
})();
