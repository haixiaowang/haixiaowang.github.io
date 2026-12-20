---
title: "Teaching"
layout: page
permalink: /teaching/
---

# Teaching

{% for school in site.data.teaching %}
<div class="section-card" markdown="0">
<h2>{{ school.institution }}</h2>
{% if school.terms.size > 0 %}
{% for t in school.terms %}
{% if t.term != "" %}<h3>{{ t.term }}</h3>{% endif %}
<ul class="teaching-list">
{% for c in t.courses %}
<li>{% if c.url %}<a href="{{ c.url | relative_url }}">{{ c.code }}{% if c.title %} {{ c.title }}{% endif %}</a>{% else %}{{ c.code }}{% if c.title %} {{ c.title }}{% endif %}{% endif %}{% if c.note %} ({{ c.note }}){% endif %}</li>
{% endfor %}
</ul>
{% endfor %}
{% else %}
<p class="text-muted">No courses listed yet.</p>
{% endif %}
</div>
{% endfor %}

