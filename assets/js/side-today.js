/* Emitted once per page rather than inline: the block is identical on every
   page, and at 4 KB it was the largest repeating chunk of the HTML. */
/* ---- block 1 ---- */
  document.addEventListener('DOMContentLoaded', function () {
    var trigger = document.getElementById('sidebar-trigger');
    if (!trigger) { return; }
    function update() {
      var show = window.innerWidth < 850 && window.scrollY > 64;
      trigger.classList.toggle('nav-float', show);
    }
    update();
    window.addEventListener('scroll', update, { passive: true });
    window.addEventListener('resize', update);
  });

/* ---- block 2 ---- */
  /* The category cards' chevron is the theme's collapse trigger. Categories with no
     child pages mark it disabled, so tapping that side of the card does nothing.
     Let the whole header follow the category link instead. */
  document.addEventListener('DOMContentLoaded', function () {
    var headers = document.querySelectorAll('.card.categories .card-header');
    Array.prototype.forEach.call(headers, function (head) {
      var link = head.querySelector('a[href]');
      var trigger = head.querySelector('.category-trigger');
      if (!link || !trigger || !trigger.classList.contains('disabled')) { return; }
      head.style.cursor = 'pointer';
      head.addEventListener('click', function (ev) {
        if (ev.target.closest('a')) { return; }
        window.location.href = link.href;
      });
    });
  });

/* ---- block 3 ---- */
  /* Sidebar "Today" panel: built on every page from one static index and filtered
     in the browser by the local date, so it turns over daily without a rebuild. */
  (function () {
    var QUOTES = [
      ['Verba volant, scripta manent.', 'Latin proverb'],
      ['Sapere aude.', 'Horace'],
      ['Nullius in verba.', 'Motto of the Royal Society'],
      ['Festina lente.', 'Latin proverb'],
      ['Per aspera ad astra.', 'Latin proverb'],
      ['Amor fati.', 'Friedrich Nietzsche'],
      ['Veritas lux mea.', 'Latin motto'],
      ['Cogito, ergo sum.', 'René Descartes']
    ];

    function el(tag, cls, text) {
      var e = document.createElement(tag);
      if (cls) { e.className = cls; }
      if (text) { e.textContent = text; }
      return e;
    }

    function build(data) {
      var aside = document.getElementById('panel-wrapper');
      if (!aside) { return; }
      var access = aside.querySelector('.access');
      if (!access || document.getElementById('side-today')) { return; }

      var today = new Date();
      var day = today.getDate();
      var mon = today.getMonth() + 1;
      var year = today.getFullYear();

      var same = [];
      (data.p || []).forEach(function (p) {
        var v = Number(p.d);
        var y = Math.floor(v / 10000);
        var m = Math.floor((v % 10000) / 100);
        var dd = v % 100;
        if (dd === day && m === mon && y < year) {
          same.push({ p: p, y: y });
        }
      });
      same.sort(function (a, b) { return b.y - a.y; });

      var q = QUOTES[(year * 372 + mon * 31 + day) % QUOTES.length];
      var panel = el('section', 'side-panel');
      panel.id = 'side-today';
      panel.appendChild(el('h2', 'panel-heading', 'Today'));
      panel.appendChild(el('p', 'side-date', today.toLocaleDateString('en-GB', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' })));

      var bq = el('blockquote', 'side-quote', q[0]);
      bq.appendChild(el('cite', null, q[1]));
      panel.appendChild(bq);

      var dayWrap = el('div', 'side-day');
      if (same.length) {
        var it = same[0];
        dayWrap.appendChild(el('p', 'side-label', 'On this day | ' + it.y));
        var a = el('a', 'side-title', it.p.t);
        a.href = it.p.u;
        dayWrap.appendChild(a);
      } else if (data.p && data.p.length) {
        var r = data.p[Math.floor(Math.random() * data.p.length)];
        dayWrap.appendChild(el('p', 'side-label', 'On this day'));
        var a2 = el('a', 'side-title', 'Nothing filed for this date. Read a random piece');
        a2.href = r.u;
        dayWrap.appendChild(a2);
      }
      panel.appendChild(dayWrap);

      var meta = (data.n || (data.p || []).length) + ' posts';
      if (data.a && data.b) {
        meta += ' | ' + data.a + '–' + data.b;
      }
      if (data.c) {
        meta += ' | ' + data.c + ' categories';
      }
      panel.appendChild(el('p', 'side-meta', meta));

      access.appendChild(panel);
    }

    function load() {
      if (window.innerWidth < 1200) { return; }
      var aside = document.getElementById('panel-wrapper');
      if (!aside || !aside.querySelector('.access')) { return; }
      /* The index sits under /assets/, which the service worker keeps in the
         browser between visits. A build stamp in the URL gives each deploy its
         own cache entry, so the counts beside this panel never lag a release. */
      var v = aside.getAttribute('data-index-v');
      var url = '/assets/data/posts-index.json' + (v ? '?v=' + encodeURIComponent(v) : '');
      fetch(url)
        .then(function (r) { return r.ok ? r.json() : null; })
        .then(function (data) { if (data) { build(data); } })
        .catch(function () {});
    }

    /* The panel needs a 190 KB index, so wait until the page is idle: the
       visible page should finish first on a slow connection. */
    function schedule() {
      if ('requestIdleCallback' in window) {
        window.requestIdleCallback(load, { timeout: 2500 });
      } else {
        window.setTimeout(load, 1200);
      }
    }

    if (document.readyState === 'loading') {
      document.addEventListener('DOMContentLoaded', schedule);
    } else {
      schedule();
    }
  })();
