(function () {
  'use strict';

  const dataElement = document.getElementById('benchmark-data');
  const configElement = document.getElementById('benchmark-config');
  const core = globalThis.SolarPunkBenchmarks;
  if (!dataElement || !configElement || !core) return;

  const data = JSON.parse(dataElement.textContent);
  const config = JSON.parse(configElement.textContent);
  const track = data.tracks.llm;
  const models = track.models;
  const weights = config.default_weights;
  const references = core.computeFrontierReferences(models, weights);

  const llmPanel = document.getElementById('benchmark-panel-llm');
  const tbody = document.getElementById('benchmark-rows');
  const emptyRow = document.getElementById('benchmark-empty-row');
  if (!llmPanel || !tbody || !emptyRow) return;
  const rowMap = new Map(
    Array.from(tbody.querySelectorAll('tr[data-model-id]')).map((row) => [row.dataset.modelId, row]),
  );

  const viewButtons = Array.from(llmPanel.querySelectorAll('[data-view]'));
  const dimensionSortWrap = document.getElementById('dimension-sort-wrap');
  const dimensionSort = document.getElementById('dimension-sort');
  const arenaSortWrap = document.getElementById('arena-sort-wrap');
  const arenaSort = document.getElementById('arena-sort');
  const memoryFilterWrap = document.getElementById('memory-filter-wrap');
  const memoryFilter = document.getElementById('memory-filter');
  const closedToggleWrap = document.getElementById('show-closed-wrap');
  const closedToggle = document.getElementById('show-closed');
  const statusEl = document.getElementById('benchmark-status');
  const primaryLabel = document.getElementById('primary-score-label');
  const formulaInfo = document.getElementById('formula-info');
  const formulaButton = document.getElementById('formula-info-button');
  const formulaPopover = document.getElementById('formula-popover');
  const formulaTitle = document.getElementById('formula-title');
  const formulaBody = document.getElementById('formula-body');

  const objectiveWeightSummary = track.dimension_order
    .map((dim) => `${track.dimension_labels[dim]} ${Math.round(weights[dim] * 100)}%`)
    .join(' · ');

  let currentView = 'composite';

  function activeMode() {
    if (currentView === 'local') return 'local';
    if (currentView === 'arena') return arenaSort.value;
    return dimensionSort.value;
  }

  function formatPrimaryScore(score, mode) {
    if (score === null || score === undefined || !Number.isFinite(score)) return null;
    if (mode.startsWith('arena_')) {
      return String(Math.round(score));
    }
    return score.toFixed(1);
  }

  function updateFormulaCopy(mode) {
    if (mode === 'local') {
      const capPct = Math.round(config.local_score.capability * 100);
      const lightPct = Math.round(config.local_score.lightweight * 100);
      formulaTitle.textContent = '本地部署分公式（仅消费级端侧模型）';
      formulaBody.textContent =
        `本地部署分 = 相对前沿能力 × ${capPct}% + 参数轻量度 × ${lightPct}%。` +
        '相对前沿能力以闭源最高分为锚点（LiveBench 客观留存率与 LMArena Bradley–Terry 相对强度），' +
        '轻量度按总参数（60%）与激活参数（40%）以 4B 为基准对数衰减；官方权重直接展示核实后的仓库文件体积。';
      return;
    }
    if (mode.startsWith('arena_')) {
      formulaTitle.textContent = 'LMArena 人类偏好口径';
      formulaBody.textContent =
        `文本/编程取自 text_style_control/latest（${data.arena_release}），` +
        `WebDev 取自 webdev/latest（${data.arena_webdev_release}），` +
        '均直接按原生 Bradley–Terry Elo 排序并标注全榜名次，不折算为百分制，也不与 LiveBench 客观分混算。';
      return;
    }
    formulaTitle.textContent = '客观综合分公式（LiveBench 2.0）';
    formulaBody.textContent =
      `综合分 = Σ(维度得分 × 权重) ÷ Σ(有效维度权重)，缺测维度自动从分母剔除。权重：${objectiveWeightSummary}。` +
      'LMArena 列仅作原生 Elo 独立参考，不参与客观综合分计算。';
  }

  function setFormulaOpen(open) {
    formulaInfo.classList.toggle('is-open', open);
    formulaPopover.hidden = !open;
    formulaButton.setAttribute('aria-expanded', String(open));
  }

  function setColumnVisibility() {
    const isObjective = currentView === 'composite';
    const isLocal = currentView === 'local';
    const isArena = currentView === 'arena';
    llmPanel.querySelectorAll('[data-col-group="objective"]').forEach((cell) => {
      cell.hidden = !isObjective;
    });
    llmPanel.querySelectorAll('[data-col-group="local-only"]').forEach((cell) => {
      cell.hidden = !isLocal;
    });
    llmPanel.querySelectorAll('[data-col-group="arena-only"]').forEach((cell) => {
      cell.hidden = !isArena;
    });
    llmPanel.querySelectorAll('[data-col-group="summary-lb"]').forEach((cell) => {
      cell.hidden = isObjective;
    });
    llmPanel.querySelectorAll('.col-primary').forEach((cell) => {
      cell.hidden = isArena;
    });
  }

  function highlightActiveColumn(mode) {
    llmPanel.querySelectorAll('[data-dim-col]').forEach((cell) => {
      cell.classList.toggle('is-active-col', cell.dataset.dimCol === mode);
    });
  }

  function render() {
    const mode = activeMode();
    const isLocal = currentView === 'local';
    const isArena = currentView === 'arena';
    const isObjective = currentView === 'composite';

    dimensionSortWrap.hidden = !isObjective;
    arenaSortWrap.hidden = !isArena;
    memoryFilterWrap.hidden = !isLocal;
    closedToggleWrap.hidden = isLocal;

    const includeClosed = !isLocal && closedToggle.checked;
    const paramLimit = isLocal ? Number(memoryFilter.value) || null : null;

    let visible;
    if (isLocal) {
      const localModels = models.filter((m) => m.license === 'open' && m.deploy_tier === 'local');
      visible = core.filterByParameterBudget(localModels, paramLimit);
    } else if (isArena) {
      visible = models.filter((m) => (
        (m.license === 'open' || includeClosed) &&
        m.arena && (m.arena.text !== null || m.arena.coding !== null || m.arena.webdev !== null)
      ));
    } else {
      visible = models.filter((m) => (
        (m.license === 'open' || includeClosed) &&
        core.weightedScore(m.scores, weights).score !== null
      ));
    }

    const ranked = core.rankModels(visible, weights, mode, config.local_score, references);
    const visibleIds = new Set(ranked.map((m) => m.id));

    const modeLabels = {
      composite: '综合分',
      local: '本地部署分',
      arena_text: '文本 Elo',
      arena_coding: '编程 Elo',
      arena_webdev: 'WebDev Elo',
      ...track.dimension_labels,
    };
    primaryLabel.textContent = modeLabels[mode];
    updateFormulaCopy(mode);
    setColumnVisibility();
    highlightActiveColumn(mode);

    ranked.forEach((model, index) => {
      const row = rowMap.get(model.id);
      row.hidden = false;
      row.classList.toggle('is-leader', index === 0);
      row.querySelector('[data-rank]').textContent = String(index + 1).padStart(2, '0');

      const scoreCell = row.querySelector('[data-primary-score]');
      const formatted = formatPrimaryScore(model.rankScore, mode);
      if (formatted === null) {
        const dash = document.createElement('span');
        dash.className = 'benchmark-missing';
        dash.textContent = '—';
        scoreCell.replaceChildren(dash);
      } else {
        const strong = document.createElement('strong');
        strong.textContent = formatted;
        scoreCell.replaceChildren(strong);
      }
      tbody.append(row);
    });

    models.forEach((model) => {
      if (!visibleIds.has(model.id)) {
        rowMap.get(model.id).hidden = true;
      }
    });

    emptyRow.hidden = ranked.length > 0;
    tbody.append(emptyRow);

    const parts = [`${ranked.length} 款模型`, modeLabels[mode]];
    if (isLocal) {
      parts.push(paramLimit ? `总参数 ≤ ${paramLimit}B` : '4B–35B 消费级端侧');
    } else if (includeClosed) {
      parts.push('含闭源对照');
    } else {
      parts.push('仅开放权重');
    }
    statusEl.textContent = parts.join(' · ');
  }

  viewButtons.forEach((button) => {
    button.addEventListener('click', () => {
      currentView = button.dataset.view;
      viewButtons.forEach((btn) => btn.setAttribute('aria-pressed', String(btn === button)));
      setFormulaOpen(false);
      render();
    });
  });

  dimensionSort.addEventListener('change', render);
  arenaSort.addEventListener('change', render);
  memoryFilter.addEventListener('change', render);
  closedToggle.addEventListener('change', render);

  formulaButton.addEventListener('click', (event) => {
    event.stopPropagation();
    setFormulaOpen(!formulaInfo.classList.contains('is-open'));
  });

  document.addEventListener('click', (event) => {
    if (!formulaInfo.classList.contains('is-open')) return;
    if (formulaInfo.contains(event.target)) return;
    setFormulaOpen(false);
  });

  document.addEventListener('keydown', (event) => {
    if (event.key !== 'Escape' || !formulaInfo.classList.contains('is-open')) return;
    setFormulaOpen(false);
    formulaButton.focus();
  });

  render();
}());

