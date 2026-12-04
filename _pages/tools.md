---
layout: page
title: tools
permalink: /tools/
nav: true
nav_order: 3
---

<!-- Each tool is a file in _projects/ (title, description, img, redirect = web app, github, pypi, docs, importance). -->

{% assign tools = site.projects | sort: "importance" %}

<div class="tool-list">
  {% for tool in tools %}
    <div class="tool-card">
      <a class="tool-main" href="{% if tool.redirect %}{{ tool.redirect }}{% else %}{{ tool.url | relative_url }}{% endif %}">
        {% if tool.img %}
          <div class="tool-preview">
            {% assign ext = tool.img | split: '.' | last %}
            {% if ext == 'mp4' %}
              <video src="{{ tool.img | relative_url }}" autoplay muted loop playsinline preload="auto" aria-label="{{ tool.title }} preview"></video>
            {% else %}
              <img src="{{ tool.img | relative_url }}" alt="{{ tool.title }} preview" loading="lazy">
            {% endif %}
          </div>
        {% endif %}
        <div class="tool-text">
          <h3>{{ tool.title }}</h3>
          <p>{{ tool.description }}</p>
          {% if tool.redirect %}<span class="tool-open">Open in the browser →</span>{% endif %}
        </div>
      </a>
      <div class="tool-links">
        {% if tool.github %}<a href="{{ tool.github }}"><i class="fa-brands fa-github"></i> Source code</a>{% endif %}
        {% if tool.pypi %}<a href="{{ tool.pypi }}"><i class="fa-brands fa-python"></i> PyPI</a>{% endif %}
        {% if tool.docs %}<a href="{{ tool.docs }}"><i class="fa-solid fa-book"></i> Documentation</a>{% endif %}
      </div>
    </div>
  {% endfor %}
</div>

<style>
  .tool-card { border: 1px solid var(--global-divider-color); border-radius: 0.5rem; margin-bottom: 1.75rem; overflow: hidden; background: var(--global-card-bg-color); transition: box-shadow 0.2s, transform 0.2s; }
  .tool-card:hover { box-shadow: 0 4px 18px rgba(0, 0, 0, 0.25); transform: translateY(-2px); }
  .tool-main { display: flex; flex-wrap: wrap; color: var(--global-text-color) !important; text-decoration: none !important; }
  .tool-preview { flex: 1 1 360px; background: #111; display: flex; align-items: center; justify-content: center; }
  .tool-preview img, .tool-preview video { width: 100%; height: auto; display: block; }
  .tool-text { flex: 1 1 260px; padding: 1.25rem 1.5rem; }
  .tool-text h3 { margin-top: 0; }
  .tool-open { color: var(--global-theme-color); font-weight: 600; }
  .tool-links { display: flex; flex-wrap: wrap; gap: 1.25rem; padding: 0.6rem 1.5rem; border-top: 1px solid var(--global-divider-color); font-size: 0.9rem; }
</style>
