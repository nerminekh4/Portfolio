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

  /* ================= on ouvre toujours en haut ================= */
  /* Le navigateur rétablit la position de défilement de la visite
     précédente. Pendant que le rideau couvre l'écran on ne le voit pas,
     et la page se découvre au milieu du parcours. On le désactive. */
  try {
    if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
  } catch (e) {}

  function toTop() {
    if (!window.location.hash) window.scrollTo(0, 0);
  }
  toTop();
  window.addEventListener('load', toTop);

  /* ================= préchargeur ================= */
  function revealPage() {
    root.classList.add('loaded');
  }

  if (animated) {
    // L'ouverture est jouee par le CSS : le cercle se dessine, le monogramme
    // apparait, le nom monte, le trait se remplit. Ici on ne fait que lever
    // le rideau une fois la sequence terminee.
    var INTRO = 1980;
    setTimeout(revealPage, INTRO);

    // filet de securite : la page se decouvre meme si quelque chose coince
    setTimeout(revealPage, 3200);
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

      var hotSelector = 'a, button, .tile, .turn, .folder';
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
    // seuil a zero : un bloc plus haut que la fenetre ne pourra jamais
    // en occuper 12 %, et resterait invisible pour toujours.
    }, { threshold: 0, rootMargin: '0px 0px -12% 0px' });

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

})();
