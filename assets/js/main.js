/* ------------------------------------------------------------------
   main.js — compteurs animés et copie de l'adresse email

   La page est entièrement lisible sans JavaScript : tout ce fichier
   relève de l'agrément, jamais du contenu.
------------------------------------------------------------------ */
(function () {
  'use strict';

  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ========== les chiffres qui montent à l'entrée à l'écran ========== */
  function countUp(el) {
    var end = parseFloat(el.getAttribute('data-count'));
    var suffix = el.getAttribute('data-suffix') || '';
    var start = null;

    function tick(ts) {
      if (!start) start = ts;
      var k = Math.min((ts - start) / 900, 1);
      var eased = 1 - Math.pow(1 - k, 3);
      el.textContent = Math.round(end * eased) + suffix;
      if (k < 1) requestAnimationFrame(tick);
    }

    el.textContent = '0' + suffix;
    requestAnimationFrame(tick);
  }

  if (!reduce && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        countUp(entry.target);
        io.unobserve(entry.target);
      });
    }, { threshold: 0.6 });

    document.querySelectorAll('[data-count]').forEach(function (el) { io.observe(el); });
  }

  /* ========== copier l'adresse email ========== */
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
      navigator.clipboard.writeText(text).then(function () { flash('Copié'); }, selectInstead);
    } catch (err) {
      selectInstead();
    }
  });
})();
