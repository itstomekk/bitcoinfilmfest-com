---
layout: default
title: "Bitcoin FilmFest"
nav_label: "Home"
description: "Orange-pill cinema, unfiat the culture. BFF'27 — June 24–27, 2027, Warsaw."
seo_title: "Bitcoin FilmFest - Bitcoin cinema in Warsaw"
image_alt: "Blue Bitcoin FilmFest cinema scene with the festival rabbit"
screen: blue
---

<section class="home-hero" data-page-hero>
  <figure class="home-rabbit hero-enter hero-enter--rabbit">
    <img src="{{ '/assets/images/legacy-home/mr-rabbit-hd.webp' | relative_url }}" width="900" height="757" alt="Mr. Rabbit in a director's chair with sunglasses, a drink and popcorn" fetchpriority="high">
  </figure>

  <div class="home-copy">
    <p class="festival-dateline hero-enter hero-enter--date">Worldwide since 2022 · <span title="First block mined on 17 November 2022 (UTC)">block 763,500</span></p>
    <h1 class="hero-enter hero-enter--title">the <span aria-label="heart">🧡</span> of<br> bitcoin cinema</h1>
    <p class="hero-sub hero-enter hero-enter--sub">orange-pill cinema<br>unfiat the culture</p>

    <div class="home-actions hero-enter hero-enter--showtimes">
      <a class="home-btn home-btn--featured" href="{{ '/27/#tickets' | relative_url }}">
        <span class="home-btn-big">BFF’27</span>
        <span class="home-btn-title"><span class="home-emoji" aria-hidden="true">🎟️</span> Get your tickets <span aria-hidden="true">→</span></span>
        <span class="home-btn-detail">24–27 June 2027 · Warsaw<br>Pre-Release Pass available</span>
      </a>
      {% assign filmmakers_url = site.join_filmmakers_url | strip %}{% if filmmakers_url != "" %}<a class="home-btn" href="{{ filmmakers_url }}" target="_blank" rel="noopener noreferrer">{% else %}<a class="home-btn" href="{{ '/join/' | relative_url }}">{% endif %}
        <span class="home-btn-title"><span class="home-emoji" aria-hidden="true">🎥</span> Filmmakers zone</span>
      </a>
      <a class="home-btn" href="{{ '/join/' | relative_url }}">
        <span class="home-btn-title"><span class="home-emoji" aria-hidden="true">🤍</span> Contribute</span>
      </a>
      <a class="home-btn" href="#subscribe">
        <span class="home-btn-title"><span class="home-emoji" aria-hidden="true">🔔</span> Stay on set</span>
      </a>
    </div>
  </div>
</section>

<section class="home-curtain-call">
  <p>Stories no one else is telling, projected in the heart of Warsaw.</p>
  <a href="{{ '/about/' | relative_url }}">Meet Bitcoin FilmFest</a>
</section>

<section class="home-testimonials" aria-label="What guests said">
  <div class="home-testimonials__inner">
{% include testimonials.html feature="home" label="What guests said about BFF’26" hide_label=true %}
  </div>
</section>
