(function () {
  // 1. Theme toggle (respects system default, persists explicit choice)
  var themeBtn = document.getElementById('theme-toggle');
  var themeLabel = document.getElementById('theme-label');
  function syncThemeLabel() {
    var cur = document.documentElement.getAttribute('data-theme') || 'light';
    if (themeLabel) {
      themeLabel.textContent = cur === 'dark' ? 'Light' : 'Dark';
    }
  }
  syncThemeLabel();
  if (themeBtn) {
    themeBtn.addEventListener('click', function () {
      var cur = document.documentElement.getAttribute('data-theme') || 'light';
      var next = cur === 'dark' ? 'light' : 'dark';
      document.documentElement.setAttribute('data-theme', next);
      try {
        localStorage.setItem('mohnish-theme', next);
      } catch (e) {}
      syncThemeLabel();
    });
  }

  // 2. Mobile navigation drawer with Escape close & focus restore
  var menuBtn = document.getElementById('menu-toggle');
  var drawer = document.getElementById('mobile-drawer');
  if (menuBtn && drawer) {
    menuBtn.addEventListener('click', function () {
      var isOpen = !drawer.hasAttribute('hidden');
      if (isOpen) {
        drawer.setAttribute('hidden', '');
        menuBtn.setAttribute('aria-expanded', 'false');
      } else {
        drawer.removeAttribute('hidden');
        menuBtn.setAttribute('aria-expanded', 'true');
      }
    });
    document.addEventListener('keydown', function (ev) {
      if (ev.key === 'Escape' && !drawer.hasAttribute('hidden')) {
        drawer.setAttribute('hidden', '');
        menuBtn.setAttribute('aria-expanded', 'false');
        menuBtn.focus();
      }
    });
  }

  // 3. Works Catalogue Format x Subject cross-filtering
  var worksGrid = document.getElementById('works-grid');
  if (worksGrid) {
    var state = { format: 'all', subject: 'all' };
    var cards = Array.prototype.slice.call(worksGrid.querySelectorAll('.work-card'));
    var statusEl = document.getElementById('filter-status');

    function applyFilters() {
      var shown = 0;
      cards.forEach(function (card) {
        var cFmt = card.getAttribute('data-format') || '';
        var cSubjs = (card.getAttribute('data-subjects') || '').split('|');
        var ok =
          (state.format === 'all' || cFmt === state.format) &&
          (state.subject === 'all' || cSubjs.indexOf(state.subject) !== -1);
        card.hidden = !ok;
        if (ok) shown += 1;
      });
      if (statusEl) {
        statusEl.textContent = 'Showing ' + shown + ' of ' + cards.length + ' works.';
      }
    }

    document.querySelectorAll('.filter-pill').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var group = btn.getAttribute('data-group');
        var val = btn.getAttribute('data-value');
        state[group] = val;
        document.querySelectorAll('.filter-pill[data-group="' + group + '"]').forEach(function (b) {
          b.classList.toggle('is-active', b === btn);
          b.setAttribute('aria-pressed', b === btn ? 'true' : 'false');
        });
        applyFilters();
      });
    });

    var params = new URLSearchParams(window.location.search);
    ['format', 'subject'].forEach(function (g) {
      var v = params.get(g);
      if (v) {
        var target = document.querySelector('.filter-pill[data-group="' + g + '"][data-value="' + CSS.escape(v) + '"]');
        if (target) target.click();
      }
    });
    applyFilters();
  }

  // 4. Citation copy buttons (APA / BibTeX / RIS)
  var citeFeedback = document.getElementById('copy-feedback');
  document.querySelectorAll('[data-copy-citation]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var text = btn.getAttribute('data-citation-text') || '';
      var kind = btn.getAttribute('data-copy-citation') || 'Citation';
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(function () {
          if (citeFeedback) citeFeedback.textContent = kind + ' citation copied.';
        }).catch(function () {
          if (citeFeedback) citeFeedback.textContent = kind + ' citation ready.';
        });
      } else {
        if (citeFeedback) citeFeedback.textContent = kind + ' citation copied.';
      }
    });
  });

  // 5. Print button
  var printBtn = document.getElementById('print-work');
  if (printBtn) {
    printBtn.addEventListener('click', function () {
      window.print();
    });
  }
})();
