---
layout: default
title: "Contribute"
nav_label: "Contribute"
description: "Bring your film, time, skills, or support to Bitcoin FilmFest. Donate sats over Lightning or on-chain, and meet the patrons of culture who back the festival."
permalink: /join/
screen: paper
image: /assets/images/social/pages/join-og.jpg
image_alt: "Join us - Bitcoin FilmFest share card"
---

<article class="contribute-page">
  <header class="page-masthead">
    <p class="page-context">Help make the next reel</p>
    <h1>Contribute</h1>
    <p>At BFF we’re constantly looking for ways to foster the growth of Bitcoin culture through film.</p>
  </header>

  <div class="contribute-copy">
    <p>If you love movies and Bitcoin and would like to contribute to our mission, we’d love to have you on board.</p>
    <p>Filmmakers, storytellers, producers, cinephiles, volunteers, sponsors, camera crews — building this network is a key part of our vision.</p>
  </div>

  <ul class="contribute-roles">
    <li>Showcase your work</li>
    <li>Present a movie idea</li>
    <li>Volunteer with the festival</li>
    <li>Collaborate your way</li>
  </ul>

  <section class="contribute-support" id="donate" aria-labelledby="donate-title">
    <p class="page-context">Support the festival</p>
    <h2 id="donate-title">Many ways to help. Every one counts.</h2>
    <p>You can support Bitcoin FilmFest in many ways: get in touch, be active in the community, like a post, share it with a friend. Every form of help matters. If you would like to give, a donation in sats helps us run the next edition.</p>
    <p>We are grateful to every giver of culture, every patron of culture.</p>
    <p class="contribute-donate-row"><button type="button" class="donate-btn" data-support>⚡ Donate sats</button></p>
    <dl class="donate-addresses">
      <div><dt>Lightning address</dt><dd><code>bitcoinfilmfest@getalby.com</code></dd></div>
      <div><dt>On-chain address</dt><dd><code>bc1qzsuvtn0yzfgv3v9shukv0w8hdk694r8xxv3t7x</code></dd></div>
    </dl>
  </section>

  <section class="patrons-culture" id="patrons" aria-labelledby="patrons-title">
    <p class="page-context">Thank you</p>
    <h2 id="patrons-title">Patrons of Culture</h2>
    <p>The sponsors and partners who backed Bitcoin cinema across the editions, 2023 to 2026. Hover to pause, click a logo to visit them.</p>
    {% include patrons-of-culture.html %}
    <p class="patrons-links">Patrons and friends by edition: <a href="{{ '/23/' | relative_url }}#friends">BFF’23</a> · <a href="{{ '/24/' | relative_url }}#friends">BFF’24</a> · <a href="{{ '/25/' | relative_url }}#friends">BFF’25</a> · <a href="{{ '/26/' | relative_url }}#bff-friends">BFF’26</a> · <a href="{{ '/sponsor/' | relative_url }}">Become a Friend →</a></p>
  </section>

  <p class="contribute-contact"><a href="mailto:{{ site.contact_email }}">Write to {{ site.contact_email }}</a></p>
</article>
