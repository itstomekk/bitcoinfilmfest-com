---
layout: default
title: "Filmmakers"
nav_label: "Filmmakers"
description: "Filmmakers and creators building Bitcoin cinema: who they are, what they have made and where to find their work."
permalink: /cinema/people/
screen: paper
image: /assets/images/social/pages/people-og.jpg
image_alt: "Filmmakers - Bitcoin FilmFest share card"
---

<article class="reel-page">
  <a class="cinema-back" href="{{ '/cinema/' | relative_url }}">← Cinema</a>

  <header class="page-masthead">
    <p class="page-context">The Bitcoin Cinema ecosystem</p>
    <h1>Filmmakers</h1>
    <p>The directors and creators behind Bitcoin films, with their work and where to follow it.</p>
  </header>

  {% assign people = site.people | sort: "title" %}
  {% if people.size > 0 %}
    <ul class="cinema-index">
      {% for person in people %}
        {% include cinema-row.html entry=person kind="person" %}
      {% endfor %}
    </ul>
  {% else %}
    <p class="reel-empty">Filmmaker profiles are being assembled. Check back soon.</p>
  {% endif %}
</article>
