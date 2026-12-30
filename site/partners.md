---
layout: default
title: "Partners"
nav_label: "Partners"
description: "The sponsors, media partners, communities and venues that have backed Bitcoin FilmFest in Warsaw since 2023."
permalink: /partners/
screen: paper
---

{%- assign all_patrons = site.data.partners | where: "kind", "patron" -%}
{%- assign all_friends = site.data.partners | where: "kind", "friend" -%}
<article class="contribute-page partners-page">
  <header class="page-masthead">
    <p class="page-context">BFF’23 to BFF’26</p>
    <h1>Partners</h1>
    <p>{{ site.data.partners.size }} organisations have backed Bitcoin cinema in Warsaw so far. Thank you.</p>
  </header>

  <section class="patrons-culture partners-wall" id="patrons" aria-label="Patrons and friends of Bitcoin FilmFest">
    <div class="pf-block">
      {% include pf-list.html items=all_patrons title="Patrons" class="pf-patrons" %}
      {% include pf-list.html items=all_friends title="Friends: media, communities, venues and events" class="pf-friends" %}
    </div>
    <p class="patrons-links">By edition: <a href="{{ '/26/' | relative_url }}#bff-friends">BFF’26</a> · <a href="{{ '/25/' | relative_url }}#friends">BFF’25</a> · <a href="{{ '/24/' | relative_url }}#friends">BFF’24</a> · <a href="{{ '/23/' | relative_url }}#friends">BFF’23</a></p>
  </section>

  <section class="partners-next">
    <h2>Join us for BFF’27</h2>
    <p>The fifth Bitcoin FilmFest is on 24–27 June 2027 at Kinoteka, Warsaw. We work out the right fit with each partner.</p>
    <p class="contribute-contact"><a href="{{ '/sponsor/' | relative_url }}">How to become a Friend →</a></p>
    <p class="contribute-contact"><a href="mailto:{{ site.contact_email }}?subject=BFF27%20partnership">Write to {{ site.contact_email }}</a></p>
  </section>
</article>
