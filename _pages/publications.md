---
title: "Research"
layout: page
permalink: /publications/
math: true

---

# Research

<p class="text-muted">故君子百行，殊涂而同致，循性而动，各附所安。—— 嵇康《与山巨源绝交书》<br>In order to continue to exist, desire must have its objects perpetually absent.</p>



<input type="text" class="pub-search" id="pubSearch" placeholder="Filter by title, author, or year...">

<div class="pub-filters" markdown="0">
<div class="pub-view-toggle" role="group" aria-label="Group papers">
<button type="button" class="chip pub-view-btn is-active" data-view="year" aria-pressed="true">By year</button>
<button type="button" class="chip pub-view-btn" data-view="topic" aria-pressed="false">By topic</button>
</div>
<div class="pub-group-filter" data-filter-for="topic" role="group" aria-label="Choose a topic" hidden></div>
<div class="pub-notes">
<p class="pub-order-note" data-note-for="year">Ordered by first appearance on arXiv.</p>
<p class="pub-order-note"><span class="author-order">(α–β)</span> means author names are listed in alphabetical order.</p>
</div>
</div>

<div class="section-card pub-list-card" id="pubList">
<div data-pub-view="year">
{% for i in (0..15) %}{% assign y = 2030 | minus: i %}
{% capture q %}@*[arxivyear={{ y }}]{% endcapture %}
{% capture block %}{% bibliography --query {{ q }} %}{% endcapture %}
{% if block contains "pub-entry" %}
<section class="pub-group" data-group="{{ y }}" markdown="0">
<h2>{{ y }}</h2>
{{ block }}
</section>
{% endif %}
{% endfor %}
</div>

<div data-pub-view="topic" hidden>
{% assign groups = "nds:Network Data Science|rmt:Random Matrix Theory|md:Majority Dynamics|nla:Numerical Linear Algebra" | split: "|" %}
{% for g in groups %}{% assign parts = g | split: ":" %}
{% capture q %}@*[topic={{ parts[0] }}]{% endcapture %}
{% capture block %}{% bibliography --query {{ q }} %}{% endcapture %}
{% if block contains "pub-entry" %}
<section class="pub-group" data-group="{{ parts[1] }}" markdown="0">
<h2>{{ parts[1] }}</h2>
{{ block }}
</section>
{% endif %}
{% endfor %}
</div>

<section class="pub-dissertation" markdown="0">
<h2>Dissertation</h2>
{% bibliography --query @phdthesis %}
</section>
</div>

<div markdown="0">
<blockquote class="home-quote">
<p>The actual science of logic is conversant at present only with things either certain, impossible, or entirely doubtful, none of which (fortunately) we have to reason on. Therefore the true logic for this world is the calculus of Probabilities, which takes account of the magnitude of the probability which is, or ought to be, in a reasonable man's mind.</p>
<p>James Clerk Maxwell (1850)</p>
</blockquote>
</div>

<script>
{
  const btns = document.querySelectorAll('.pub-view-btn');
  const views = document.querySelectorAll('[data-pub-view]');
  const rows = document.querySelectorAll('.pub-group-filter');
  const thesis = document.querySelector('.pub-dissertation');
  // One button per year or topic, plus "All", built from the groups on the page.
  rows.forEach(row => {
    const view = document.querySelector('[data-pub-view="' + row.dataset.filterFor + '"]');
    const names = ['All'].concat(Array.from(view.querySelectorAll('.pub-group')).map(g => g.dataset.group));
    names.forEach((name, i) => {
      const b = document.createElement('button');
      b.type = 'button';
      b.className = 'chip chip-muted pub-filter-btn' + (i === 0 ? ' is-active' : '');
      b.textContent = name;
      b.setAttribute('aria-pressed', i === 0);
      b.addEventListener('click', () => {
        row.querySelectorAll('button').forEach(x => { const on = x === b; x.classList.toggle('is-active', on); x.setAttribute('aria-pressed', on); });
        view.querySelectorAll('.pub-group').forEach(g => { g.hidden = !(name === 'All' || g.dataset.group === name); });
        if (thesis) thesis.hidden = name !== 'All';
      });
      row.appendChild(b);
    });
  });
  btns.forEach(b => b.addEventListener('click', () => {
    btns.forEach(x => { const on = x === b; x.classList.toggle('is-active', on); x.setAttribute('aria-pressed', on); });
    views.forEach(v => { v.hidden = v.dataset.pubView !== b.dataset.view; });
    rows.forEach(r => { r.hidden = r.dataset.filterFor !== b.dataset.view; });
    document.querySelectorAll('[data-note-for]').forEach(n => { n.hidden = n.dataset.noteFor !== b.dataset.view; });
    rows.forEach(r => { const all = r.querySelector('button'); if (all) all.click(); });
  }));
  // A link like /publications/?topic=Random%20Matrix%20Theory opens that topic.
  const want = new URLSearchParams(location.search).get('topic');
  if (want) {
    const tb = document.querySelector('.pub-view-btn[data-view="topic"]');
    if (tb) tb.click();
    const fb = Array.from(document.querySelectorAll('.pub-group-filter[data-filter-for="topic"] button')).find(x => x.textContent === want);
    if (fb) fb.click();
  }
}
</script>
