#!/usr/bin/env python3
import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "update_benchmark_models", ROOT / "scripts/update_benchmark_models.py"
)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class BenchmarkSyncTest(unittest.TestCase):
    def setUp(self):
        self.config = json.loads((ROOT / "_data/benchmark_config.json").read_text(encoding="utf-8"))
        header = "model," + ",".join(dim for dim, _ in MODULE.LIVEBENCH_DIMENSIONS)
        self.rows = [header]
        self.arena = {
            "overall": {"total": 427, "rows": []},
            "coding": {"total": 422, "rows": []},
            "webdev": {"total": 166, "rows": []},
        }
        for index, model in enumerate(self.config["models"], start=1):
            if model["livebench_id"]:
                values = [str(50 + index)] * len(MODULE.LIVEBENCH_DIMENSIONS)
                self.rows.append(",".join([model["livebench_id"], *values]))
            if model["arena_text_id"]:
                self.arena["overall"]["rows"].append({
                    "model_name": model["arena_text_id"],
                    "rating": 1500.0 - index * 5,
                    "rank": index,
                    "license": "Apache 2.0" if model["license"] == "open" else "Proprietary",
                    "leaderboard_publish_date": "2026-11-22",
                })
            if model["arena_coding_id"]:
                self.arena["coding"]["rows"].append({
                    "model_name": model["arena_coding_id"],
                    "rating": 1520.0 - index * 5,
                    "rank": index,
                    "license": "Apache 2.0" if model["license"] == "open" else "Proprietary",
                    "leaderboard_publish_date": "2026-11-22",
                })
            if model["arena_webdev_id"]:
                self.arena["webdev"]["rows"].append({
                    "model_name": model["arena_webdev_id"],
                    "rating": 1700.0 - index * 5,
                    "rank": index,
                    "license": "Apache 2.0" if model["license"] == "open" else "Proprietary",
                    "leaderboard_publish_date": "2026-12-08",
                })

    def test_discovers_latest_official_release(self):
        index = '<script defer src="./static/js/main.abc123.js"></script>'
        self.assertEqual(MODULE.official_script_url(index), "https://livebench.ai/static/js/main.abc123.js")
        script = 'const Yt=["20261025","20261106","20261014"];'
        self.assertEqual(MODULE.latest_release(script), "20261106")

    def test_builds_decoupled_payload_and_preserves_specialist_tracks(self):
        specialist_tracks = {
            "embedding": {"models": [{"id": "keep-embedding"}]},
            "ocr": {"models": [{"id": "keep-ocr"}]},
        }
        payload = MODULE.build_payload(
            "\n".join(self.rows), self.config, "20261106", "2026-12-09T00:00:00Z", self.arena,
            specialist_tracks,
        )
        self.assertEqual(payload["source_release"], "2026-11-06")
        self.assertEqual(payload["arena_release"], "2026-11-22")
        self.assertEqual(payload["arena_webdev_release"], "2026-12-08")
        self.assertEqual(payload["tracks"]["embedding"], specialist_tracks["embedding"])
        self.assertEqual(payload["tracks"]["ocr"], specialist_tracks["ocr"])
        with self.assertRaises(KeyError):
            MODULE.build_payload(
                "\n".join(self.rows), self.config, "20261106", "2026-12-09T00:00:00Z", self.arena, {},
            )

        track = payload["tracks"]["llm"]
        self.assertEqual(len(track["models"]), 17)
        self.assertEqual(len(track["dimension_order"]), 7)
        self.assertNotIn("arena_text", track["dimension_order"])

        gemma_4b = next(m for m in track["models"] if m["id"] == "gemma-3-4b-it")
        self.assertTrue(all(score is None for score in gemma_4b["scores"].values()))
        self.assertEqual(gemma_4b["source_refs"], ["arena"])
        self.assertGreater(gemma_4b["arena"]["text"]["elo"], 1000)

        qwen_flash = next(m for m in track["models"] if m["id"] == "qwen3-8-flash-next")
        self.assertEqual(qwen_flash["source_refs"], ["arena"])
        self.assertGreater(qwen_flash["arena"]["webdev"]["elo"], 1500)

        deepseek = next(m for m in track["models"] if m["id"] == "deepseek-v4-1-flash")
        self.assertEqual(deepseek["scores"]["coding"], 51.0)
        self.assertIsNone(deepseek["arena"]["text"])
        self.assertEqual(deepseek["source_refs"], ["livebench", "arena"])

    def test_preserves_missing_livebench_cells_and_rejects_broken_mappings(self):
        parts = self.rows[1].split(",")
        parts[1] = "n/a"
        self.rows[1] = ",".join(parts)
        payload = MODULE.build_payload("\n".join(self.rows), self.config, "20261106", "now", self.arena)
        self.assertIsNone(payload["tracks"]["llm"]["models"][0]["scores"]["long_agentic"])

        self.rows.pop()
        with self.assertRaisesRegex(ValueError, "missing from LiveBench"):
            MODULE.build_payload("\n".join(self.rows), self.config, "20261106", "now", self.arena)

    def test_rejects_missing_arena_mapping(self):
        self.arena["overall"]["rows"].pop()
        with self.assertRaisesRegex(ValueError, "missing from LMArena overall"):
            MODULE.build_payload("\n".join(self.rows), self.config, "20261106", "now", self.arena)

    def test_rejects_invalid_livebench_scores(self):
        self.assertIsNone(MODULE.parse_livebench_score(""))
        self.assertEqual(MODULE.parse_livebench_score("89.14"), 89.1)
        with self.assertRaises(ValueError):
            MODULE.parse_livebench_score("101")


if __name__ == "__main__":
    unittest.main()
