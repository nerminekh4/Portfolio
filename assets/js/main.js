/* ------------------------------------------------------------------
   main.js — constellation animée du hero, compteurs, copie de l'email

   La page est entièrement lisible sans JavaScript : tout ce fichier
   relève de l'animation, jamais du contenu.
------------------------------------------------------------------ */
(function () {
  'use strict';

  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ========== constellation du hero ========== */
  var canvas = document.getElementById('stars');

  if (canvas && canvas.getContext) {
    var ctx = canvas.getContext('2d');
    var points = [];
    var w = 0;
    var h = 0;
    var dpr = Math.min(window.devicePixelRatio || 1, 2);

    function build() {
      var rect = canvas.getBoundingClientRect();
      w = rect.width;
      h = rect.height;
      canvas.width = Math.round(w * dpr);
      canvas.height = Math.round(h * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

      // densité proportionnelle à la surface, plafonnée sur petits écrans
      var count = Math.min(Math.round((w * h) / 9000), 150);
      points = [];
      for (var i = 0; i < count; i++) {
        points.push({
          x: Math.random() * w,
          y: Math.random() * h,
          vx: (Math.random() - 0.5) * 0.14,
          vy: (Math.random() - 0.5) * 0.14,
          r: Math.random() * 1.25 + 0.35,
          a: Math.random() * 0.5 + 0.18
        });
      }
    }

    function draw() {
      ctx.clearRect(0, 0, w, h);

      // liens entre points proches : la trame de constellation
      for (var i = 0; i < points.length; i++) {
        for (var j = i + 1; j < points.length; j++) {
          var dx = points[i].x - points[j].x;
          var dy = points[i].y - points[j].y;
          var d2 = dx * dx + dy * dy;
          if (d2 > 15000) continue;
          var o = (1 - d2 / 15000) * 0.14;
          ctx.strokeStyle = 'rgba(237,235,231,' + o.toFixed(3) + ')';
          ctx.lineWidth = 0.6;
          ctx.beginPath();
          ctx.moveTo(points[i].x, points[i].y);
          ctx.lineTo(points[j].x, points[j].y);
          ctx.stroke();
        }
      }

      for (var k = 0; k < points.length; k++) {
        var p = points[k];
        ctx.fillStyle = 'rgba(237,235,231,' + p.a.toFixed(3) + ')';
        ctx.beginPath();
        ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
        ctx.fill();
      }
    }

    function step() {
      for (var i = 0; i < points.length; i++) {
        var p = points[i];
        p.x += p.vx;
        p.y += p.vy;
        if (p.x < -20) p.x = w + 20;
        if (p.x > w + 20) p.x = -20;
        if (p.y < -20) p.y = h + 20;
        if (p.y > h + 20) p.y = -20;
      }
      draw();
      requestAnimationFrame(step);
    }

    build();
    draw();
    if (!reduce) requestAnimationFrame(step);

    var resizeTimer;
    window.addEventListener('resize', function () {
      clearTimeout(resizeTimer);
      resizeTimer = setTimeout(function () { build(); draw(); }, 180);
    });
  }

  /* ========== compteurs ========== */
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

  var counters = document.querySelectorAll('[data-count]');

  if (!reduce && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        countUp(entry.target);
        io.unobserve(entry.target);
      });
    }, { threshold: 0.6 });
    counters.forEach(function (el) { io.observe(el); });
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
