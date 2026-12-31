---
layout: default
title: "Reel"
nav_label: "Reel"
description: "Bitcoin FilmFest press, blog stories, and the Bitcoin Cinema Chronicle."
permalink: /reel/
screen: paper
backdrop: "/assets/images/reel/backdrops/reel-index.jpg"
image: /assets/images/social/pages/reel-og.jpg
image_alt: "Reel - Bitcoin FilmFest share card"
---

<article class="reel-page">
  <header class="page-masthead">
    <p class="page-context">Everything we've written, screened, and sent</p>
    <h1>Reel</h1>
    <p>Press coverage, blog stories, and the Chronicle — a running record of Bitcoin cinema, all in one place.</p>
  </header>

  <nav class="reel-nav" aria-label="Reel sections">
    <a href="#chronicle">Chronicle</a>
    <a href="#posts">Posts</a>
    <a href="#archive">Archive</a>
  </nav>

  <section id="chronicle" class="reel-section">
    <p class="section-label">Bitcoin Cinema Chronicle</p>
    <h2>What's moving in Bitcoin cinema</h2>
    <p class="reel-lede">Short, dated notes on films, festivals, and the people making them — each one links out to where we found it.</p>

    {% assign chronicle_entries = site.chronicle | sort: 'date' | reverse %}
    {% comment %}
      `entry.link`, not `entry.url`: Jekyll reserves `url` on a collection document for
      the document's own generated route, which shadows the front-matter `url:` key.
      Because `_chronicle` has `output: false`, that route is never written and every
      link would 404. See CHANGELOG 2026-09-30.
    {% endcomment %}
    {% if chronicle_entries.size > 0 %}
      {% comment %}
        One block per date: news from the same day shares one date label. A date
        with a single note keeps its link under the date; a date with several
        notes puts each link under its own note.
      {% endcomment %}
      {% assign chronicle_days = chronicle_entries | group_by_exp: "entry", "entry.display_date | default: entry.date" %}
      <ol class="chronicle">
        {% for day in chronicle_days %}
          {% assign first = day.items | first %}
          <li class="chronicle-entry">
            <div class="chronicle-meta">
              <time class="chronicle-date" datetime="{{ first.date | date_to_xmlschema }}">{% if first.display_date %}{{ first.display_date }}{% else %}{{ first.date | date: "%b %-d, %Y" }}{% endif %}</time>
              {% assign read_more = first.source_url | default: first.link %}
              {% if day.items.size == 1 and read_more %}<a class="chronicle-more" href="{{ read_more }}" target="_blank" rel="noopener noreferrer">Read more →</a>{% endif %}
            </div>
            <div class="chronicle-notes">
              {% for entry in day.items %}
                {% assign read_more = entry.source_url | default: entry.link %}
                <div class="chronicle-body">
                  {{ entry.content }}
                  {% if day.items.size > 1 and read_more %}<a class="chronicle-more" href="{{ read_more }}" target="_blank" rel="noopener noreferrer">Read more →</a>{% endif %}
                </div>
              {% endfor %}
            </div>
          </li>
        {% endfor %}
      </ol>
    {% else %}
      <p class="reel-empty">The Chronicle is being assembled. Check back soon for the first entries.</p>
    {% endif %}
  </section>

  <section id="posts" class="reel-section">
    <p class="section-label">Fresh from the edit</p>
    <h2>Posts</h2>
    <p class="reel-lede">New writing and reporting from Bitcoin cinema lands here first.</p>

    {% assign reel_posts = site.reel | where_exp: "entry", "entry.archived != true" | sort: 'date' | reverse %}
    {% if reel_posts.size > 0 %}
      <ul class="cinema-index reel-list">
        {% for entry in reel_posts %}
          {% include cinema-row.html entry=entry kind="reel" %}
        {% endfor %}
      </ul>
    {% else %}
      <p class="reel-empty">New Bitcoin Cinema writing lands here first.</p>
    {% endif %}
  </section>

  <section id="archive" class="reel-section">
    <p class="section-label">The Reel archive</p>
    <h2>Stories from Bitcoin cinema</h2>
    <p class="reel-lede">Interviews, guest posts, features, and newsletters from the people making, screening, and supporting independent cinema.</p>

    {% assign reel_archive = site.reel | where_exp: "entry", "entry.archived == true" | sort: 'date' | reverse %}
    {% if reel_archive.size > 0 %}
      <ul class="cinema-index reel-list">
        {% for entry in reel_archive %}
          {% include cinema-row.html entry=entry kind="reel" %}
        {% endfor %}
      </ul>
    {% else %}
      <p class="reel-empty">The Reel archive is being assembled. Check back soon for the first entries.</p>
    {% endif %}
  </section>

</article>
