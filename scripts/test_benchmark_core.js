#!/usr/bin/env node
'use strict';

const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const core = require('../assets/js/benchmark-core.js');

const weights = {
  long_agentic: 0.20,
  reasoning: 0.15,
  coding: 0.20,
  browser: 0.10,
  data_analysis: 0.10,
  research: 0.15,
  design: 0.10,
};

// 1. Missing dimensions are excluded from numerator and denominator.
assert.deepStrictEqual(
  core.weightedScore(
    {
      long_agentic: 80,
      reasoning: 60,
      coding: 40,
      browser: null,
      data_analysis: 100,
      research: null,
      design: 80,
    },
    weights,
  ),
  { score: 68, coveredDimensions: 5, totalDimensions: 7, availableWeight: 0.75 },
);

// 2. Closed frontier gap & retention calculation.
assert.deepStrictEqual(core.compareWithBenchmark(72, 90), {
  absoluteGap: 18,
  retentionPercent: 80,
});
assert.deepStrictEqual(core.compareWithBenchmark(null, 90), {
  absoluteGap: null,
  retentionPercent: null,
});

// 3. Local deployment excludes cluster/closed models and prevents weak tiny models from topping useful edge models.
const refs = { livebench: 88, arenaText: 1512, arenaCoding: 1558 };
const tinyToy = core.localDeploymentScore(
  { id: 'tiny', license: 'open', deploy_tier: 'local', total_params_b: 4, active_params_b: 4, arena: { text: null, coding: null } },
  26.4, // 30% frontier retention
  refs,
);
const practicalEdge = core.localDeploymentScore(
  { id: 'edge', license: 'open', deploy_tier: 'local', total_params_b: 16, active_params_b: 4, arena: { text: null, coding: null } },
  61.6, // 70% frontier retention
  refs,
);
assert.ok(practicalEdge > tinyToy, 'Lightness must not let a tiny weak model outrank a practical edge model');

assert.equal(
  core.localDeploymentScore(
    { id: 'cluster-giant', license: 'open', deploy_tier: 'cluster', total_params_b: 2800, active_params_b: 104, arena: { text: null, coding: null } },
    75,
    refs,
  ),
  null,
  'Datacenter cluster models must not receive a consumer local deployment score',
);
assert.equal(
  core.localDeploymentScore(
    { id: 'closed-ref', license: 'closed', deploy_tier: 'cloud', total_params_b: null, active_params_b: null, arena: { text: null, coding: null } },
    90,
    refs,
  ),
  null,
);

// 4. Parameter budget filtering.
const budgetModels = [
  { id: 'm-4b', license: 'open', total_params_b: 4.3 },
  { id: 'm-8b', license: 'open', total_params_b: 8 },
  { id: 'm-26b', license: 'open', total_params_b: 25.8 },
  { id: 'm-cloud', license: 'closed', total_params_b: null },
];
assert.deepStrictEqual(
  core.filterByParameterBudget(budgetModels, 8).map((m) => m.id),
  ['m-4b', 'm-8b'],
);
assert.deepStrictEqual(
  core.filterByParameterBudget(budgetModels, null).map((m) => m.id),
  ['m-4b', 'm-8b', 'm-26b', 'm-cloud'],
);

// 5. Ranking across composite, single LiveBench dim, Arena Elo, and local modes.
const dataset = JSON.parse(
  fs.readFileSync(path.join(__dirname, '../_data/benchmark_models.json'), 'utf8'),
);
const config = JSON.parse(
  fs.readFileSync(path.join(__dirname, '../_data/benchmark_config.json'), 'utf8'),
);
const allModels = dataset.tracks.llm.models;
const realRefs = core.computeFrontierReferences(allModels, config.default_weights);

const openComposite = core.rankModels(
  allModels.filter((m) => m.license === 'open'),
  config.default_weights,
  'composite',
  config.local_score,
  realRefs,
);
assert.equal(openComposite[0].id, 'deepseek-v4-1-flash', 'Pure LiveBench composite must rank DeepSeek V4.1 Flash #1 among open models');
assert.ok(Number.isFinite(openComposite[0].rankScore));

const openLocal = core.rankModels(
  allModels.filter((m) => m.license === 'open' && m.deploy_tier === 'local'),
  config.default_weights,
  'local',
  config.local_score,
  realRefs,
);
assert.equal(openLocal.length, 9);
assert.ok(openLocal.every((m) => Number.isFinite(m.rankScore)), 'Every consumer-local model must produce a finite local deployment score');
assert.ok(openLocal.every((m) => m.total_params_b <= 35), 'Local ranking must only contain consumer-local models');

