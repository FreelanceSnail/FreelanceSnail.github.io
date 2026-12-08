---
layout: snail-cafe
title: 蜗牛咖啡馆
description: 一个极简、安静的角落，用来记录长期投资、自由职业实践、哲学思考与学习笔记。慢慢来，但要一直向前。
---
<section class="snail-cafe-home-hero solarpunk-shell" aria-labelledby="cafe-home-title">
  <div class="snail-cafe-home-hero__copy">
    <p class="snail-cafe-kicker">SNAIL CAFÉ · SLOW NOTES, LONG VIEW</p>
    <h1 id="cafe-home-title">蜗牛咖啡馆。<br><em>慢慢来，一直向前。</em></h1>
    <p class="snail-cafe-home-hero__lead">一个极简、安静的角落，用来记录长期投资、自由职业实践、哲学思考与学习笔记。慢慢来，但要一直向前。</p>
    <div class="snail-cafe-home-hero__actions">
      <a class="snail-cafe-button" href="{{ '/snail-cafe/blog/' | relative_url }}">翻阅咖啡馆日志 <span aria-hidden="true">→</span></a>
      <a class="snail-cafe-text-link" href="{{ '/snail-cafe/lab/' | relative_url }}">走进量化实验室</a>
    </div>
  </div>
  <figure class="snail-cafe-home-hero__illustration">
    <svg viewBox="0 0 520 390" role="img" aria-labelledby="cafe-illustration-title cafe-illustration-desc">
      <title id="cafe-illustration-title">阳光下的一杯咖啡与一只蜗牛</title>
      <desc id="cafe-illustration-desc">暖纸色桌面上放着一杯咖啡，杯碟旁是一只背着圆润壳纹的蜗牛，象征缓慢而持续的记录。</desc>
      <circle class="cafe-illustration__sun" cx="402" cy="82" r="42"></circle>
      <path class="cafe-illustration__ray" d="M402 18v18m0 92v18m-64-64h18m92 0h18m-110-46 13 13m66 66 13 13m0-92-13 13m-66 66-13 13"></path>
      <ellipse class="cafe-illustration__saucer" cx="225" cy="296" rx="151" ry="31"></ellipse>
      <path class="cafe-illustration__cup" d="M116 138h203v91c0 51-37 79-101 79s-102-28-102-79v-91Z"></path>
      <path class="cafe-illustration__cup-handle" d="M319 163h27c43 0 48 69 5 82-11 4-22 4-32 3"></path>
      <ellipse class="cafe-illustration__coffee" cx="217" cy="140" rx="101" ry="25"></ellipse>
      <path class="cafe-illustration__steam" d="M178 105c-22-26 22-34 0-62m50 62c-22-26 22-34 0-62m50 62c-22-26 22-34 0-62"></path>
      <path class="cafe-illustration__snail" d="M343 305c19-21 40-20 59-5 13 10 31 12 57 3m-77-5-2-25m23 28 4-31m-29 4-8-7m39 4 7-8"></path>
      <circle class="cafe-illustration__shell" cx="382" cy="267" r="43"></circle>
      <path class="cafe-illustration__spiral" d="M382 244a23 23 0 1 0 23 23c0-10-7-15-15-15-10 0-15 7-15 14 0 5 4 8 9 8"></path>
      <path class="cafe-illustration__ground" d="M54 330h412"></path>
    </svg>
    <figcaption>投资 · 自由职业 · 哲学 · 学习</figcaption>
  </figure>
</section>

<section class="snail-cafe-topics solarpunk-shell" aria-labelledby="cafe-topics-title">
  <header class="snail-cafe-section-heading">
    <p class="snail-cafe-kicker">01 / FOUR TABLES</p>
    <h2 id="cafe-topics-title">在这里，慢慢记录</h2>
  </header>
  <div class="snail-cafe-topic-grid">
    <article><span>01</span><h3>投资笔记</h3><p>自下而上的研究、资产配置、风控节奏。站在时间的朋友一侧。</p></article>
    <article><span>02</span><h3>自由职业生活</h3><p>从项目到产品，从习惯到系统，用独立的方式创造价值。</p></article>
    <article><span>03</span><h3>哲学感悟</h3><p>在不确定中寻找秩序，写下思考，也接受更新后的答案。</p></article>
    <article><span>04</span><h3>学习日志</h3><p>学习方法、读书卡片和技能拆解，持续精炼知识树。</p></article>
  </div>
</section>

<section class="snail-cafe-latest solarpunk-shell" aria-labelledby="cafe-latest-title">
  <header class="snail-cafe-section-heading snail-cafe-section-heading--row">
    <div><p class="snail-cafe-kicker">02 / JOURNAL</p><h2 id="cafe-latest-title">最新咖啡馆日志</h2></div>
    <a class="snail-cafe-text-link" href="{{ '/snail-cafe/blog/' | relative_url }}">查看全部日志 <span aria-hidden="true">→</span></a>
  </header>
  <ol class="snail-cafe-post-list">
    {% for post in site.posts limit: 6 %}
      {% include snail-cafe-post-list-item.html post=post %}
    {% endfor %}
  </ol>
</section>

<section class="snail-cafe-lab" aria-labelledby="cafe-lab-title">
  <div class="solarpunk-shell">
    <header class="snail-cafe-section-heading">
      <p class="snail-cafe-kicker">03 / QUANT LAB</p>
      <h2 id="cafe-lab-title">量化实验室</h2>
      <p>把观察写成指标，把指标交给数据检验。</p>
    </header>
    <div class="snail-cafe-lab-grid">
      <a href="{{ '/snail-cafe/lab/momentum-rotation/' | relative_url }}">
        <svg viewBox="0 0 32 32" aria-hidden="true"><path d="M4 26V6m0 20h24M7 22l6-7 5 3 8-10"></path><path d="M20 8h6v6"></path></svg>
        <span><strong>动量轮动</strong><small>聚焦 21-24 个交易日的动量表现，快速定位强势标的。</small></span><b aria-hidden="true">↗</b>
      </a>
      <a href="{{ '/snail-cafe/lab/nav-chart/' | relative_url }}">
        <svg viewBox="0 0 32 32" aria-hidden="true"><path d="M4 27V5m0 22h24M7 23l5-5 4 2 5-9 5 3"></path><circle cx="7" cy="23" r="1"></circle><circle cx="12" cy="18" r="1"></circle><circle cx="16" cy="20" r="1"></circle><circle cx="21" cy="11" r="1"></circle><circle cx="26" cy="14" r="1"></circle></svg>
        <span><strong>净值曲线</strong><small>策略净值与主要指数对比分析，支持自定义区间与对数坐标。</small></span><b aria-hidden="true">↗</b>
      </a>
    </div>
  </div>
</section>
