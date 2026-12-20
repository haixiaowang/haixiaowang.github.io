---
title: "Home"
layout: homelay
permalink: /
---

<div class="h-intro" markdown="1">
<h1 class="home-hero">{{ site.name }}</h1>
<p class="home-hero-sub">{{ site.title }}, University of Washington</p>

Welcome to my homepage! Starting from Sep 2026, I am a **[Pearson Fellow/Acting Instructor](https://amath.washington.edu/people/haixiao-wang)** in the Department of Applied Mathematics at the University of Washington, under the supervision of Prof. [Tom Trogdon](https://faculty.washington.edu/trogdon/). I also work closely with Prof. [Xiucai Ding](https://xcding1212.github.io/) from UC Davis.

From Aug 2025 to Aug 2026, I was a Van Vleck visiting assistant professor in the Department of Mathematics at the University of Wisconsin-Madison. Before that, I received my Ph.D. in mathematics from University of California San Diego, under the supervision of Prof. [Ioana Dumitriu](https://math.ucsd.edu/people/profiles/ioana-dumitriu). I received my B.S. in [Physics](https://www.phy.pku.edu.cn/) and B.A. in [Economics](https://nsd.pku.edu.cn/) from [Peking University](https://www.pku.edu.cn/).
</div>

<section class="h-research" markdown="0">
<h2>Research</h2>
<p class="research-lead">My research focuses on random matrix theory and its applications to statistics and the mathematics of data science. Feel free to contact me if any of my research interests you.</p>
<div class="research-tiles">
{% for r in site.data.research %}<a class="research-tile" href="{{ '/publications/' | relative_url }}?topic={{ r.topic | url_encode }}">
<span class="research-fig{% unless r.image %} research-fig-empty{% endunless %}">{% if r.image %}<img src="{{ r.image | prepend: '/images/publications/' | relative_url }}" alt="" loading="lazy">{% else %}<span>{{ r.title }}</span>{% endif %}</span>
<span class="research-name">{{ r.title }}</span>
<span class="research-line">{{ r.text }}</span>
</a>
{% endfor %}</div>
</section>

<section class="h-teaching" markdown="0">
<h2>Current teaching</h2>
<div class="collapsible" data-collapsible>
<div class="collapsible-body">
{% assign cur = site.data.teaching[0] %}
{% for t in cur.terms %}{% unless t.current %}{% continue %}{% endunless %}
<h3 class="pub-group-title">{{ t.term }}</h3>
<div class="section-card">
<ul class="teaching-list">
{% for c in t.courses %}<li>{{ c.code }}{% if c.title %} {{ c.title }}{% endif %}{% if c.note %} ({{ c.note }}){% endif %}</li>
{% endfor %}</ul>
</div>
{% endfor %}
<p class="section-more"><a href="{{ '/teaching' | relative_url }}">All teaching &rarr;</a></p>
</div>
<button type="button" class="collapsible-toggle" aria-expanded="false">Show all</button>
</div>
</section>

<section class="h-pubs" markdown="0">
<h2 id="selected-papers">Selected papers</h2>
<div class="collapsible" data-collapsible>
<div class="collapsible-body">
{% assign groups = "nds:Network Data Science|rmt:Random Matrix Theory|md:Majority Dynamics|nla:Numerical Linear Algebra" | split: "|" %}
{% for g in groups %}{% assign parts = g | split: ":" %}
{% capture q %}@*[selected=true && topic={{ parts[0] }}]{% endcapture %}
{% capture selected %}{% bibliography --query {{ q }} %}{% endcapture %}
{% if selected contains "pub-entry" %}
<h3 class="pub-group-title">{{ parts[1] }}</h3>
<div class="section-card selected-pubs" markdown="0">
{{ selected }}
</div>
{% endif %}
{% endfor %}
<p class="section-more"><a href="{{ '/publications' | relative_url }}">All publications &rarr;</a></p>
</div>
<button type="button" class="collapsible-toggle" aria-expanded="false">Show all</button>
</div>
</section>