const arenaCoding = core.rankModels(
  allModels.filter((m) => m.license === 'open' && m.arena.coding !== null),
  config.default_weights,
  'arena_coding',
  config.local_score,
  realRefs,
);
assert.equal(arenaCoding[0].id, 'mimo-v2-6-pro', 'Arena Coding must rank by native Elo (MiMo V2.6 Pro #1 open)');
assert.ok(arenaCoding[0].rankScore > 1500, 'Arena mode must expose native Elo rather than a fake 0-100 score');

const arenaWebdev = core.rankModels(
  allModels.filter((m) => m.license === 'open' && m.arena.webdev !== null),
  config.default_weights,
  'arena_webdev',
  config.local_score,
  realRefs,
);
assert.equal(arenaWebdev[0].id, 'kimi-k3-1-pro');
assert.ok(arenaWebdev.some((m) => m.id === 'qwen3-8-flash-next' && m.rankScore > 1600));

// 6. Custom weight sensitivity remains monotonic.
const synthetic = [
  {
    id: 'coder', license: 'open', deploy_tier: 'local', total_params_b: 8, active_params_b: 8,
    scores: { long_agentic: 0, reasoning: 0, coding: 100, browser: 0, data_analysis: 0, research: 0, design: 0 },
    arena: { text: null, coding: null },
  },
  {
    id: 'reasoner', license: 'open', deploy_tier: 'local', total_params_b: 8, active_params_b: 8,
    scores: { long_agentic: 0, reasoning: 100, coding: 0, browser: 0, data_analysis: 0, research: 0, design: 0 },
    arena: { text: null, coding: null },
  },
];
assert.equal(
  core.rankModels(synthetic, { ...weights, coding: 0.85, reasoning: 0.05 }, 'composite')[0].id,
  'coder',
);
assert.equal(
  core.rankModels(synthetic, { ...weights, coding: 0.05, reasoning: 0.85 }, 'composite')[0].id,
  'reasoner',
);

// 7. Specialist tracks rank by their own metrics and filter by local RAM without hiding closed references by default.
const specialistModels = [
  {
    id: 'embed-strong', license: 'open', min_ram_gb: 16,
    scores: { cmteb_retrieval: 80, mteb_multilingual: null },
  },
  {
    id: 'embed-light', license: 'open', min_ram_gb: 4,
    scores: { cmteb_retrieval: 60, mteb_multilingual: 80 },
  },
  {
    id: 'embed-cloud', license: 'closed', min_ram_gb: null,
    scores: { cmteb_retrieval: 90, mteb_multilingual: 90 },
  },
];
const specialistWeights = { cmteb_retrieval: 0.6, mteb_multilingual: 0.4 };
assert.equal(
  core.rankModels(specialistModels, specialistWeights, 'composite')[0].id,
  'embed-cloud',
);
assert.equal(
  core.rankModels([specialistModels[0]], specialistWeights, 'composite')[0].rankScore,
  80,
  'A missing specialist metric must not dilute the available metric',
);
assert.deepStrictEqual(
  core.rankModels(specialistModels, specialistWeights, 'cmteb_retrieval').map((model) => model.id),
  ['embed-cloud', 'embed-strong', 'embed-light'],
  'A single specialist metric sorts by that metric',
);
assert.deepStrictEqual(
  core.rankModels(specialistModels, specialistWeights, 'mteb_multilingual').map((model) => model.id),
  ['embed-cloud', 'embed-light', 'embed-strong'],
  'Missing values remain last in single-metric sorting',
);
assert.deepStrictEqual(
  core.filterByMemoryBudget(specialistModels, 8, true).map((model) => model.id),
  ['embed-light', 'embed-cloud'],
  'RAM filtering keeps deployable open models and optional closed references',
);
assert.deepStrictEqual(
  core.filterByMemoryBudget(specialistModels, 8, false).map((model) => model.id),
  ['embed-light'],
);
assert.deepStrictEqual(
  core.filterByMemoryBudget(specialistModels, 4, false).map((model) => model.id),
  ['embed-light'],
  'A model exactly at the RAM limit remains visible',
);
assert.deepStrictEqual(
  core.filterByMemoryBudget(specialistModels, null, false).map((model) => model.id),
  ['embed-strong', 'embed-light'],
  'Disabling closed references must hide closed models even when RAM limit is unrestricted',
);
assert.deepStrictEqual(
  core.filterByMemoryBudget(specialistModels, null, true).map((model) => model.id),
  ['embed-strong', 'embed-light', 'embed-cloud'],
  'Enabling closed references keeps all models when RAM limit is unrestricted',
);

// 8. Direct links resolve only the three public track ids, with query taking precedence over hash.
assert.equal(core.resolveTrackRequest('?track=embedding', '#ocr'), 'embedding');
assert.equal(core.resolveTrackRequest('', '#ocr'), 'ocr');
assert.equal(core.resolveTrackRequest('', '#benchmarks-embedding'), 'embedding');
assert.equal(core.resolveTrackRequest('?track=unknown', '#unknown'), 'llm');

console.log('benchmark-core: 8 assertion groups passed');
