/* Bitcoin FilmFest — testimonial rotator.
   Shows one quote at a time from the markup rendered by _includes/testimonials.html
   (data: _data/testimonials.yml). No buttons or navigation: it just fades from one
   quote to the next, in random order. Without JS every quote stays visible as a list.
   Pauses on hover/focus and when the tab is hidden; under prefers-reduced-motion it
   shows one random quote and does not move. Re-arms after soft navigation. */

(function () {
  'use strict';

  var INTERVAL_MS = 8000;
  var FADE_MS = 350;
  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)');

  function shuffle(list) {
    for (var i = list.length - 1; i > 0; i--) {
      var j = Math.floor(Math.random() * (i + 1));
      var tmp = list[i]; list[i] = list[j]; list[j] = tmp;
    }
    return list;
  }

  function init(root) {
    if (root.getAttribute('data-ready') === '1') return;
    var quotes = Array.prototype.slice.call(root.querySelectorAll('[data-testimonial]'));
    if (quotes.length < 2) return;
    root.setAttribute('data-ready', '1');

    var stage = root.querySelector('.testimonial-rotator__stage');
    var order = shuffle(quotes.map(function (_, i) { return i; }));
    var pos = 0;
    var timer = null;
    var hovering = false;

    root.classList.add('is-rotating');

    // Fixed height = tallest quote, so the page below does not jump.
    function lockHeight() {
      stage.style.minHeight = '';
      var tallest = 0;
      quotes.forEach(function (q) { tallest = Math.max(tallest, q.offsetHeight); });
      stage.style.minHeight = tallest + 'px';
    }

    function show(i) {
      quotes.forEach(function (q, k) { q.classList.toggle('is-active', k === order[i]); });
    }

    function next() {
      var current = quotes[order[pos]];
      current.classList.add('is-leaving');
      window.setTimeout(function () {
        current.classList.remove('is-leaving');
        pos = (pos + 1) % quotes.length;
        show(pos);
      }, FADE_MS);
    }

    function stop() { if (timer) { window.clearInterval(timer); timer = null; } }
    function start() {
      stop();
      if (hovering || reduced.matches || document.hidden) return;
      timer = window.setInterval(next, INTERVAL_MS);
    }

    root.addEventListener('mouseenter', function () { hovering = true; stop(); });
    root.addEventListener('mouseleave', function () { hovering = false; start(); });
    root.addEventListener('focusin', function () { hovering = true; stop(); });
    root.addEventListener('focusout', function () { hovering = false; start(); });
    document.addEventListener('visibilitychange', start);
    window.addEventListener('resize', lockHeight);

    show(0);
    lockHeight();
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(lockHeight);
    start();
  }

  function boot() {
    document.querySelectorAll('[data-testimonial-rotator]').forEach(init);
  }

  boot();
  document.addEventListener('bff:pagechange', boot);
})();
