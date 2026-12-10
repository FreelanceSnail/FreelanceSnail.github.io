---
layout: solarpunk
title: SolarPunkAI
description: SolarPunkAI 的三项本地工程实践、开源模型榜单与核心宣言。
---

<section class="solarpunk-hero solarpunk-shell">
  <div class="solarpunk-hero__copy">
    <p class="solarpunk-eyebrow">SOLARPUNK AI / FIELD STATION 01</p>
    <h1>太阳朋克 AI</h1>
    <div class="solarpunk-hero__definitions">
      <section aria-labelledby="what-is-solarpunk">
        <h2 id="what-is-solarpunk">什么是太阳朋克</h2>
        <p>一种面向未来的想象与实践：让技术修复生态、让能源服务社区，也让每个人都能参与建设可持续的生活。</p>
      </section>
      <section aria-labelledby="what-is-solarpunk-ai">
        <h2 id="what-is-solarpunk-ai">什么是太阳朋克 AI</h2>
        <p>把这套愿景落到人工智能：以开放、可控、可复用的工具增强人的创造力，而不是让人让渡判断与选择。</p>
      </section>
    </div>
    <div class="solarpunk-hero__actions">
      <a class="solarpunk-button" href="/benchmarks/">
        查看开源模型榜单 <span aria-hidden="true">↗</span>
      </a>
      <a class="solarpunk-text-link" href="#practices">
        进入工程与实践 <span aria-hidden="true">↓</span>
      </a>
    </div>
  </div>

  <figure class="solarpunk-greenhouse">
    <div class="solarpunk-greenhouse__plate" aria-hidden="true">
      <span>SP-AI / BIO-COMPUTE UNIT</span>
      <span class="solarpunk-greenhouse__status"><i></i> SYMBIOSIS</span>
    </div>
    <svg id="greenhouse-computer" viewBox="0 0 620 520" role="img" aria-labelledby="greenhouse-title greenhouse-description" xmlns="http://www.w3.org/2000/svg">
      <title id="greenhouse-title">复古温室主机：植物与电路共生</title>
      <desc id="greenhouse-description">一座手绘线稿温室里，老式计算机与生长中的植物共享阳光；藤蔓沿着电路延伸，屏幕中的幼苗由线路连接。</desc>
      <defs>
        <pattern id="greenhouse-grid" width="22" height="22" patternUnits="userSpaceOnUse">
          <circle cx="1.5" cy="1.5" r="1" fill="#165B40" opacity="0.13"/>
        </pattern>
      </defs>
      <rect x="1.5" y="1.5" width="617" height="517" fill="url(#greenhouse-grid)"/>
      <g class="greenhouse__sun">
        <circle cx="493" cy="88" r="31"/>
        <path d="M493 39v-14m0 126v-14m49-49h14m-126 0h14m76-36 10-10m-89 89 10-10m74 0 10 10M441 52l10 10"/>
      </g>
      <g class="greenhouse__frame">
        <path d="M66 433V184L292 69l249 112v252Z"/>
        <path d="M48 190 292 59l269 126M292 69v364M66 184h475M66 433h475"/>
        <path d="m144 145 0 288m296-288v288M66 286h475M66 371h475" opacity="0.55"/>
        <path d="m144 145 148 141 149-141M144 433l148-147 149 147" opacity="0.35"/>
      </g>
      <g class="greenhouse__glass">
        <path d="m84 197 42-21v93H84Zm360-20 77 36v58h-77ZM84 303h42v50H84Zm360 0h77v50h-77Z"/>
      </g>
      <g class="greenhouse__circuit">
        <path d="M84 338h47v-39h38m282 2h40v-46h30M83 385h64v-31h27m282 0h43v37h35"/>
        <circle cx="84" cy="338" r="4"/><circle cx="169" cy="299" r="4"/>
        <circle cx="521" cy="255" r="4"/><circle cx="83" cy="385" r="4"/>
        <circle cx="534" cy="391" r="4"/>
      </g>
      <g class="greenhouse__plant greenhouse__plant--left">
        <path d="M133 415c-5-65 2-111 30-153m-29 112c-20-26-31-50-30-73m39 37c19-24 28-47 26-69"/>
        <path d="M106 307c-28 2-43-11-45-39 29-1 44 12 45 39Zm45-18c-4-27 8-44 35-51 5 26-7 44-35 51Zm-19 65c-28 4-47-8-55-36 28-5 47 7 55 36Zm18-35c2-27 17-42 44-43-1 27-16 42-44 43Z"/>
        <path d="m92 417 10-47h57l13 47Z"/>
      </g>
      <g class="greenhouse__plant greenhouse__plant--right">
        <path d="M482 418c5-58-3-103-24-142m22 95c21-20 34-42 37-66m-44 25c-15-20-22-42-20-64"/>
        <path d="M514 310c28-1 45-15 49-42-28 0-45 14-49 42Zm-48-21c7-26-3-45-29-55-8 25 2 44 29 55Zm11 64c27 6 47-4 57-31-27-7-47 3-57 31Zm-16-38c0-27-14-44-40-48-1 27 13 43 40 48Z"/>
        <path d="m443 418 9-48h59l12 48Z"/>
      </g>
      <g class="greenhouse__computer">
        <path class="greenhouse__computer-case" d="m194 216 237 2 8 183-249-2Z"/>
        <path class="greenhouse__computer-top" d="m207 201 213 1 11 16-237-2Z"/>
        <rect class="greenhouse__screen" x="216" y="241" width="148" height="103" rx="3"/>
        <g class="greenhouse__screen-sprout">
          <path d="M290 325v-45m0 22c-17 0-27-9-29-25 18 0 28 8 29 25Zm0-11c16 0 26-8 29-23-17 0-27 8-29 23Z"/>
          <path d="M243 325h94m-94-57h20m57 0h20M243 260v-8m94 74v9"/>
          <circle cx="243" cy="252" r="2.5"/><circle cx="337" cy="335" r="2.5"/>
        </g>
        <g class="greenhouse__controls">
          <circle cx="394" cy="253" r="11"/><circle cx="394" cy="291" r="11"/>
          <path d="M382 328h24m-24 10h24"/>
        </g>
        <path class="greenhouse__keyboard" d="m213 407 204 1 27 35-254-1Z"/>
        <path d="m229 417 176 1m-160 10h158m-143-11-5 10m30-10-3 10m29-10-1 10m29-10 2 10m27-10 4 10" opacity="0.55"/>
      </g>
      <g class="greenhouse__vine">
        <path d="M165 252c24 5 32 22 29 50m258-66c-21 8-25 24-21 48"/>
        <circle cx="194" cy="302" r="4"/><circle cx="431" cy="284" r="4"/>
      </g>
      <path class="greenhouse__ground" d="M43 454c143-7 341-5 531 0M86 470h442"/>
    </svg>
    <figcaption>
      <span>BIO-COMPUTE / 01</span>
      复古温室主机 · 植物与电路共生
    </figcaption>
  </figure>
