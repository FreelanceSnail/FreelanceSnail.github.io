#!/usr/bin/env python3
"""Sync curated LLM benchmark data from LiveBench and LMArena into _data/benchmark_models.json."""

from __future__ import annotations

import argparse
import copy
import csv
import io
import json
import math
import re
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urljoin
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
BASE_URL = "https://livebench.ai/"
ARENA_FILTER_ENDPOINT = "https://datasets-server.huggingface.co/filter?"
LIVEBENCH_DIMENSIONS = (
    ("long_agentic", "长程任务"),
    ("reasoning", "推理"),
    ("coding", "编程"),
    ("browser", "浏览器"),
    ("data_analysis", "数据分析"),
    ("research", "研究写作"),
    ("design", "设计"),
)
ARENA_SOURCES = (
    ("text", "Arena 文本", "text_style_control", "overall", "overall"),
    ("coding", "Arena 编程", "text_style_control", "coding", "coding"),
    ("webdev", "Arena WebDev", "webdev", "overall", "webdev"),
)
PRESERVED_CONFIG_KEYS = (
    "id",
    "name",
    "org",
    "license",
    "deploy_tier",
    "benchmark_reference",
    "total_params_b",
    "active_params_b",
    "parameter_display",
    "parameter_note",
    "official_weights",
)


def fetch(url: str) -> str:
    for attempt in range(4):
        try:
            request = Request(url, headers={"User-Agent": "SolarPunkAI-Benchmark-Sync/2.0"})
            with urlopen(request, timeout=45) as response:
                return response.read().decode("utf-8")
        except (HTTPError, URLError, TimeoutError):
            if attempt == 3:
                raise
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError("unreachable")


def official_script_url(index_html: str) -> str:
    match = re.search(r'<script[^>]+src="(\./static/js/main\.[^"]+\.js)"', index_html)
    if not match:
        raise ValueError("LiveBench main script URL was not found")
    return urljoin(BASE_URL, match.group(1))


def latest_release(script_text: str) -> str:
    """Read the official release array; never infer a date from the wall clock."""
    match = re.search(r"\bYt=\[([^\]]+)\]", script_text)
    if not match:
        raise ValueError("LiveBench release list was not found in the official script")
    releases = re.findall(r'"(\d{8})"', match.group(1))
    if not releases:
        raise ValueError("LiveBench release list is empty")
    return max(releases)


def parse_livebench_score(value: str | None) -> float | None:
    if value is None or value.strip().lower() in {"", "n/a", "null"}:
        return None
    number = float(value)
    if not math.isfinite(number) or not 0 <= number <= 100:
        raise ValueError(f"Invalid LiveBench score: {value!r}")
    return round(number, 1)


def fetch_arena_source(config_name: str, category: str) -> dict:
    """Fetch every row in one official LMArena latest config/category."""
    rows = []
    offset = 0
    total = None
    while total is None or offset < total:
        query = urlencode({
            "dataset": "lmarena-ai/leaderboard-dataset",
            "config": config_name,
            "split": "latest",
            "where": f'"category"=\'{category}\'',
            "offset": offset,
            "length": 50,
        })
        payload = json.loads(fetch(ARENA_FILTER_ENDPOINT + query))
        batch = payload["rows"]
        if not batch:
            break
        rows.extend(item["row"] for item in batch)
        total = payload["num_rows_total"]
        offset += len(batch)
        if offset < total:
            time.sleep(0.15)
    if not rows or total != len(rows):
        raise ValueError(f"Incomplete LMArena {config_name}/{category} data: {len(rows)} of {total}")
    return {"rows": rows, "total": total}


