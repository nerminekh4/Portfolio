/* ------------------------------------------------------------------
   main.js — compteurs et copie de l'adresse email

   La page est entièrement lisible sans JavaScript.
------------------------------------------------------------------ */
(function () {
  'use strict';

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