</section>

<section class="solarpunk-section solarpunk-shell" id="manifesto">
  <div class="solarpunk-section__header solarpunk-section__header--row">
    <div>
      <p class="solarpunk-eyebrow">CORE PRINCIPLES / 03</p>
      <h2>核心主张</h2>
    </div>
    <p>技术是工具，人才是目的。三项原则约束每一次选择，也检验每一个公开实践。</p>
  </div>
  <ol class="solarpunk-principles__list">
    <li>
      <span class="solarpunk-principles__index">01</span>
      <div class="solarpunk-principles__reading" role="img" aria-label="状态：以人为本"><i></i> AI FOR HUMAN</div>
      <h3>AI 以人为本</h3>
      <p>AI 应当扩展人的能力、尊严与创造空间，而不是用自动化替代人的主体性。</p>
    </li>
    <li>
      <span class="solarpunk-principles__index">02</span>
      <div class="solarpunk-principles__reading" role="img" aria-label="状态：数字自决"><i></i> DIGITAL SELF-DETERMINATION</div>
      <h3>数字自决权</h3>
      <p>个人能够掌握数据、选择工具、理解系统，并随时迁移或退出，而不被平台锁定。</p>
    </li>
    <li>
      <span class="solarpunk-principles__index">03</span>
      <div class="solarpunk-principles__reading" role="img" aria-label="状态：分层智能"><i></i> LAYERED INTELLIGENCE</div>
      <h3>分层智能</h3>
      <p>让本地小模型、个人知识库与云端能力各就其位，在成本、隐私与能力之间保持清醒取舍。</p>
    </li>
  </ol>
</section>

{% include benchmark-preview.html %}

<section class="solarpunk-section solarpunk-section--tinted" id="practices">
  <div class="solarpunk-shell">
    <div class="solarpunk-section__header solarpunk-section__header--row">
      <div>
        <p class="solarpunk-eyebrow">ENGINEERING &amp; PRACTICE / OPEN DOCS</p>
        <h2>工程与实践</h2>
      </div>
      <p>围绕个人本地 AI、开源组件与可复用工程，把抽象主张变成可以检查、运行和接续的实践。</p>
    </div>
    <div class="solarpunk-practice-grid">
      {% assign sorted_documents = site.solarpunk | sort: "order" %}
      {% for document in sorted_documents %}
      <article class="solarpunk-practice-card">
        <div class="solarpunk-practice-card__topline">
          <span>{{ document.category }}</span>
          <span aria-hidden="true">↗</span>
        </div>
        <span class="solarpunk-practice-card__status">{{ document.status }}</span>
        <p class="solarpunk-practice-card__pillar">CORE PILLAR / {{ document.pillar }}</p>
        <h3><a href="{{ document.url | relative_url }}">{{ document.title }} <span aria-hidden="true">→</span></a></h3>
        <p>{{ document.summary }}</p>
        <ul class="solarpunk-practice-card__highlights" aria-label="实践要点">
          {% for highlight in document.highlights %}
          <li>{{ highlight }}</li>
          {% endfor %}
        </ul>
        <div class="solarpunk-practice-card__actions">
          <a class="solarpunk-practice-card__benchmark" href="{{ '/benchmarks/' | relative_url }}#{{ document.benchmark_tab }}">
            <span>对应子榜</span>
            {% case document.benchmark_tab %}
            {% when "llm" %}通用与端侧大模型
            {% when "embedding" %}向量嵌入
            {% when "ocr" %}文档解析与 OCR
            {% endcase %}
            <span aria-hidden="true">↗</span>
          </a>
        </div>
      </article>
      {% endfor %}
    </div>
  </div>
</section>
