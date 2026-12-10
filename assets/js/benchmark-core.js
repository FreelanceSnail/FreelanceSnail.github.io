(function (root, factory) {
  const api = factory();
  if (typeof module === 'object' && module.exports) {
    module.exports = api;
  } else {
    root.SolarPunkBenchmarks = api;
  }
}(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  'use strict';

  const DEFAULT_LOCAL_WEIGHTS = { capability: 0.75, lightweight: 0.25 };

  function clamp(value, min = 0, max = 100) {
    return Math.min(max, Math.max(min, value));
  }

  function weightedScore(scores, weights) {
    let weightedTotal = 0;
    let availableWeight = 0;
    let coveredDimensions = 0;
    const entries = Object.entries(weights);

    for (const [dimension, weight] of entries) {
      if (!Number.isFinite(weight) || weight < 0) {
        throw new RangeError(`Invalid weight for ${dimension}`);
      }
      const score = scores[dimension];
      if (score === null || score === undefined || !Number.isFinite(score)) {
        continue;
      }
      if (score < 0 || score > 100) {
        throw new RangeError(`Invalid score for ${dimension}`);
      }
      weightedTotal += score * weight;
      availableWeight += weight;
      coveredDimensions += 1;
    }

    return {
      score: availableWeight > 0 ? weightedTotal / availableWeight : null,
      coveredDimensions,
      totalDimensions: entries.length,
      availableWeight,
    };
  }

  function compareWithBenchmark(openScore, closedScore) {
    if (!Number.isFinite(openScore) || !Number.isFinite(closedScore) || closedScore <= 0) {
      return { absoluteGap: null, retentionPercent: null };
    }
    return {
      absoluteGap: closedScore - openScore,
      retentionPercent: (openScore / closedScore) * 100,
    };
  }

  function computeFrontierReferences(models, weights) {
    let livebench = null;
    let arenaText = null;
    let arenaCoding = null;

    for (const model of models) {
      if (!model.benchmark_reference) continue;
      const composite = weightedScore(model.scores, weights).score;
      if (composite !== null && (livebench === null || composite > livebench)) {
        livebench = composite;
      }
      const textElo = model.arena && model.arena.text ? model.arena.text.elo : null;
      if (Number.isFinite(textElo) && (arenaText === null || textElo > arenaText)) {
        arenaText = textElo;
      }
      const codingElo = model.arena && model.arena.coding ? model.arena.coding.elo : null;
      if (Number.isFinite(codingElo) && (arenaCoding === null || codingElo > arenaCoding)) {
        arenaCoding = codingElo;
      }
    }

    return { livebench, arenaText, arenaCoding };
  }

  function eloFrontierIndex(elo, refElo) {
    if (!Number.isFinite(elo) || !Number.isFinite(refElo) || refElo <= 0) {
      return null;
    }
    return clamp(200 / (1 + Math.pow(10, (refElo - elo) / 400)));
  }

  function localDeploymentScore(model, compositeScore, references, localWeights = DEFAULT_LOCAL_WEIGHTS) {
    if (
      model.license !== 'open' ||
      model.deploy_tier !== 'local' ||
      !Number.isFinite(model.total_params_b) || model.total_params_b <= 0 ||
      !Number.isFinite(model.active_params_b) || model.active_params_b <= 0
    ) {
      return null;
    }

    const lbRef = references && Number.isFinite(references.livebench) && references.livebench > 0
      ? references.livebench
      : 100;
    const lbIndex = Number.isFinite(compositeScore)
      ? clamp((compositeScore / lbRef) * 100)
      : null;

    const arenaParts = [];
    if (model.arena && model.arena.text && references && Number.isFinite(references.arenaText)) {
      const idx = eloFrontierIndex(model.arena.text.elo, references.arenaText);
      if (idx !== null) arenaParts.push(idx);
    }
    if (model.arena && model.arena.coding && references && Number.isFinite(references.arenaCoding)) {
      const idx = eloFrontierIndex(model.arena.coding.elo, references.arenaCoding);
      if (idx !== null) arenaParts.push(idx);
    }
    const arenaIndex = arenaParts.length > 0
      ? arenaParts.reduce((sum, v) => sum + v, 0) / arenaParts.length
      : null;

    let capability = null;
    if (lbIndex !== null && arenaIndex !== null) {
      capability = 0.6 * lbIndex + 0.4 * arenaIndex;
    } else if (lbIndex !== null) {
      capability = lbIndex;
    } else if (arenaIndex !== null) {
      capability = arenaIndex;
    }
    if (capability === null) return null;

    const weightLightness = clamp(100 - 25 * Math.log2(model.total_params_b / 4));
    const activeLightness = clamp(100 - 25 * Math.log2(model.active_params_b / 4));
    const lightness = 0.6 * weightLightness + 0.4 * activeLightness;

    return capability * localWeights.capability + lightness * localWeights.lightweight;
  }

  function filterByParameterBudget(models, parameterLimit) {
    if (parameterLimit === null || parameterLimit === undefined) {
      return models.slice();
    }
    if (!Number.isFinite(parameterLimit) || parameterLimit <= 0) {
      throw new RangeError('Parameter limit must be a positive number or null');
    }
    return models.filter((model) => (
      model.license === 'open' &&
      Number.isFinite(model.total_params_b) &&
      model.total_params_b <= parameterLimit
    ));
  }

  function resolveTrackRequest(search, hash) {
    const trackIds = ['llm', 'embedding', 'ocr'];
    const requested = new URLSearchParams(search).get('track');
    const fromHash = hash.replace(/^#(?:benchmarks-)?/, '');
    return trackIds.includes(requested)
      ? requested
      : (trackIds.includes(fromHash) ? fromHash : 'llm');
  }

  function filterByMemoryBudget(models, memoryLimit, includeClosed = false) {
    if (memoryLimit === null || memoryLimit === undefined) {
      return includeClosed
        ? models.slice()
        : models.filter((model) => model.license === 'open');
    }
    if (!Number.isFinite(memoryLimit) || memoryLimit <= 0) {
      throw new RangeError('Memory limit must be a positive number or null');
    }
    return models.filter((model) => (
      (includeClosed && model.license === 'closed') ||
      (model.license === 'open' && Number.isFinite(model.min_ram_gb) && model.min_ram_gb <= memoryLimit)
    ));
  }

  function rankModels(models, weights, mode = 'composite', localWeights = DEFAULT_LOCAL_WEIGHTS, references = null) {
    const refs = references || computeFrontierReferences(models, weights);
    return models.map((model) => {
      const composite = weightedScore(model.scores, weights);
      const localScore = localDeploymentScore(model, composite.score, refs, localWeights);
      let rankScore;
      if (mode === 'composite') {
        rankScore = composite.score;
      } else if (mode === 'local') {
        rankScore = localScore;
      } else if (mode === 'arena_text') {
        rankScore = model.arena && model.arena.text ? model.arena.text.elo : null;
      } else if (mode === 'arena_coding') {
        rankScore = model.arena && model.arena.coding ? model.arena.coding.elo : null;
      } else if (mode === 'arena_webdev') {
        rankScore = model.arena && model.arena.webdev ? model.arena.webdev.elo : null;
      } else {
        rankScore = model.scores[mode];
      }

      return {
        ...model,
        compositeScore: composite.score,
        coveredDimensions: composite.coveredDimensions,
        totalDimensions: composite.totalDimensions,
        localScore,
        rankScore: Number.isFinite(rankScore) ? rankScore : null,
      };
    }).sort((left, right) => {
      if (left.rankScore === null && right.rankScore === null) {
        return left.id.localeCompare(right.id);
      }
      if (left.rankScore === null) return 1;
      if (right.rankScore === null) return -1;
      return right.rankScore - left.rankScore || left.id.localeCompare(right.id);
    });
  }

  return {
    weightedScore,
    compareWithBenchmark,
    computeFrontierReferences,
    eloFrontierIndex,
    localDeploymentScore,
    resolveTrackRequest,
    filterByParameterBudget,
    filterByMemoryBudget,
    rankModels,
  };
}));
