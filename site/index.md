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
    <img src="{{ '/assets/images/legacy-home/mr-rabbit.png' | relative_url }}" width="193" height="212" alt="Mr. Rabbit filming Bitcoin cinema with a camcorder" fetchpriority="high">
  </figure>

  <div class="home-copy">
    <p class="festival-dateline hero-enter hero-enter--date">Warsaw · since 2022</p>
    <h1 class="hero-enter hero-enter--title">the <span aria-label="heart">🧡</span> of bitcoin cinema</h1>
    <p class="hero-sub hero-enter hero-enter--sub">orange-pill cinema<br>unfiat the culture</p>

    <nav class="showtimes hero-enter hero-enter--showtimes" aria-label="Festival editions and participation">
      <a class="showtime showtime--current" href="{{ '/27/' | relative_url }}">
        <span class="showtime-title">BFF’27</span>
        <span class="showtime-detail">24–27 June 2027 · Warsaw</span>
        <span class="showtime-action">Enter</span>
      </a>
      <a class="showtime" href="{{ '/26/' | relative_url }}">
        <span class="showtime-title">BFF’26</span>
        <span class="showtime-detail">Festival archive · 4–7 June 2026</span>
        <span class="showtime-action">Rewind</span>
      </a>
      <a class="showtime" href="{{ '/25/' | relative_url }}">
        <span class="showtime-title">BFF’25</span>
        <span class="showtime-detail">Festival archive · 22–25 May 2025</span>
        <span class="showtime-action">Rewind</span>
      </a>
      <a class="showtime" href="{{ '/24/' | relative_url }}">
        <span class="showtime-title">BFF’24</span>
        <span class="showtime-detail">Festival archive · 19–21 April 2024</span>
        <span class="showtime-action">Rewind</span>
      </a>
      <a class="showtime" href="{{ '/23/' | relative_url }}">
        <span class="showtime-title">BFF’23</span>
        <span class="showtime-detail">Festival archive · 24–26 March 2023</span>
        <span class="showtime-action">Rewind</span>
      </a>
      <a class="showtime" href="{{ '/festivals/roadshows/' | relative_url }}">
        <span class="showtime-title">BFF Minis</span>
        <span class="showtime-detail">Travelling cinema · roadshows</span>
        <span class="showtime-action">Explore</span>
      </a>
      <a class="showtime" href="{{ '/join/' | relative_url }}">
        <span class="showtime-title">Contribute</span>
        <span class="showtime-detail">Film · volunteer · collaborate</span>
        <span class="showtime-action">Join</span>
      </a>
    </nav>
  </div>
</section>

<section class="home-testimonials" aria-label="What guests said">
{% include testimonials.html feature="home" label="What guests said about BFF’26" hide_label=true %}
</section>

<section class="home-curtain-call">
  <p>Stories no one else is telling, projected in the heart of Warsaw.</p>
  <a href="{{ '/about/' | relative_url }}">Meet Bitcoin FilmFest</a>
</section>
