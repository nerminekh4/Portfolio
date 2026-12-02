/* ------------------------------------------------------------------
   main.js — le champ de particules du hero, et la copie de l'email

   Le champ coule derriere le nom, qui est decoupe dans un cache de la
   couleur du papier. La souris repousse les particules.
   Sans JavaScript, le nom reste affiche en encre : rien n'est perdu.
------------------------------------------------------------------ */
(function () {
  'use strict';

  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ================= champ de particules ================= */
  var canvas = document.getElementById('flow');

  if (canvas && canvas.getContext) {
    var ctx = canvas.getContext('2d', { alpha: false });
    var COLORS = ['#4338CA', '#DB2777', '#F59E0B', '#0D9488'];
    var PAPER = '#FAF9F7';

    var w = 0, h = 0, dpr = 1;
    var parts = [];
    var mouse = { x: -9999, y: -9999 };
    var t = 0;

    /* bruit de valeur : une grille de gradients lissee, suffisante ici
       et bien plus legere qu'une vraie implementation de Perlin */
    var GRID = 7;
    var field = [];
    function seedField() {
      field = [];
      for (var i = 0; i <= GRID; i++) {
        field[i] = [];
        for (var j = 0; j <= GRID; j++) {
          field[i][j] = Math.random() * Math.PI * 2;
        }
      }
    }
    function smooth(a) { return a * a * (3 - 2 * a); }
    function clampIdx(v) {
      // un indice hors grille ou non fini ferait planter la lecture du champ
      if (!isFinite(v)) return 0;
      return Math.max(0, Math.min(Math.floor(v), GRID - 1));
    }
    function angleAt(x, y, time) {
      var gx = (x / w) * GRID, gy = (y / h) * GRID;
      var i = clampIdx(gx), j = clampIdx(gy);
      var fx = smooth(Math.max(0, Math.min(1, gx - i)));
      var fy = smooth(Math.max(0, Math.min(1, gy - j)));
      var a = field[i][j], b = field[i + 1][j], c = field[i][j + 1], d = field[i + 1][j + 1];
      var top = a + (b - a) * fx;
      var bot = c + (d - c) * fx;
      return top + (bot - top) * fy + time * 0.35;
    }

    function size() {
      var rect = canvas.getBoundingClientRect();
      w = Math.max(rect.width, 1);
      h = Math.max(rect.height, 1);
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      canvas.width = Math.round(w * dpr);
      canvas.height = Math.round(h * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.fillStyle = PAPER;
      ctx.fillRect(0, 0, w, h);
    }

    // quatre bandes verticales, une par couleur, avec un leger fondu
    // a la frontiere pour que la transition ne soit pas nette
    function colorAt(x) {
      var r = (x / w) * COLORS.length;
      var i = Math.max(0, Math.min(COLORS.length - 1, Math.floor(r)));
      var frac = r - i;
      if (frac > 0.78 && i < COLORS.length - 1 && Math.random() < (frac - 0.78) / 0.22 * 0.5) i += 1;
      if (frac < 0.22 && i > 0 && Math.random() < (0.22 - frac) / 0.22 * 0.5) i -= 1;
      return COLORS[i];
    }

    function spawn() {
      // densité proportionnelle à la surface, plafonnée pour les petits écrans
      var count = Math.min(Math.round((w * h) / 900), 2600);
      parts = [];
      for (var i = 0; i < count; i++) {
        var px = Math.random() * w;
        parts.push({
          x: px,
          y: Math.random() * h,
          life: Math.random() * 180,
          c: colorAt(px)
        });
      }
    }

    function step() {
      // voile de papier : laisse une trainee au lieu d'effacer net
      ctx.fillStyle = 'rgba(250,249,247,0.013)';
      ctx.fillRect(0, 0, w, h);

      for (var i = 0; i < parts.length; i++) {
        var p = parts[i];
        var a = angleAt(p.x, p.y, t);
        var vx = Math.cos(a) * 1.15;
        var vy = Math.sin(a) * 1.15;

        // la souris repousse, dans un rayon souple
        var dx = p.x - mouse.x, dy = p.y - mouse.y;
        var d2 = dx * dx + dy * dy;
        if (d2 < 24000 && d2 > 0.01) {
          var f = (1 - d2 / 24000) * 2.6 / Math.sqrt(d2);
          vx += dx * f;
          vy += dy * f;
        }

        var nx = p.x + vx, ny = p.y + vy;

        ctx.strokeStyle = p.c;
        ctx.globalAlpha = 0.62;
        ctx.lineWidth = 1.3;
        ctx.beginPath();
        ctx.moveTo(p.x, p.y);
        ctx.lineTo(nx, ny);
        ctx.stroke();

        p.x = nx; p.y = ny;
        p.life -= 1;

        if (p.life < 0 || !isFinite(p.x) || !isFinite(p.y) ||
            p.x < -10 || p.x > w + 10 || p.y < -10 || p.y > h + 10) {
          p.x = Math.random() * w;
          p.y = Math.random() * h;
          p.life = 110 + Math.random() * 140;
          p.c = colorAt(p.x);
        }
      }

      ctx.globalAlpha = 1;
      t += 0.0016;
      raf = requestAnimationFrame(step);
    }

    var raf = null;
    function start() {
      if (raf) { cancelAnimationFrame(raf); raf = null; }
      seedField(); size(); spawn();
      // prechauffage : le champ est deja dense sur la toute premiere image,
      // ce qui compte pour une vignette ou un lecteur qui ne defile pas
      for (var k = 0; k < 380; k++) step0();
      if (!reduce) raf = requestAnimationFrame(step);
    }
    function step0() {
      ctx.fillStyle = 'rgba(250,249,247,0.013)';
      ctx.fillRect(0, 0, w, h);
      for (var i = 0; i < parts.length; i++) {
        var p = parts[i];
        var a = angleAt(p.x, p.y, t);
        var nx = p.x + Math.cos(a) * 1.15, ny = p.y + Math.sin(a) * 1.15;
        ctx.strokeStyle = p.c; ctx.globalAlpha = 0.62; ctx.lineWidth = 1.3;
        ctx.beginPath(); ctx.moveTo(p.x, p.y); ctx.lineTo(nx, ny); ctx.stroke();
        p.x = nx; p.y = ny; p.life -= 1;
        if (p.life < 0 || !isFinite(p.x) || !isFinite(p.y) ||
            p.x < -10 || p.x > w + 10 || p.y < -10 || p.y > h + 10) {
          p.x = Math.random() * w; p.y = Math.random() * h; p.life = 110 + Math.random() * 140;
          p.c = colorAt(p.x);
        }
      }
      ctx.globalAlpha = 1;
    }

    start();

    canvas.parentElement.addEventListener('pointermove', function (e) {
      var r = canvas.getBoundingClientRect();
      mouse.x = e.clientX - r.left;
      mouse.y = e.clientY - r.top;
    });
    canvas.parentElement.addEventListener('pointerleave', function () {
      mouse.x = -9999; mouse.y = -9999;
    });

    var rt;
    window.addEventListener('resize', function () {
      clearTimeout(rt);
      rt = setTimeout(start, 200);
    });

    // on met le champ en pause hors de l'ecran : inutile de brasser du vide
    if ('IntersectionObserver' in window && !reduce) {
      new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          if (en.isIntersecting) {
            if (!raf) raf = requestAnimationFrame(step);
          } else if (raf) {
            cancelAnimationFrame(raf); raf = null;
          }
        });
      }, { threshold: 0 }).observe(canvas);
    }
  }

  /* ================= copier l'adresse email ================= */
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