def build_payload(
    table_text: str,
    config: dict,
    release: str,
    synced_at: str,
    arena_data: dict,
    specialist_tracks: dict | None = None,
) -> dict:
    livebench_rows = {row["model"]: row for row in csv.DictReader(io.StringIO(table_text))}
    arena_index = {
        category: {row["model_name"]: row for row in payload["rows"]}
        for category, payload in arena_data.items()
    }
    models = []
    for entry in config["models"]:
        livebench_id = entry["livebench_id"]
        source_refs = []
        if livebench_id is not None:
            if livebench_id not in livebench_rows:
                raise ValueError(f"Curated model is missing from LiveBench {release}: {livebench_id}")
            upstream = livebench_rows[livebench_id]
            scores = {
                dim: parse_livebench_score(upstream.get(dim))
                for dim, _ in LIVEBENCH_DIMENSIONS
            }
            source_refs.append("livebench")
        else:
            scores = {dim: None for dim, _ in LIVEBENCH_DIMENSIONS}

        arena = {}
        for arena_key, _, _, _, data_key in ARENA_SOURCES:
            arena_id = entry[f"arena_{arena_key}_id"]
            if arena_id is None:
                arena[arena_key] = None
                continue
            category_rows = arena_index.get(data_key)
            if category_rows is None or arena_id not in category_rows:
                raise ValueError(f"Curated model is missing from LMArena {data_key}: {arena_id}")
            match = category_rows[arena_id]
            rating = float(match["rating"])
            rank = int(match["rank"])
            total = int(arena_data[data_key]["total"])
            if not math.isfinite(rating) or rating <= 0 or not 1 <= rank <= total:
                raise ValueError(f"Invalid LMArena entry for {arena_id}: rating={rating}, rank={rank}/{total}")
            arena[arena_key] = {
                "model": match["model_name"],
                "elo": round(rating, 1),
                "rank": rank,
                "total": total,
                "license": match["license"],
            }
            if "arena" not in source_refs:
                source_refs.append("arena")

        if not source_refs:
            raise ValueError(f"Model {entry['id']} has neither LiveBench nor LMArena source")

        model = {key: entry[key] for key in PRESERVED_CONFIG_KEYS if key in entry}
        model.update({
            "checkpoint": livebench_id or entry["arena_text_id"] or entry["arena_webdev_id"] or entry["id"],
            "scores": scores,
            "arena": arena,
            "source_refs": source_refs,
        })
        models.append(model)

    release_date = f"{release[:4]}-{release[4:6]}-{release[6:]}"

    def latest_publish_date(keys: tuple[str, ...]) -> str | None:
        dates = [
            row["leaderboard_publish_date"]
            for key in keys
            if key in arena_data
            for row in arena_data[key]["rows"]
            if row.get("leaderboard_publish_date")
        ]
        return max(dates) if dates else None

    arena_release = latest_publish_date(("overall", "coding"))
    arena_webdev_release = latest_publish_date(("webdev",))

    return {
        "schema_version": 3,
        "updated_at": synced_at,
        "source_release": release_date,
        "arena_release": arena_release,
        "arena_webdev_release": arena_webdev_release,
        "refresh_schedule": "每周一 04:00 UTC 自动同步，支持手动触发",
        "tracks": {
            "llm": {
                "dimension_order": [dim for dim, _ in LIVEBENCH_DIMENSIONS],
                "dimension_labels": dict(LIVEBENCH_DIMENSIONS),
                "arena_labels": {key: label for key, label, _, _, _ in ARENA_SOURCES},
                "sources": {
                    "livebench": {
                        "name": f"LiveBench 2.0 · {release_date}",
                        "url": f"https://livebench.ai/#/release/{release_date}",
                        "scale": "官方同版本 0–100 客观得分，缺测留空",
                        "sampled_at": synced_at,
                    },
                    "arena": {
                        "name": f"LMArena · text {arena_release or 'latest'} / webdev {arena_webdev_release or 'latest'}",
                        "url": "https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset",
                        "scale": "text_style_control 与 webdev/latest 原生 Bradley–Terry Elo 与名次，不与客观分混算",
                        "sampled_at": synced_at,
                    },
                },
                "models": models,
            },
            "embedding": copy.deepcopy(
                specialist_tracks["embedding"] if specialist_tracks is not None else {"models": []},
            ),
            "ocr": copy.deepcopy(
                specialist_tracks["ocr"] if specialist_tracks is not None else {"models": []},
            ),
        },
    }


def strip_timestamps(payload: dict) -> dict:
    cleaned = copy.deepcopy(payload)
    cleaned.pop("updated_at", None)
    for source in cleaned["tracks"]["llm"]["sources"].values():
        source.pop("sampled_at", None)
    return cleaned


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--release", help="Explicit YYYYMMDD LiveBench release")
    parser.add_argument("--table", type=Path, help="Read an official LiveBench table.csv from disk")
    parser.add_argument("--arena-dir", type=Path, help="Read arena_overall.json and arena_coding.json from disk")
    parser.add_argument("--output", type=Path, default=ROOT / "_data/benchmark_models.json")
    args = parser.parse_args()

    release = args.release
    if not release:
        index_html = fetch(BASE_URL)
        release = latest_release(fetch(official_script_url(index_html)))
    if not re.fullmatch(r"\d{8}", release):
        raise ValueError("Release must use YYYYMMDD")

    table_text = (
        args.table.read_text(encoding="utf-8")
        if args.table
        else fetch(f"{BASE_URL}data/{release}/table.csv")
    )
    if args.arena_dir:
        arena_data = {
            data_key: json.loads((args.arena_dir / f"arena_{data_key}.json").read_text(encoding="utf-8"))
            for _, _, _, _, data_key in ARENA_SOURCES
        }
    else:
        arena_data = {
            data_key: fetch_arena_source(config_name, category)
            for _, _, config_name, category, data_key in ARENA_SOURCES
        }

    config = json.loads((ROOT / "_data/benchmark_config.json").read_text(encoding="utf-8"))
    previous = json.loads(args.output.read_text(encoding="utf-8")) if args.output.exists() else None
    synced_at = datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    payload = build_payload(
        table_text,
        config,
        release,
        synced_at,
        arena_data,
        previous["tracks"] if previous is not None else None,
    )

    if previous:
        if strip_timestamps(payload) == strip_timestamps(previous):
            payload["updated_at"] = previous["updated_at"]
            for source_id, source in payload["tracks"]["llm"]["sources"].items():
                source["sampled_at"] = previous["tracks"]["llm"]["sources"][source_id]["sampled_at"]

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    track_counts = ", ".join(f"{track_id}={len(track['models'])}" for track_id, track in payload["tracks"].items())
    print(f"Synced {track_counts} (LiveBench {release}, LMArena {payload['arena_release']})")


if __name__ == "__main__":
    main()
