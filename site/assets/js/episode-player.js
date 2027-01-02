/* Episode player for series pages (_includes/film-episodes.html).
   Click delegation on document, so it keeps working after main.js swaps the page
   in place. Without this script every episode card is a plain link to its host. */
(function () {
  'use strict';

  function cards(player) {
    return Array.prototype.slice.call(player.querySelectorAll('[data-episode-embed]'));
  }

  function current(player) {
    var list = cards(player);
    for (var i = 0; i < list.length; i += 1) {
      if (list[i].getAttribute('aria-current') === 'true') return i;
    }
    return 0;
  }

  function setText(player, selector, value) {
    var node = player.querySelector(selector);
    if (node) node.textContent = value || '';
  }

  function play(player, index, autoplay) {
    var list = cards(player);
    if (!list.length) return;
    index = Math.max(0, Math.min(list.length - 1, index));
    var card = list[index];
    var frame = player.querySelector('[data-episode-frame]');
    if (!frame) return;

    var src = card.getAttribute('data-episode-embed');
    if (autoplay) src += (src.indexOf('?') === -1 ? '?' : '&') + (src.indexOf('youtube') === -1 ? 'autoplay=2' : 'autoplay=1');
    frame.setAttribute('src', src);
    // Click-to-load players start with a still picture instead of the iframe.
    var facade = player.querySelector('[data-episode-load]');
    if (facade) facade.remove();
    frame.hidden = false;
    frame.setAttribute('title', (frame.getAttribute('data-episode-series') || 'Episode') + ', ' + (frame.getAttribute('data-episode-word') || 'transmission') + ' ' +
      card.getAttribute('data-episode-number') + ': ' + card.getAttribute('data-episode-name'));

    list.forEach(function (item) { item.removeAttribute('aria-current'); });
    card.setAttribute('aria-current', 'true');

    setText(player, '[data-episode-meta]', card.getAttribute('data-episode-meta'));
    setText(player, '[data-episode-title]', card.getAttribute('data-episode-name'));
    setText(player, '[data-episode-logline]', card.getAttribute('data-episode-logline'));
    var host = player.querySelector('[data-episode-host]');
    if (host) host.setAttribute('href', card.getAttribute('href'));

    var page = player.querySelector('[data-episode-film]');
    if (page) {
      var url = card.getAttribute('data-episode-page');
      page.hidden = !url;
      if (url) page.setAttribute('href', url);
    }

    updateSteps(player, index, list.length);
    // Only a horizontal filmstrip follows the selection; a grid must not move the page.
    var strip = card.closest('ol');
    if (strip && strip.scrollWidth > strip.clientWidth) {
      card.scrollIntoView({ block: 'nearest', inline: 'center', behavior: 'smooth' });
    }
  }

  function updateSteps(player, index, total) {
    var steps = player.querySelectorAll('[data-episode-step]');
    Array.prototype.forEach.call(steps, function (button) {
      var dir = Number(button.getAttribute('data-episode-step'));
      button.hidden = false;
      button.disabled = (dir < 0 && index === 0) || (dir > 0 && index === total - 1);
    });
  }

  function init() {
    var players = document.querySelectorAll('[data-episode-player]');
    Array.prototype.forEach.call(players, function (player) {
      updateSteps(player, current(player), cards(player).length);
      // YouTube serves a 120px grey picture when a video has no large thumbnail.
      var still = player.querySelector('[data-episode-load] img[data-fallback]');
      if (!still) return;
      var swap = function () {
        if (still.naturalWidth <= 120 && still.src !== still.dataset.fallback) still.src = still.dataset.fallback;
      };
      if (still.complete) swap(); else still.addEventListener('load', swap, { once: true });
      still.addEventListener('error', swap, { once: true });
    });
  }

  document.addEventListener('click', function (event) {
    var player = event.target.closest('[data-episode-player]');
    if (!player) return;

    var step = event.target.closest('[data-episode-step]');
    if (step) {
      play(player, current(player) + Number(step.getAttribute('data-episode-step')), true);
      return;
    }

    var plain = !(event.metaKey || event.ctrlKey || event.shiftKey || event.altKey || event.button !== 0);
    if (event.target.closest('[data-episode-load]')) {
      if (!plain) return;
      event.preventDefault();
      play(player, current(player), true);
      return;
    }

    var card = event.target.closest('[data-episode-embed]');
    if (!card) return;
    if (!plain) return;
    event.preventDefault();
    play(player, cards(player).indexOf(card), true);
    var screen = player.querySelector('.cinema-episodes-screen');
    if (screen && screen.getBoundingClientRect().top < 0) {
      screen.scrollIntoView({ block: 'start', behavior: 'smooth' });
    }
  });

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
  document.addEventListener('bff:pagechange', init);
})();
