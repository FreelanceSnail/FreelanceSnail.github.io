---
layout: snail-cafe-page
title: 咖啡馆日志
eyebrow: CAFÉ JOURNAL
lead: 所有记录按时间倒序归档，记录长期投资、自由职业与思考折腾。
permalink: /snail-cafe/blog/
---
<ol class="snail-cafe-post-list">
  {% for post in site.posts %}
    {% include snail-cafe-post-list-item.html post=post %}
  {% endfor %}
</ol>
