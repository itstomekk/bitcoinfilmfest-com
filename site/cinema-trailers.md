---
layout: default
title: "Bitcoin Film Trailers"
nav_label: "Cinema"
description: "Watch trailers and teasers of Bitcoin documentaries, features and series, collected by Bitcoin FilmFest."
permalink: /cinema/trailers/
screen: paper
---

{% assign trailers = site.data.trailers %}
{% assign first = trailers | first %}
<article class="trailers-page cinema-profile">
  <header class="trailers-head">
    <a class="cinema-back" href="{{ '/cinema/' | relative_url }}">← Cinema</a>
    <h1>Trailers</h1>
    <p>{{ trailers.size }} trailers and teasers of Bitcoin films. Pick one, press play, then find your next film.</p>
    <p><a href="https://www.youtube.com/playlist?list=PLN05RiEf5H1Tu5Pb7rA01TYogrSPmSJFu" target="_blank" rel="noopener noreferrer">Open the playlist on YouTube ↗</a></p>
  </header>

  <section class="cinema-episodes" id="watch" aria-label="Trailer player" data-episode-player>
    <div class="cinema-episodes-screen">
      <a class="trailer-facade" data-episode-load href="https://www.youtube.com/watch?v={{ first.id }}" target="_blank" rel="noopener noreferrer" aria-label="Play {{ first.title | escape }}: {{ first.kind | escape }}">
        <img src="https://i.ytimg.com/vi/{{ first.id }}/maxresdefault.jpg" data-fallback="https://i.ytimg.com/vi/{{ first.id }}/hqdefault.jpg" alt="" width="1280" height="720">
        <span aria-hidden="true">▶ Play</span>
      </a>
      <iframe
        hidden
        data-episode-frame
        data-episode-series="Trailer"
        data-episode-word="number"
        title="{{ first.title | escape }}: {{ first.kind | escape }}"
        referrerpolicy="strict-origin-when-cross-origin"
        allow="autoplay; encrypted-media; fullscreen; picture-in-picture"
        allowfullscreen></iframe>
    </div>

    <div class="cinema-episodes-now" aria-live="polite">
      <div class="cinema-episodes-now-text">
        <p class="cinema-episodes-now-meta" data-episode-meta>{{ first.kind }}</p>
        <h2 class="cinema-episodes-now-title" data-episode-title>{{ first.title }}</h2>
        {% if first.film %}{% assign first_url = '/cinema/films/' | append: first.film | append: '/' | relative_url %}{% endif %}
        <p class="trailers-film-link"><a data-episode-film{% if first.film %} href="{{ first_url }}"{% else %} hidden{% endif %}>About the film →</a></p>
      </div>
      <div class="cinema-episodes-controls">
        <button type="button" class="cinema-episodes-step" data-episode-step="-1" aria-label="Previous trailer" hidden>← Prev</button>
        <button type="button" class="cinema-episodes-step" data-episode-step="1" aria-label="Next trailer" hidden>Next →</button>
        <a class="cinema-episodes-host" data-episode-host href="https://www.youtube.com/watch?v={{ first.id }}" target="_blank" rel="noopener noreferrer">Watch on YouTube ↗</a>
      </div>
    </div>

    <ol class="cinema-episodes-list" aria-label="All trailers">
      {% for trailer in trailers %}
        <li>
          <a class="cinema-episode"
             href="https://www.youtube.com/watch?v={{ trailer.id }}"
             target="_blank" rel="noopener noreferrer"
             data-episode-embed="https://www.youtube-nocookie.com/embed/{{ trailer.id }}"
             data-episode-number="{{ forloop.index }}"
             data-episode-name="{{ trailer.title | escape }}"
             data-episode-meta="{{ trailer.kind | escape }}"
             {% if trailer.film %}data-episode-page="{{ '/cinema/films/' | append: trailer.film | append: '/' | relative_url }}"{% endif %}
             {% if forloop.first %}aria-current="true"{% endif %}>
            <span class="cinema-episode-thumb"><img src="https://i.ytimg.com/vi/{{ trailer.id }}/mqdefault.jpg" alt="" width="320" height="180" loading="lazy"></span>
            <span class="cinema-episode-name">{{ trailer.title }}</span>
            <span class="cinema-episode-time">{{ trailer.kind }}</span>
          </a>
        </li>
      {% endfor %}
    </ol>
  </section>
</article>