(function initSpecialistTracks() {
  const dataElement = document.getElementById("benchmark-data");
  const core = globalThis.SolarPunkBenchmarks;
  if (!dataElement || !core) return;

  const dataset = JSON.parse(dataElement.textContent);
  const tabs = Array.from(document.querySelectorAll("[data-track-tab]"));
  const panels = Array.from(document.querySelectorAll("[data-track-panel]"));

  function activateTrack(active) {
    tabs.forEach((tab) => {
      const selected = tab.dataset.trackTab === active;
      tab.setAttribute("aria-selected", String(selected));
      tab.tabIndex = selected ? 0 : -1;
    });
    panels.forEach((panel) => {
      panel.hidden = panel.dataset.trackPanel !== active;
    });
  }

  function activateFromLocation() {
    activateTrack(core.resolveTrackRequest(window.location.search, window.location.hash));
  }

  tabs.forEach((tab, index) => {
    tab.addEventListener("click", (event) => {
      event.preventDefault();
      const trackId = tab.dataset.trackTab;
      const url = new URL(window.location.href);
      url.searchParams.set("track", trackId);
      url.hash = trackId;
      window.history.pushState({ track: trackId }, "", url);
      activateTrack(trackId);
    });
    tab.addEventListener("keydown", (event) => {
      if (event.key !== "ArrowLeft" && event.key !== "ArrowRight") return;
      event.preventDefault();
      const offset = event.key === "ArrowRight" ? 1 : -1;
      const next = tabs[(index + offset + tabs.length) % tabs.length];
      next.focus();
      next.click();
    });
  });
  window.addEventListener("popstate", activateFromLocation);
  window.addEventListener("hashchange", activateFromLocation);

  panels.filter((panel) => panel.querySelector("[data-specialist-rows]")).forEach((panel) => {
    const trackId = panel.dataset.trackPanel;
    const track = dataset.tracks[trackId];

    const sortControl = panel.querySelector("[data-specialist-sort]");
    const memoryControl = panel.querySelector("[data-specialist-memory]");
    const closedControl = panel.querySelector("[data-specialist-closed]");
    const tbody = panel.querySelector("[data-specialist-rows]");
    const emptyRow = panel.querySelector("[data-specialist-empty]");
    const status = panel.querySelector(`#${trackId}-status`);
    const rows = new Map(
      Array.from(tbody.querySelectorAll("tr[data-model-id]")).map((row) => [row.dataset.modelId, row]),
    );

    function render() {
      const mode = sortControl.value;
      const ranked = core.rankModels(track.models, track.default_weights, mode);
      const memoryLimit = memoryControl.value === "0" ? null : Number(memoryControl.value);
      const filtered = core.filterByMemoryBudget(ranked, memoryLimit, closedControl.checked);
      const visibleRankById = new Map(filtered.map((model, index) => [model.id, index]));

      ranked.forEach((model) => {
        const row = rows.get(model.id);
        const visibleIndex = visibleRankById.get(model.id);
        const visible = visibleIndex !== undefined;
        row.hidden = !visible;
        row.classList.toggle("is-leader", visibleIndex === 0);
        tbody.appendChild(row);
        if (visible) {
          row.querySelector("[data-rank]").textContent = String(visibleIndex + 1).padStart(2, "0");
        }
      });
      tbody.appendChild(emptyRow);
      emptyRow.hidden = filtered.length > 0;

      panel.querySelectorAll("[data-dim-col]").forEach((cell) => {
        cell.classList.toggle("is-active-col", cell.dataset.dimCol === mode);
      });
      panel.querySelectorAll("[data-primary-label], [data-primary-score]").forEach((cell) => {
        cell.classList.toggle("is-active-col", mode === "composite");
      });
      const dimensionLabel = mode === "composite" ? "综合分（缺测归一化）" : track.dimension_labels[mode];
      status.textContent = `${panel.dataset.trackLabel} · ${dimensionLabel} · 显示 ${filtered.length}/${track.models.length} 款`;
    }

    [sortControl, memoryControl, closedControl].forEach((control) => control.addEventListener("change", render));
    render();
  });

  activateFromLocation();
}());
