---
layout: solarpunk
title: SolarPunkAI
description: SolarPunkAI 的开放个人 AI 宣言与可复用工程方案。
---
<section class="solarpunk-hero solarpunk-shell" aria-labelledby="hero-title">
  <div class="solarpunk-hero__copy">
    <p class="solarpunk-kicker"><span aria-hidden="true"></span> 一份面向普通人的个人 AI 宣言</p>
    <h1 id="hero-title">让个人 AI，<br>像阳光一样<br><em>触手可及。</em></h1>
    <p class="solarpunk-hero__lead">不是另一座需要迁入住进的围墙花园，而是一间向你敞开的工坊。用开放的数据、协议与工具，搭建真正属于自己的 AI。</p>
    <div class="solarpunk-hero__actions">
      <a class="solarpunk-button" href="#solutions">走进工程方案 <span aria-hidden="true">↓</span></a>
      <a class="solarpunk-text-link" href="#manifesto">先读我们的主张 <span aria-hidden="true">→</span></a>
    </div>
    <ul class="solarpunk-hero__notes" aria-label="方案特征">
      <li>本地优先</li>
      <li>开放可替换</li>
      <li>公开可复现</li>
    </ul>
  </div>

  <figure class="solarpunk-architecture">
    <figcaption class="solarpunk-architecture__caption">
      <span>THE OPEN WORKSHOP</span>
      <span>每一层，都可替换</span>
    </figcaption>
    <svg id="open-architecture" viewBox="0 0 600 540" role="img" aria-labelledby="architecture-title architecture-description">
      <title id="architecture-title">SolarPunkAI 分层开放架构</title>
      <desc id="architecture-description">一座阳光照进的开放工坊，从下到上依次是数据与记忆、协议与工具、智能与模型、体验与界面四层，每层都能独立替换。</desc>
      <circle class="architecture-halo" cx="300" cy="280" r="246"></circle>
      <g class="architecture-sun" aria-hidden="true">
        <circle cx="474" cy="74" r="24"></circle>
        <path d="M474 30v14M474 104v14M430 74h14M504 74h14M443 43l10 10M495 95l10 10M505 43l-10 10M453 95l-10 10"></path>
      </g>
      <path class="architecture-house" d="M88 474V204C88 95 184 62 300 62s212 33 212 142v270"></path>
      <path class="architecture-ground" d="M54 474h492"></path>

      <g class="architecture-layer architecture-layer--experience">
        <rect x="130" y="130" width="340" height="70" rx="14"></rect>
        <text class="architecture-layer__number" x="154" y="158">04</text>
        <text class="architecture-layer__title" x="198" y="160">体验与界面</text>
        <text class="architecture-layer__meta" x="198" y="181">WEB · CLI · 开放入口</text>
        <path class="architecture-leaf" d="M421 172c-22-4-28-18-24-29 17 1 27 10 24 29Zm2 0c4-19 15-26 28-25 0 15-10 24-28 25Z"></path>
      </g>
      <g class="architecture-layer architecture-layer--intelligence">
        <rect x="112" y="218" width="376" height="70" rx="14"></rect>
        <text class="architecture-layer__number" x="138" y="246">03</text>
        <text class="architecture-layer__title" x="184" y="248">智能与模型</text>
        <text class="architecture-layer__meta" x="184" y="269">本地推理 · 云端 API · 自由换挡</text>
        <circle class="architecture-node" cx="445" cy="253" r="7"></circle>
        <circle class="architecture-node" cx="463" cy="242" r="4"></circle>
      </g>
      <g class="architecture-layer architecture-layer--protocol">
        <rect x="130" y="306" width="340" height="70" rx="14"></rect>
        <text class="architecture-layer__number" x="154" y="334">02</text>
        <text class="architecture-layer__title" x="198" y="336">协议与工具</text>
        <text class="architecture-layer__meta" x="198" y="357">开放连接 · 文本技能 · 按需加载</text>
        <path class="architecture-tool" d="M421 327h30v30h-30zM428 334h16v16h-16z"></path>
      </g>
      <g class="architecture-layer architecture-layer--data">
        <rect x="104" y="394" width="392" height="70" rx="14"></rect>
        <text class="architecture-layer__number" x="130" y="422">01</text>
        <text class="architecture-layer__title" x="176" y="424">数据与记忆</text>
        <text class="architecture-layer__meta" x="176" y="445">本地文件 · 开放格式 · 随时带走</text>
        <path class="architecture-book" d="M438 415h30v30h-30zM444 415v30M453 415v30"></path>
      </g>
    </svg>
    <figcaption class="solarpunk-architecture__footnote">从数据到界面，不以单一厂商为轴心。</figcaption>
  </figure>
</section>

