---
layout: solarpunk
title: 开源模型榜单
description: 可溯源的通用大模型、向量嵌入与文档 OCR 公开基准及本地部署选型榜单。
body_class: solarpunk-benchmarks
---
{% assign track = site.data.benchmark_models.tracks.llm %}
{% assign benchmark_config = site.data.benchmark_config %}

<section class="benchmark-hero solarpunk-shell">
  <div class="benchmark-hero__copy">
    <p class="solarpunk-eyebrow">OPEN MODEL FIELD GUIDE / 01</p>
    <h1>开源模型榜单</h1>
    <p>通用与端侧大模型、向量嵌入、文档解析与 OCR 分轨对照，用公开基准与个人电脑部署门槛完成边缘智能选型。</p>
  </div>
  <dl class="benchmark-meta-strip" aria-label="榜单数据版本">
    <div>
      <dt>LIVEBENCH 2.0</dt>
      <dd>{{ site.data.benchmark_models.source_release }}</dd>
    </div>
    <div>
      <dt>LMARENA</dt>
      <dd>{{ site.data.benchmark_models.arena_webdev_release | default: site.data.benchmark_models.arena_release }}</dd>
    </div>
    <div>
      <dt>同步周期</dt>
      <dd>每周一更新</dd>
    </div>
  </dl>
</section>

<nav class="benchmark-track-tabs solarpunk-shell" aria-label="模型专项子榜" role="tablist">
  <a id="benchmark-tab-llm" href="#llm" role="tab" aria-controls="benchmark-panel-llm" aria-selected="true" data-track-tab="llm">通用与端侧大模型</a>
  <a id="benchmark-tab-embedding" href="#embedding" role="tab" aria-controls="benchmark-panel-embedding" aria-selected="false" data-track-tab="embedding">向量嵌入</a>
  <a id="benchmark-tab-ocr" href="#ocr" role="tab" aria-controls="benchmark-panel-ocr" aria-selected="false" data-track-tab="ocr">文档解析与 OCR</a>
</nav>

