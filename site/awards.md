---
layout: default
title: "Golden Rabbits"
nav_label: "Golden Rabbits"
description: "The Golden Rabbits are the Bitcoin FilmFest awards. What they are, every winner from 2023 to 2026, and links to the films, filmmakers and editions."
permalink: /awards/
screen: paper
image: /assets/images/social/pages/awards-og.jpg
image_alt: "Golden Rabbits Awards - Bitcoin FilmFest share card"
---

<article class="reel-page rabbits-page">
  <a class="cinema-back" href="{{ '/festivals/' | relative_url }}">← All festivals</a>

  <header class="page-masthead">
    <p class="page-context">Bitcoin FilmFest awards</p>
    <h1>Golden Rabbits</h1>
    <p>The awards of Bitcoin FilmFest: what they are, who has won one, and where to watch the winning films.</p>
  </header>

  <section class="reel-section rabbits-about" id="what">
    <p class="section-label">What they are</p>
    <h2>Awards for Bitcoin cinema</h2>
    <div class="rabbits-about-grid">
      <div class="rabbits-about-copy">
        <p>The Golden Rabbits are the awards of Bitcoin FilmFest, given at the closing ceremony of the festival in Warsaw. They go to films about Bitcoin, made by filmmakers from around the world.</p>
        <p><strong>Golden</strong>, because Bitcoin is digital gold. The <strong>rabbit</strong> is the White Rabbit from <em>Alice’s Adventures in Wonderland</em>: following it means going deeper, towards a truer reality. The white rabbit is also the festival’s brand character, Mr. Rabbit. The statuette is a pair of abstract rabbit ears in white and gold.</p>
        <p>The categories are <strong>Best Movie</strong>, <strong>Best Short</strong>, <strong>Best Story</strong> and <strong>Audience Choice</strong>. Not every category is awarded every year: Best Short and Best Story were not used at BFF’23, and Best Story was not awarded at BFF’26. In 2026 the Best Movie award was the jury’s verdict and Audience Choice was decided by a public vote on the IndeeHub platform.</p>
        <p>Winners can show the festival laurels on their posters and trailers. The laurels are in the <a href="{{ '/presskit/' | relative_url }}">press kit</a>.</p>
      </div>
      <figure class="rabbits-about-art">
        <img src="{{ '/assets/images/legacy-home/mr-rabbit-hd.webp' | relative_url }}" alt="Mr. Rabbit, the Bitcoin FilmFest mascot, holding a cup and popcorn" width="900" height="757" loading="lazy" decoding="async">
      </figure>
    </div>
  </section>

  <section class="reel-section" id="winners">
    <p class="section-label">At a glance</p>
    <h2>Every winner, by edition</h2>
    <div class="table-scroll">
      <table class="rabbits-matrix">
        <caption class="sr-only">Golden Rabbits winners by edition and category</caption>
        <thead>
          <tr>
            <th scope="col">Edition</th>
            <th scope="col">Best Movie</th>
            <th scope="col">Best Short</th>
            <th scope="col">Best Story</th>
            <th scope="col">Audience Choice</th>
          </tr>
        </thead>
        <tbody>
          {% assign editions_desc = site.data.golden_rabbits | reverse %}
          {% for edition in editions_desc %}
            <tr>
              <th scope="row"><a href="#bff-{{ edition.year }}">{{ edition.label }}</a></th>
              {% for award in edition.awards %}
                <td data-label="{{ award.category }}">
                  {% if award.film_url %}<a class="rabbit-film" href="{{ award.film_url | relative_url }}">{{ award.film }}</a>{% else %}<span class="rabbit-none">{{ award.film }}</span>{% endif %}
                </td>
              {% endfor %}
            </tr>
          {% endfor %}
        </tbody>
      </table>
    </div>
  </section>

  {% for edition in editions_desc %}
    <section class="reel-section rabbits-edition" id="bff-{{ edition.year }}">
      <p class="section-label">{{ edition.label }}</p>
      <h2>{{ edition.year }}</h2>
      <p class="rabbits-edition-summary">{{ edition.summary }}</p>
      <ul class="rabbits-list">
        {% for award in edition.awards %}
          <li class="rabbits-award{% unless award.film_url %} is-empty{% endunless %}">
            <span class="rabbits-category">{{ award.category }}</span>
            <span class="rabbits-winner">
              {% if award.film_url %}<a class="rabbit-film" href="{{ award.film_url | relative_url }}">{{ award.film }}</a>{% else %}<span class="rabbit-none">{{ award.film }}</span>{% endif %}
              {% if award.alias %}<span class="cinema-award-alias">{{ award.alias }}</span>{% endif %}
            </span>
            <span class="rabbits-people">
              {% for person in award.people %}{% if person.slug %}<a href="{{ '/cinema/people/' | append: person.slug | append: '/' | relative_url }}">{{ person.name }}</a>{% else %}<span>{{ person.name }}</span>{% endif %}{% endfor %}
            </span>
          </li>
        {% endfor %}
      </ul>
      <p class="rabbits-edition-links">
        <a href="{{ edition.edition_url | relative_url }}">The {{ edition.label }} edition →</a>
      </p>
      <p class="section-label">Sources</p>
      <p class="cinema-sources rabbits-sources">
        {% for source in edition.sources %}<a href="{{ source.url }}" target="_blank" rel="noopener noreferrer">{{ source.label }}</a>{% endfor %}
      </p>
    </section>
  {% endfor %}

  {% assign seen = "" %}
  {% for edition in site.data.golden_rabbits %}{% for award in edition.awards %}{% for person in award.people %}{% if person.slug %}{% unless seen contains person.slug %}{% assign seen = seen | append: person.slug | append: "," %}{% endunless %}{% endif %}{% endfor %}{% endfor %}{% endfor %}
  {% assign slugs = seen | split: "," %}

  <section class="reel-section rabbits-people-section" id="filmmakers">
    <p class="section-label">The filmmakers</p>
    <h2>Golden Rabbit winners with a profile</h2>
    <p class="reel-lede">Each of these filmmakers has a page in the cinema catalogue with their films and links.</p>
    <ul class="rabbits-people-list">
      {% for slug in slugs %}
        {% assign shown = false %}
        <li>
          {% for edition in site.data.golden_rabbits %}{% for award in edition.awards %}{% for person in award.people %}{% if person.slug == slug %}{% unless shown %}<a class="rabbits-person-name" href="{{ '/cinema/people/' | append: slug | append: '/' | relative_url }}">{{ person.name }}</a>{% assign shown = true %}{% endunless %}{% endif %}{% endfor %}{% endfor %}{% endfor %}
          <span class="rabbits-person-wins">
            {% for edition in site.data.golden_rabbits %}{% for award in edition.awards %}{% for person in award.people %}{% if person.slug == slug %}<span>{{ award.category }}, {{ edition.label }}</span>{% endif %}{% endfor %}{% endfor %}{% endfor %}
          </span>
        </li>
      {% endfor %}
    </ul>
  </section>

  <section class="reel-section" id="stories">
    <p class="section-label">Behind the rabbits</p>
    <h2>Two stories from BFF’26</h2>
    <p><strong>Bruno Schiebel</strong> came to Warsaw in his campervan with his dark comedy <a class="rabbit-film" href="{{ '/cinema/films/bitcoin-castle/' | relative_url }}">Bitcoin Castle</a>. Other festivals had turned the film down, and BFF was his first Bitcoin event and his first festival screening. He went home with two Golden Rabbits. <a href="{{ '/26/press/bff26-bitcoin-castle.html' | relative_url }}">Read the story →</a></p>
    <p><strong>Redy</strong> had designed T-shirts and posters for earlier editions of the festival. At BFF’26 she collected a statuette of her own, for Best Short, with the animated series <a class="rabbit-film" href="{{ '/cinema/films/the-maxis-club-show/' | relative_url }}">The Maxis Club Show</a>. <a href="{{ '/cinema/people/redy/' | relative_url }}">Redy’s profile →</a></p>
  </section>

  <section class="reel-section">
    <p class="section-label">Keep exploring</p>
    <p><a href="{{ '/cinema/' | relative_url }}">Browse the Cinema catalogue →</a> &nbsp; <a href="{{ '/cinema/people/' | relative_url }}">Meet the filmmakers →</a> &nbsp; <a href="{{ '/festivals/roadshows/' | relative_url }}">See Minis &amp; roadshows →</a> &nbsp; <a href="{{ '/join/' | relative_url }}">Show your film at BFF →</a></p>
  </section>
</article>
