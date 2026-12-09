---
layout: research_cv
title: "CV"
permalink: /cv/
nav: false
nav_order: 6
description: "Experience, education and professional background."
cv_format: rendercv
---

<section class="cv-pending" aria-labelledby="cv-status"><p class="eyebrow">Owner-provided CV pending</p><h2 id="cv-status">Curriculum vitae in preparation</h2><p>A reviewed CV will be added once the owner supplies it. No CV document is currently available for download.</p></section>
<div class="cv-section-grid">
{% assign fields = 'Education|Appointments & experience|Research & publications|Skills & affiliations' | split: '|' %}
{% for field in fields %}<section class="cv-section"><h3>{{ field | escape }}</h3><p>Pending the owner’s actual CV.</p></section>{% endfor %}
</div>