<section class="benchmark-section solarpunk-shell" id="benchmark-panel-llm" data-track-panel="llm" data-track-label="通用与端侧大模型" role="tabpanel" aria-labelledby="benchmark-tab-llm">
  <span id="llm" aria-hidden="true"></span>
  <div class="benchmark-toolbar" aria-label="排行榜控制">
    <div class="benchmark-views" role="group" aria-label="榜单视图">
      <button type="button" id="benchmark-mode-composite" data-view="composite" aria-pressed="true">客观综合</button>
      <button type="button" id="benchmark-mode-local" data-view="local" aria-pressed="false">本地部署</button>
      <button type="button" id="benchmark-mode-arena" data-view="arena" aria-pressed="false">人类偏好</button>
    </div>

    <div class="benchmark-filters">
      <label id="dimension-sort-wrap" for="dimension-sort">
        <span>排序维度</span>
        <select id="dimension-sort">
          <option value="composite">综合分（7 维加权）</option>
          {% for dimension in track.dimension_order %}
          <option value="{{ dimension }}">{{ track.dimension_labels[dimension] }}</option>
          {% endfor %}
        </select>
      </label>

      <label id="arena-sort-wrap" for="arena-sort" hidden>
        <span>偏好类别</span>
        <select id="arena-sort">
          <option value="arena_text">Arena 文本 Elo</option>
          <option value="arena_coding">Arena 编程 Elo</option>
          <option value="arena_webdev">Arena WebDev Elo</option>
        </select>
      </label>

      <label id="memory-filter-wrap" for="memory-filter" hidden>
        <span>总参数上限</span>
        <select id="memory-filter">
          <option value="0">全部端侧（≤ 35B）</option>
          <option value="8">≤ 8B</option>
          <option value="16">≤ 16B</option>
          <option value="32">≤ 32B</option>
          <option value="64">≤ 64B</option>
        </select>
      </label>

      <label class="benchmark-toggle" id="show-closed-wrap" for="show-closed">
        <input id="show-closed" type="checkbox" role="switch">
        <span>闭源对照</span>
      </label>
    </div>
  </div>

  <div class="benchmark-status-bar">
    <div class="benchmark-status-bar__main">
      <h2 id="ranking-title" class="visually-hidden">模型排行榜</h2>
      <p id="benchmark-status" class="benchmark-kicker" role="status" aria-live="polite">客观综合 · LiveBench 2.0 开放权重模型（闭源对照默认隐藏）</p>
      <span class="benchmark-info" id="formula-info">
        <button type="button" id="formula-info-button" aria-label="查看评分口径与公式" aria-controls="formula-popover" aria-expanded="false">i</button>
        <div class="benchmark-info__bubble" id="formula-popover" role="region" aria-label="评分公式说明" hidden>
          <strong id="formula-title">客观综合分公式（LiveBench 2.0）</strong>
          <p id="formula-body">综合分 = Σ(维度得分 × 权重) ÷ Σ(有效维度权重)。权重：{% for dimension in track.dimension_order %}{% assign weight = benchmark_config.default_weights[dimension] | times: 100 %}{{ track.dimension_labels[dimension] }} {{ weight | round }}%{% unless forloop.last %} · {% endunless %}{% endfor %}。LMArena 展示原生 Elo 与排名，不混入客观分。</p>
        </div>
      </span>
    </div>
    <p class="benchmark-mobile-hint">窄屏可左右滑动表格 →</p>
  </div>

  <div class="benchmark-table-wrap" tabindex="0" role="region" aria-label="模型成绩表，可横向滚动">
    <table class="benchmark-table" id="benchmark-table">
      <caption class="visually-hidden">LiveBench 2.0 客观分与 LMArena 原生 Elo；“—”表示缺测。</caption>
      <thead>
        <tr>
          <th scope="col" class="col-rank">#</th>
          <th scope="col" class="col-model">模型</th>
          <th scope="col" class="col-primary" id="primary-score-heading">
            <span id="primary-score-label">综合分</span>
          </th>
          {% for dimension in track.dimension_order %}
          <th scope="col" class="col-num" data-col-group="objective" data-dim-col="{{ dimension }}">{{ track.dimension_labels[dimension] }}</th>
          {% endfor %}
          <th scope="col" class="col-num" data-col-group="summary-lb" hidden>LiveBench</th>
          <th scope="col" class="col-arena" data-dim-col="arena_text">Arena 文本</th>
          <th scope="col" class="col-arena" data-dim-col="arena_coding">Arena 编程</th>
          <th scope="col" class="col-arena" data-col-group="arena-only" data-dim-col="arena_webdev" hidden>Arena WebDev</th>
          <th scope="col" class="col-spec" data-col-group="local-only" hidden>参数（总 / 激活）</th>
          <th scope="col" class="col-spec" data-col-group="local-only" hidden>官方权重</th>
          <th scope="col" class="col-source">来源</th>
        </tr>
      </thead>
      <tbody id="benchmark-rows">
        {% for model in track.models %}
        {% assign weighted_total = 0 %}
        {% assign available_weight = 0 %}
        {% for dimension in track.dimension_order %}
          {% assign score = model.scores[dimension] %}
          {% unless score == nil %}
            {% assign weight = benchmark_config.default_weights[dimension] %}
            {% assign weighted = score | times: weight %}
            {% assign weighted_total = weighted_total | plus: weighted %}
            {% assign available_weight = available_weight | plus: weight %}
          {% endunless %}
        {% endfor %}
        <tr data-model-id="{{ model.id }}" data-license="{{ model.license }}" data-tier="{{ model.deploy_tier }}">
          <td class="col-rank" data-rank>{{ forloop.index }}</td>
          <th scope="row" class="col-model">
            <span class="benchmark-model" title="{{ model.checkpoint }}">{{ model.name }}</span>
            {% if model.license == 'closed' %}
              <span class="benchmark-badge benchmark-badge--closed">闭源</span>
            {% elsif model.deploy_tier == 'local' %}
              <span class="benchmark-badge benchmark-badge--local">端侧</span>
            {% endif %}
          </th>
          <td class="col-primary" data-primary-score>
            {% if available_weight > 0 %}
              {% assign composite = weighted_total | divided_by: available_weight %}
              <strong>{{ composite | round: 1 }}</strong>
            {% else %}
              <span class="benchmark-missing">—</span>
            {% endif %}
          </td>
          {% for dimension in track.dimension_order %}
          <td class="col-num" data-col-group="objective" data-dim-col="{{ dimension }}">
            {% if model.scores[dimension] == nil %}<span class="benchmark-missing">—</span>{% else %}{{ model.scores[dimension] }}{% endif %}
          </td>
          {% endfor %}
          <td class="col-num" data-col-group="summary-lb" data-local-lb hidden>
            {% if available_weight > 0 %}
              {% assign composite = weighted_total | divided_by: available_weight %}
              {{ composite | round: 1 }}
            {% else %}
              <span class="benchmark-missing">—</span>
            {% endif %}
          </td>
          <td class="col-arena" data-dim-col="arena_text"{% if model.arena.text %} title="{{ model.arena.text.model }} · Elo {{ model.arena.text.elo }} · 第 {{ model.arena.text.rank }}/{{ model.arena.text.total }} 名"{% endif %}>
            {% if model.arena.text %}
              <span class="benchmark-elo">{{ model.arena.text.elo | round: 0 }}</span>
              <span class="benchmark-rank-tag">#{{ model.arena.text.rank }}</span>
            {% else %}
              <span class="benchmark-missing">—</span>
            {% endif %}
          </td>
          <td class="col-arena" data-dim-col="arena_coding"{% if model.arena.coding %} title="{{ model.arena.coding.model }} · Elo {{ model.arena.coding.elo }} · 第 {{ model.arena.coding.rank }}/{{ model.arena.coding.total }} 名"{% endif %}>
            {% if model.arena.coding %}
              <span class="benchmark-elo">{{ model.arena.coding.elo | round: 0 }}</span>
              <span class="benchmark-rank-tag">#{{ model.arena.coding.rank }}</span>
            {% else %}
              <span class="benchmark-missing">—</span>
            {% endif %}
          </td>
          <td class="col-arena" data-col-group="arena-only" data-dim-col="arena_webdev" hidden{% if model.arena.webdev %} title="{{ model.arena.webdev.model }} · Elo {{ model.arena.webdev.elo }} · 第 {{ model.arena.webdev.rank }}/{{ model.arena.webdev.total }} 名"{% endif %}>
            {% if model.arena.webdev %}
              <span class="benchmark-elo">{{ model.arena.webdev.elo | round: 0 }}</span>
              <span class="benchmark-rank-tag">#{{ model.arena.webdev.rank }}</span>
            {% else %}
              <span class="benchmark-missing">—</span>
            {% endif %}
          </td>
          <td class="col-spec" data-col-group="local-only" hidden{% if model.parameter_note %} title="{{ model.parameter_note }}"{% endif %}>
            {% if model.parameter_display %}
              {{ model.parameter_display }}
            {% elsif model.total_params_b %}
              {{ model.total_params_b }}B / {% if model.active_params_b %}{{ model.active_params_b }}B{% else %}—{% endif %}
            {% else %}
              <span class="benchmark-missing">—</span>
            {% endif %}
          </td>
          <td class="col-spec" data-col-group="local-only" hidden>
            {% if model.official_weights %}
              <a class="benchmark-weight-link" href="{{ model.official_weights.url }}" rel="noopener noreferrer" target="_blank">{{ model.official_weights.label }} ↗</a>
            {% else %}
              <span class="benchmark-missing">—</span>
            {% endif %}
          </td>
          <td class="col-source benchmark-source-links">
            {% for source_id in model.source_refs %}
              {% assign source = track.sources[source_id] %}
              <a href="{{ source.url }}" rel="noopener noreferrer" target="_blank" aria-label="{{ model.name }} 来源：{{ source.name }}（新窗口）">{% if source_id == 'livebench' %}LB{% else %}Arena{% endif %} ↗</a>
            {% endfor %}
          </td>
        </tr>
        {% endfor %}
        <tr id="benchmark-empty-row" hidden>
          <td colspan="14" class="benchmark-empty">当前筛选条件下暂无匹配模型。</td>
        </tr>
      </tbody>
    </table>
  </div>
  {% include benchmark-practice-link.html track_id="llm" label="通用与端侧大模型" %}
  <noscript><p class="benchmark-notes">当前为无 JavaScript 静态兜底表，按数据文件顺序展示全部模型客观综合分与原生 Arena Elo；切换视图与筛选需启用 JavaScript。</p></noscript>
</section>

{% include benchmark-specialist.html track_id="embedding" label="向量嵌入" %}
{% include benchmark-specialist.html track_id="ocr" label="文档解析与 OCR" %}

<script type="application/json" id="benchmark-data">{{ site.data.benchmark_models | jsonify }}</script>
<script type="application/json" id="benchmark-config">{{ site.data.benchmark_config | jsonify }}</script>
<script src="/assets/js/benchmark-core.js" defer></script>
<script src="/assets/js/benchmarks.js" defer></script>