<section id="manifesto" class="solarpunk-section solarpunk-shell" aria-labelledby="manifesto-title">
  <header class="solarpunk-section__header">
    <p class="solarpunk-section__index">01 / MANIFESTO</p>
    <h2 id="manifesto-title">技术应当扩大人的选择，<br>而不是替人做决定。</h2>
    <p>我们相信，个人 AI 的价值不在于拥有多少功能，而在于它能否融入你的生活，又能否在你想离开时体面地告别。</p>
  </header>
  <div class="solarpunk-principles">
    <div class="solarpunk-principles__intro">
      <p class="solarpunk-kicker">OUR PRINCIPLES</p>
      <h3>五条不轻易妥协的主张</h3>
      <p>从一台普通电脑出发，到一套能长期陪伴你的个人系统。</p>
    </div>
    <ol class="solarpunk-principles__list">
      <li>
        <span class="solarpunk-principles__number">01</span>
        <div><h4>低门槛普惠</h4><p>从普通设备、清晰文档和可负担的运行成本开始，不让高配置与专业知识成为使用个人 AI 的门票。</p></div>
      </li>
      <li>
        <span class="solarpunk-principles__number">02</span>
        <div><h4>数字退出权</h4><p>你随时可以离开任意一家厂商，不丢失历史数据与基本工作能力。本地开放格式、开放协议和无强制账号绑定，是这项权利的日常形态。</p></div>
      </li>
      <li>
        <span class="solarpunk-principles__number">03</span>
        <div><h4>尊重自主选择</h4><p>本地或云端、开源或商用，都应由你按任务、网络与预算决定。系统提供清楚的选项，而不是替用户站队。</p></div>
      </li>
      <li>
        <span class="solarpunk-principles__number">04</span>
        <div><h4>任务成功优先于口号</h4><p>以真实任务是否完成来评价工具，而不是以技术纯度或演示效果论高下。能稳定解决问题，才值得留在工作流里。</p></div>
      </li>
      <li>
        <span class="solarpunk-principles__number">05</span>
        <div><h4>公开实证与复用优先</h4><p>公开测试方法、失败记录和适用边界，让下一个人能复现、能质疑，也能直接复用已经走通的方案。</p></div>
      </li>
    </ol>
  </div>
</section>

<section id="solutions" class="solarpunk-section solarpunk-solutions" aria-labelledby="solutions-title">
  <div class="solarpunk-shell">
    <header class="solarpunk-section__header solarpunk-section__header--row">
      <div>
        <p class="solarpunk-section__index">02 / ENGINEERING NOTES</p>
        <h2 id="solutions-title">工程上的解决方案</h2>
      </div>
      <p>不按封闭产品的边界组织，而按可以独立替换的技术层沉淀。每篇方案都从一个真实问题出发。</p>
    </header>
    <div class="solarpunk-solution-grid">
      {% assign solution_docs = site.solarpunk | sort: 'order' %}
      {% for doc in solution_docs %}
        <article class="solarpunk-solution-card">
          <a href="{{ doc.url | relative_url }}" aria-label="阅读方案：{{ doc.title }}">
            <div class="solarpunk-solution-card__meta">
              <span>{{ doc.category }}</span>
              <span>方案 {{ doc.order }}</span>
            </div>
            <h3>{{ doc.title }}</h3>
            <p>{{ doc.summary }}</p>
            <span class="solarpunk-solution-card__link">进入这间工坊 <span aria-hidden="true">↗</span></span>
          </a>
        </article>
      {% endfor %}
    </div>
  </div>
</section>

<section id="boundaries" class="solarpunk-section solarpunk-shell" aria-labelledby="boundaries-title">
  <header class="solarpunk-section__header">
    <p class="solarpunk-section__index">03 / HONEST BOUNDARIES</p>
    <h2 id="boundaries-title">我们不是什么</h2>
    <p>开放不等于正确，本地也不自动等于安全。把这些边界说清楚，和描绘愿景同样重要。</p>
  </header>
  <div class="solarpunk-boundaries">
    <article>
      <span>01</span>
      <h3>不反商业闭源</h3>
      <p>商业模型与闭源工具可以是合适的选择。我们反对的是被单一供应商锁死，而不是某一种商业模式。</p>
    </article>
    <article>
      <span>02</span>
      <h3>不是中心化托管云</h3>
      <p>不要求你把账号、数据和记忆交给另一个中心服务。我们提供可自建的方案，也允许你按任务选择云服务。</p>
    </article>
    <article>
      <span>03</span>
      <h3>不承诺绝对安全</h3>
      <p>本地运行不是天然的安全沙箱。权限、密钥、备份与供应链风险，都需要明确配置和持续验证。</p>
    </article>
  </div>
  <p class="solarpunk-boundaries__closing">不把理念包装成万能答案，把每一处可验证的改变做扎实。</p>
</section>
