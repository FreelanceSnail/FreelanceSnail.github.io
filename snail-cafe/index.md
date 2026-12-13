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
      <a class="snail-cafe-text-link" href="{{ '/snail-cafe/about/' | relative_url }}">关于蜗牛咖啡馆</a>
    </div>
  </div>
  <figure class="snail-cafe-home-hero__illustration">
    <svg viewBox="0 0 520 400" role="img" aria-labelledby="cafe-illustration-title cafe-illustration-desc" xmlns="http://www.w3.org/2000/svg">
      <title id="cafe-illustration-title">阳光下的一杯咖啡与一只蜗牛</title>
      <desc id="cafe-illustration-desc">暖日光窗拱下，手作陶瓷咖啡杯升起柔和热气，旁侧一只几何螺旋壳纹的蜗牛在石质桌面上缓缓前行。</desc>
      <defs>
        <radialGradient id="cafe-warm-glow" cx="74%" cy="18%" r="68%">
          <stop offset="0%" stop-color="#FDE68A" stop-opacity="0.58"/>
          <stop offset="48%" stop-color="#F7EFE0" stop-opacity="0.72"/>
          <stop offset="100%" stop-color="#F3ECDC" stop-opacity="0.2"/>
        </radialGradient>
        <linearGradient id="cafe-cup-body" x1="0%" y1="0%" x2="100%" y2="0%">
          <stop offset="0%" stop-color="#FFFFFF"/>
          <stop offset="52%" stop-color="#F7F1E3"/>
          <stop offset="100%" stop-color="#E3D7BE"/>
        </linearGradient>
        <linearGradient id="cafe-shell-grad" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#D1E4D8"/>
          <stop offset="100%" stop-color="#8BB39C"/>
        </linearGradient>
        <linearGradient id="cafe-sun-beam" x1="80%" y1="0%" x2="25%" y2="90%">
          <stop offset="0%" stop-color="#F59E0B" stop-opacity="0.16"/>
          <stop offset="100%" stop-color="#F59E0B" stop-opacity="0"/>
        </linearGradient>
      </defs>
      <!-- Arched Quiet Window Backdrop -->
      <path d="M 48 342 V 188 C 48 84, 144 26, 260 26 C 376 26, 472 84, 472 188 V 342 Z" fill="url(#cafe-warm-glow)" stroke="#165B40" stroke-opacity="0.18" stroke-width="1.2"/>
      <path d="M 62 342 V 190 C 62 94, 150 40, 260 40 C 370 40, 458 94, 458 190 V 342" fill="none" stroke="#165B40" stroke-opacity="0.12" stroke-width="1"/>
      <polygon points="364,46 438,94 256,340 162,340" fill="url(#cafe-sun-beam)"/>

      <!-- Soft Architectural Sun Disc -->
      <circle cx="384" cy="100" r="34" fill="#FDE68A" opacity="0.55"/>
      <circle cx="384" cy="100" r="22" fill="#FFFBEB"/>
      <circle cx="384" cy="100" r="44" fill="none" stroke="#D97706" stroke-opacity="0.22" stroke-width="1" stroke-dasharray="3 4"/>

      <!-- Ceramic Saucer & Soft Ground Shadow -->
      <ellipse cx="212" cy="316" rx="124" ry="18" fill="#14221B" opacity="0.06"/>
      <ellipse cx="210" cy="306" rx="116" ry="20" fill="#ECE3CE" stroke="#165B40" stroke-opacity="0.28" stroke-width="1.3"/>
      <ellipse cx="210" cy="303" rx="84" ry="12" fill="#E0D5BC" opacity="0.65"/>

      <!-- Minimalist Ceramic Coffee Cup -->
      <path d="M 284 188 C 322 188, 328 248, 282 258" fill="none" stroke="#165B40" stroke-width="7" stroke-linecap="round"/>
      <path d="M 284 188 C 322 188, 328 248, 282 258" fill="none" stroke="#F7F1E3" stroke-width="3.6" stroke-linecap="round"/>
      <path d="M 134 166 H 286 V 242 C 286 284, 254 304, 210 304 C 166 304, 134 284, 134 242 Z" fill="url(#cafe-cup-body)" stroke="#165B40" stroke-opacity="0.48" stroke-width="1.4"/>
      <ellipse cx="210" cy="166" rx="76" ry="16" fill="#FDFBF4" stroke="#165B40" stroke-opacity="0.45" stroke-width="1.3"/>
      <ellipse cx="210" cy="168" rx="66" ry="12" fill="#8C531E" opacity="0.82"/>
      <ellipse cx="204" cy="166" rx="46" ry="6" fill="#C4823B" opacity="0.45"/>

      <!-- Delicate Rising Steam Curves -->
      <g fill="none" stroke="#D97706" stroke-opacity="0.45" stroke-width="1.5" stroke-linecap="round">
        <path d="M 184 142 C 174 124, 196 108, 184 86"/>
        <path d="M 210 136 C 200 116, 224 98, 212 72"/>
        <path d="M 236 142 C 226 124, 248 108, 236 86"/>
      </g>

      <!-- Sculpted Nautilus-Shell Snail -->
      <g>
        <ellipse cx="386" cy="322" rx="64" ry="8" fill="#14221B" opacity="0.07"/>
        <!-- Snail Body -->
        <path d="M 326 318 C 344 302, 376 300, 404 306 C 420 310, 438 308, 448 298 C 452 294, 456 298, 452 308 C 446 320, 424 322, 396 322 H 332 C 324 322, 322 321, 326 318 Z" fill="#E8DFC8" stroke="#165B40" stroke-width="1.5" stroke-linejoin="round"/>
        <!-- Delicate Antennae -->
        <path d="M 434 304 L 444 282 M 441 302 L 456 286" fill="none" stroke="#165B40" stroke-width="1.4" stroke-linecap="round"/>
        <circle cx="445" cy="281" r="2.2" fill="#D97706"/>
        <circle cx="457" cy="285" r="2.2" fill="#D97706"/>
        <!-- Geometric Golden-Ratio Spiral Shell -->
        <circle cx="378" cy="276" r="38" fill="url(#cafe-shell-grad)" stroke="#165B40" stroke-width="1.6"/>
        <path d="M 378 247 A 29 29 0 1 0 407 276 A 21 21 0 1 0 386 297 A 13 13 0 1 0 373 284 A 7 7 0 1 0 380 277" fill="none" stroke="#165B40" stroke-width="1.5" stroke-linecap="round"/>
        <circle cx="378" cy="276" r="3" fill="#D97706"/>
      </g>

      <!-- Architectural Desk Horizon Line -->
      <line x1="36" y1="342" x2="484" y2="342" stroke="#165B40" stroke-opacity="0.34" stroke-width="1.4" stroke-linecap="round"/>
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
