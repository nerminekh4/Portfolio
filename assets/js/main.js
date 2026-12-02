/* ------------------------------------------------------------------
   main.js — préchargeur, curseur suiveur, révélations au défilement,
   parallaxe du portrait et copie de l'adresse email.

   Règle tenue partout : sans JavaScript, ou si le visiteur a demandé
   moins de mouvement, la page est complète et rien n'est masqué.
   C'est la classe « anim » posée sur <html> par le script d'en-tête
   qui autorise le masquage ; ce fichier ne fait que l'orchestrer.
------------------------------------------------------------------ */
(function () {
  'use strict';

  var root = document.documentElement;
  var animated = root.classList.contains('anim');

  /* ================= préchargeur ================= */
  function revealPage() {
    root.classList.add('loaded');
  }

  if (animated) {
    var countEl = document.querySelector('.loader .count');
    var shown = 0;
    var started = performance.now();
    var DURATION = 1100;

    (function tickCount(now) {
      var k = Math.min((now - started) / DURATION, 1);
      var eased = 1 - Math.pow(1 - k, 2);
      var value = Math.round(eased * 100);
      if (value !== shown) {
        shown = value;
        if (countEl) countEl.textContent = value;
      }
      if (k < 1) {
        requestAnimationFrame(tickCount);
      } else {
        setTimeout(revealPage, 170);
      }
    })(started);

    // filet de sécurité : la page se découvre même si quelque chose coince
    setTimeout(revealPage, 2600);
  } else {
    revealPage();
  }

  /* ================= curseur suiveur ================= */
  if (animated && window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
    var dot = document.querySelector('.cursor');
    var ring = document.querySelector('.cursor-ring');

    if (dot && ring) {
      var tx = window.innerWidth / 2, ty = window.innerHeight / 2;
      var rx = tx, ry = ty;

      window.addEventListener('pointermove', function (e) {
        tx = e.clientX; ty = e.clientY;
        dot.style.transform = 'translate(' + tx + 'px,' + ty + 'px)';
      }, { passive: true });

      (function follow() {
        // l'anneau rattrape le point avec du retard : c'est ce décalage
        // qui donne la sensation de matière
        rx += (tx - rx) * 0.14;
        ry += (ty - ry) * 0.14;
        ring.style.transform = 'translate(' + rx + 'px,' + ry + 'px)';
        requestAnimationFrame(follow);
      })();

      var hotSelector = 'a, button, .tile, .turn';
      document.addEventListener('pointerover', function (e) {
        if (e.target.closest(hotSelector)) root.classList.add('hot');
      });
      document.addEventListener('pointerout', function (e) {
        if (e.target.closest(hotSelector) && !e.relatedTarget) root.classList.remove('hot');
        else if (e.target.closest(hotSelector) &&
                 !(e.relatedTarget && e.relatedTarget.closest(hotSelector))) {
          root.classList.remove('hot');
        }
      });
    }
  }

  /* ================= révélations au défilement ================= */
  var revealables = document.querySelectorAll('.rv');

  if (animated && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        entry.target.classList.add('in');
        io.unobserve(entry.target);
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -8% 0px' });

    revealables.forEach(function (el) { io.observe(el); });
  } else {
    revealables.forEach(function (el) { el.classList.add('in'); });
  }

  /* ================= parallaxe du portrait ================= */
  var portrait = document.querySelector('.story figure img');
  var progress = document.querySelector('.progress');

  if (animated) {
    var ticking = false;

    function onScroll() {
      if (ticking) return;
      ticking = true;
      requestAnimationFrame(function () {
        if (portrait) {
          var box = portrait.parentElement.getBoundingClientRect();
          if (box.bottom > -200 && box.top < window.innerHeight + 200) {
            var centre = (box.top + box.height / 2 - window.innerHeight / 2) / window.innerHeight;
            portrait.style.transform = 'translateY(' + (centre * -26).toFixed(2) + 'px) scale(1.08)';
          }
        }
        if (progress) {
          var max = document.body.scrollHeight - window.innerHeight;
          var pct = max > 0 ? (window.scrollY / max) * 100 : 0;
          progress.style.width = pct.toFixed(2) + '%';
        }
        ticking = false;
      });
    }

    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  /* ================= copier l'adresse email ================= */
  var btn = document.getElementById('copy');
  if (!btn) return;

  btn.addEventListener('click', function () {
    var node = document.getElementById('mail');
    var text = node.textContent.trim();

    function flash() {
      btn.classList.add('done');
      btn.setAttribute('aria-label', 'Adresse copiée');
      setTimeout(function () {
        btn.classList.remove('done');
        btn.setAttribute('aria-label', "Copier l'adresse email");
      }, 1700);
    }

    function selectInstead() {
      var range = document.createRange();
      range.selectNodeContents(node);
      var sel = window.getSelection();
      sel.removeAllRanges();
      sel.addRange(range);
      flash();
    }

    try {
      navigator.clipboard.writeText(text).then(flash, selectInstead);
    } catch (err) {
      selectInstead();
    }
  });
})();
