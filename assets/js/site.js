/* ------------------------------------------------------------------
   site.js — en-tête, ordinateur du hero, apparitions, écrans qui
   défilent, langues de BestCall, copie de l'adresse.

   Règle tenue partout : sans JavaScript, ou si le visiteur a demandé
   moins de mouvement, la page est complète et rien n'est masqué.
------------------------------------------------------------------ */
(function () {
  'use strict';
  window.__site = true;

  var root = document.documentElement;
  var animated = root.classList.contains('anim');
  var finePointer = window.matchMedia('(hover: hover) and (pointer: fine)').matches;

  /* ================= en-tête : se range en descendant ================= */
  var nav = document.getElementById('nav');
  var lastY = window.scrollY;
  function onNavScroll() {
    var y = window.scrollY;
    if (!nav) return;
    if (y > 240 && y > lastY + 4) nav.classList.add('away');
    else if (y < lastY - 4 || y < 240) nav.classList.remove('away');
    lastY = y;
  }
  window.addEventListener('scroll', onNavScroll, { passive: true });
  // un lien d'ancre ou le focus clavier ramène toujours la barre
  if (nav) nav.addEventListener('focusin', function () { nav.classList.remove('away'); });

  /* ================= apparitions ================= */
  var watched = document.querySelectorAll('.rv, .verb, .proj, .foot');
  if (animated && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        e.target.classList.add('in');
        io.unobserve(e.target);
      });
    }, { threshold: 0, rootMargin: '0px 0px -10% 0px' });
    watched.forEach(function (el) { io.observe(el); });
  } else {
    watched.forEach(function (el) { el.classList.add('in'); });
  }

  /* ================= l'ordinateur du hero ================= */
  var mac = document.getElementById('mac');
  var stage = document.getElementById('stage');
  var typed = document.getElementById('typed');
  var replay = document.getElementById('replay');
  var EN = (root.lang || '').slice(0, 2) === 'en';
  var T = EN
    ? { copied: 'Copied!', cv: 'My CV', dl: 'Download the PDF', close: 'Close', cvAlt: 'My CV: Nermine Khadhraoui, apprentice data analyst' }
    : { copied: 'Copiée !', cv: 'Mon CV', dl: 'Télécharger le PDF', close: 'Fermer', cvAlt: 'Mon CV : Nermine Khadhraoui, data analyst en alternance' };
  var PHRASE = (document.getElementById('typed') || {}).textContent || '';
  PHRASE = PHRASE.trim();
  var timers = [];

  function later(fn, ms) { timers.push(setTimeout(fn, ms)); }
  function clearAll() { timers.forEach(clearTimeout); timers = []; }
  function setStates(list) {
    ['st-open', 'st-boot', 'st-on', 'st-tags', 'st-ready', 'st-aim', 'st-press', 'st-done'].forEach(function (c) {
      mac.classList.toggle(c, list.indexOf(c) !== -1);
    });
  }

  function typeText(text, done) {
    var i = 0;
    // une petite faute, corrigée : c'est quelqu'un qui écrit, pas une machine
    var w = EN ? 'answers' : 'données'; var slip = { at: text.indexOf(w) >= 0 ? text.indexOf(w) + 4 : -1, wrong: EN ? 'ee' : 'éé' };
    var shown = '';
    var corrected = false;
    function step() {
      if (i === slip.at && !corrected) {
        shown += slip.wrong; typed.textContent = shown;
        later(function () { shown = shown.slice(0, -1); typed.textContent = shown; }, 260);
        later(function () { shown = shown.slice(0, -1); typed.textContent = shown; corrected = true; step(); }, 380);
        return;
      }
      if (i >= text.length) { done(); return; }
      var ch = text[i++];
      shown += ch; typed.textContent = shown;
      var pause = 22 + Math.random() * 34;
      if (ch === ',') pause += 200;
      if (ch === ' ') pause += 20;
      later(step, pause);
    }
    step();
  }

  function burst() {
    if (!stage) return;
    var emojis = ['👏', '💡', '❤️', '🚀', '👏', '✨', '💡', '❤️'];
    var box = mac.getBoundingClientRect();
    var sb = stage.getBoundingClientRect();
    emojis.forEach(function (em, k) {
      later(function () {
        var s = document.createElement('span');
        s.className = 'burst';
        s.textContent = em;
        s.setAttribute('aria-hidden', 'true');
        var x = box.left - sb.left + box.width * (0.25 + Math.random() * 0.55);
        var y = box.top - sb.top + box.height * (0.55 + Math.random() * 0.2);
        s.style.left = x + 'px';
        s.style.top = y + 'px';
        s.style.setProperty('--dx', (Math.random() * 160 - 80).toFixed(0) + 'px');
        s.style.setProperty('--dy', (-180 - Math.random() * 140).toFixed(0) + 'px');
        s.style.setProperty('--rot', (Math.random() * 50 - 25).toFixed(0) + 'deg');
        stage.appendChild(s);
        setTimeout(function () { s.remove(); }, 2800);
      }, k * 140);
    });
  }

  function aimAtPublish() {
    var btn = mac.querySelector('.publish');
    var disp = mac.querySelector('.display');
    if (!btn || !disp) return;
    // positions dans le repère de l'écran (offset*, indépendant de la 3D)
    var x = 0, y = 0, el = btn;
    while (el && el !== disp) { x += el.offsetLeft; y += el.offsetTop; el = el.offsetParent; }
    mac.style.setProperty('--px', (x + btn.offsetWidth * 0.55) + 'px');
    mac.style.setProperty('--py', (y + btn.offsetHeight * 0.4) + 'px');
  }

  function play() {
    if (!mac || !typed) return;
    clearAll();
    stage.classList.remove('noted');
    typed.textContent = '';
    setStates([]);
    later(function () { setStates(['st-open']); }, 200);
    later(function () { setStates(['st-open', 'st-boot']); }, 1150);
    later(function () { setStates(['st-open', 'st-on']); }, 1750);
    later(function () {
      typeText(PHRASE, function () {
        later(function () { setStates(['st-open', 'st-on', 'st-tags']); }, 200);
        later(function () { setStates(['st-open', 'st-on', 'st-tags', 'st-ready']); aimAtPublish(); mac.classList.add('st-aim'); }, 650);
        later(function () { mac.classList.add('st-press'); }, 1500);
        later(function () {
          setStates(['st-open', 'st-on', 'st-tags', 'st-done']);
          burst();
          stage.classList.add('noted');
        }, 1750);
      });
    }, 2050);
  }

  function showFinal() {
    if (!mac) return;
    typed.textContent = PHRASE;
    setStates(['st-open', 'st-on', 'st-tags', 'st-done']);
    if (stage) stage.classList.add('noted');
  }

  if (mac) {
    if (animated) play(); else showFinal();
    if (replay) replay.addEventListener('click', function () { if (animated) play(); });
  }

  /* l'ordinateur suit doucement la souris */
  if (mac && animated && finePointer) {
    var hero = document.querySelector('.hero');
    var tx = 0, ty = 0, cx = 0, cy = 0, raf = null;
    function tilt() {
      cx += (tx - cx) * 0.08; cy += (ty - cy) * 0.08;
      mac.style.setProperty('--ry', cx.toFixed(2) + 'deg');
      mac.style.setProperty('--rx', cy.toFixed(2) + 'deg');
      if (Math.abs(tx - cx) > 0.02 || Math.abs(ty - cy) > 0.02) raf = requestAnimationFrame(tilt);
      else raf = null;
    }
    hero.addEventListener('pointermove', function (e) {
      if (!mac.classList.contains('st-open')) return;
      var r = hero.getBoundingClientRect();
      tx = ((e.clientX - r.left) / r.width - 0.5) * 14;
      ty = -((e.clientY - r.top) / r.height - 0.5) * 6;
      if (!raf) raf = requestAnimationFrame(tilt);
    });
    hero.addEventListener('pointerleave', function () { tx = 0; ty = 0; if (!raf) raf = requestAnimationFrame(tilt); });
  }

  /* ================= écrans qui défilent avec la page ================= */
  var groups = Array.prototype.slice.call(document.querySelectorAll('[data-scroll-screens]'));
  var shots = [];
  groups.forEach(function (g) {
    g.querySelectorAll('img[data-scroll]').forEach(function (img) { shots.push({ img: img, group: g }); });
  });
  var ticking = false;
  function updateScreens() {
    ticking = false;
    var vh = window.innerHeight;
    shots.forEach(function (s) {
      var r = s.group.getBoundingClientRect();
      if (r.bottom < -100 || r.top > vh + 100) return;
      // 0 quand le bas des appareils entre à l'écran, 1 quand leur haut atteint le haut
      var p = (vh - r.top) / (vh + r.height * 0.35);
      p = Math.max(0, Math.min(1, p));
      p = p * p * (3 - 2 * p); // départ et arrivée en douceur
      var frame = s.img.parentElement;
      var travel = s.img.offsetHeight - frame.clientHeight;
      if (travel > 0) s.img.style.transform = 'translate3d(0,' + (-p * travel).toFixed(1) + 'px,0)';
    });
  }
  function requestScreens() { if (!ticking) { ticking = true; requestAnimationFrame(updateScreens); } }
  if (shots.length) {
    window.addEventListener('scroll', requestScreens, { passive: true });
    window.addEventListener('resize', requestScreens);
    shots.forEach(function (s) { s.img.addEventListener('load', requestScreens); });
    requestScreens();
  }

  /* ================= BestCall : les cinq langues ================= */
  var langScreen = document.querySelector('[data-langs]');
  if (langScreen) {
    var langImgs = langScreen.querySelectorAll('.lang');
    var pills = document.querySelectorAll('.langs span');
    var li = 0, langTimer = null;
    function nextLang() {
      langImgs[li].classList.remove('on'); if (pills[li]) pills[li].classList.remove('on');
      li = (li + 1) % langImgs.length;
      langImgs[li].classList.add('on'); if (pills[li]) pills[li].classList.add('on');
    }
    if (animated && 'IntersectionObserver' in window) {
      new IntersectionObserver(function (entries) {
        entries.forEach(function (e) {
          if (e.isIntersecting && !langTimer) langTimer = setInterval(nextLang, 2000);
          if (!e.isIntersecting && langTimer) { clearInterval(langTimer); langTimer = null; }
        });
      }).observe(langScreen);
    }
    // les pastilles restent cliquables, même sans animation automatique
    pills.forEach(function (p, k) {
      p.style.cursor = 'pointer';
      p.addEventListener('click', function () { li = (k - 1 + langImgs.length) % langImgs.length; nextLang(); });
    });
  }

  /* ================= copier l'adresse ================= */
  document.querySelectorAll('[data-copy]').forEach(function (b) {
    b.addEventListener('click', function () {
      var out = b.parentElement.querySelector('.copied');
      var text = b.getAttribute('data-copy');
      function ok() { if (out) { out.textContent = T.copied; out.classList.add('show'); setTimeout(function () { out.classList.remove('show'); }, 1800); } }
      if (navigator.clipboard) navigator.clipboard.writeText(text).then(ok, function () { window.location.href = 'mailto:' + text; });
      else window.location.href = 'mailto:' + text;
    });
  });

  /* ================= le CV en fenêtre ================= */
  // Sans JS (ou sans <dialog>), le lien ouvre simplement le PDF.
  var cvDialog = null;
  function openCv(pdf, img) {
    if (!cvDialog) {
      cvDialog = document.createElement('dialog');
      cvDialog.className = 'cv-modal';
      cvDialog.setAttribute('aria-labelledby', 'cv-title');
      cvDialog.innerHTML =
        '<div class="cv-bar"><strong id="cv-title">' + T.cv + '</strong>' +
        '<a class="cv-dl" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg><span class="t">' + T.dl + '</span></a>' +
        '<button class="cv-x" type="button" aria-label="' + T.close + '"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg></button></div>' +
        '<div class="cv-body"><img alt="' + T.cvAlt + '" width="1400" height="1981"></div>';
      document.body.appendChild(cvDialog);
      cvDialog.querySelector('.cv-x').addEventListener('click', function () { cvDialog.close(); });
      cvDialog.addEventListener('click', function (e) { if (e.target === cvDialog) cvDialog.close(); });
      cvDialog.addEventListener('close', function () { root.style.overflow = ''; });
    }
    cvDialog.querySelector('.cv-dl').href = pdf;
    cvDialog.querySelector('.cv-dl').setAttribute('aria-label', T.dl);
    cvDialog.querySelector('img').src = img;
    root.style.overflow = 'hidden';
    cvDialog.showModal();
    cvDialog.querySelector('.cv-body').scrollTop = 0;
  }
  document.querySelectorAll('[data-cv]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      if (typeof HTMLDialogElement !== 'function') return;
      e.preventDefault();
      openCv(a.getAttribute('href'), a.getAttribute('data-cv'));
    });
  });

  document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
