---
layout: default
title: "Bitcoin Movies & Documentaries: The Complete List"
nav_label: "Films"
description: "A curated list of Bitcoin films: documentaries, features, shorts and series, each with director, cast, synopsis and its Bitcoin angle."
permalink: /cinema/films/
screen: paper
hero_image: /assets/images/cinema/films-db/films-db-hero.jpg
hero_alt: "A wall of Bitcoin film posters from the database"
image: /assets/images/cinema/films-db/films-db-og.jpg
image_alt: "A wall of Bitcoin film posters from the database"
---

{% assign all_films = site.films | sort: "title" %}
{% assign waiting_statuses = "in-production,development,upcoming,pre-production,post-production,announced" | split: "," %}
{% assign n_wait = 0 %}
{% for film in all_films %}{% assign st = film.status | append: '' | downcase | replace: '_', '-' | replace: ' ', '-' %}{% if waiting_statuses contains st %}{% assign n_wait = n_wait | plus: 1 %}{% endif %}{% endfor %}
{% assign n_released = all_films.size | minus: n_wait %}
{% assign doc_count = all_films | where: "type", "Documentary" | size %}
{% assign feature_count = all_films | where: "type", "Feature" | size %}

<article class="films-db cinema-profile--hero">
  <header class="films-db-hero" style="background-image: url('{{ page.hero_image | relative_url }}');" role="img" aria-label="{{ page.hero_alt | escape }}">
    <div class="films-db-hero-shade"></div>
    <a class="cinema-hero-back" href="{{ '/cinema/' | relative_url }}">← Cinema</a>
    <div class="films-db-hero-inner">
      <p class="films-db-kicker">The Bitcoin Cinema database</p>
      <h1>Bitcoin movies and documentaries</h1>
      <p class="films-db-lede">A curated list of {{ all_films.size }} films and series about Bitcoin: {{ doc_count }} documentaries, {{ feature_count }} features, shorts and TV series. {{ n_released }} are out now and {{ n_wait }} are on the way.</p>
    </div>
  </header>

  <div class="films-db-intro">
    <p>A title makes the list when it has a director, cast or studio attached, at least one credible public source, and a real Bitcoin connection, whether that is the subject, the story or the people behind it. Every entry shows the director, cast, synopsis and what makes it a Bitcoin film.</p>
  </div>

  {% if all_films.size > 0 %}
  <section class="films-db-section" aria-labelledby="films-released">
    <h2 class="films-db-heading" id="films-released">Released films <span>{{ n_released }}</span></h2>
    <div class="films-db-head" aria-hidden="true">
      <span></span><span>Title</span><span>Year</span><span>Length</span><span>Country</span><span>Type</span>
    </div>
    <ul class="films-db-list">
      {% for film in all_films %}
        {% assign st = film.status | append: '' | downcase | replace: '_', '-' | replace: ' ', '-' %}
        {% unless waiting_statuses contains st %}{% include films-db-row.html entry=film %}{% endunless %}
      {% endfor %}
    </ul>
  </section>

  <section class="films-db-section films-db-section--waiting" aria-labelledby="films-waiting">
    <h2 class="films-db-heading" id="films-waiting">Films we are waiting for <span>{{ n_wait }}</span></h2>
    <p class="films-db-note">In development or in production. Dates are the filmmakers' own and can move.</p>
    <div class="films-db-head" aria-hidden="true">
      <span></span><span>Title</span><span>Year</span><span>Length</span><span>Country</span><span>Type</span>
    </div>
    <ul class="films-db-list">
      {% for film in all_films %}
        {% assign st = film.status | append: '' | downcase | replace: '_', '-' | replace: ' ', '-' %}
        {% if waiting_statuses contains st %}{% include films-db-row.html entry=film %}{% endif %}
      {% endfor %}
    </ul>
  </section>
  {% else %}
    <p class="reel-empty">The film database is being assembled. Check back soon for the first titles.</p>
  {% endif %}
</article>
