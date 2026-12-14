#!/usr/bin/env python3
"""Verify the public site contract in Jekyll's generated _site output.

Snail Café owns the site root; SolarPunkAI pages stay reachable by direct URL
without any outgoing links from café pages.
"""

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit
import json
import re
import unittest


SITE_ROOT = Path(__file__).resolve().parents[1] / "_site"

PRACTICE_DOCS = (
    (
        "local-vs-cloud-translation",
        "本地 vs 云端翻译实践与对比",
        "分层智能",
        "翻译实践",
        "对比本地模型与云端 API 在术语一致性、隐私和重复任务成本上的真实边界。提供可复现命令与核对流程，个人实测数据留待补充。",
        "按隐私、术语和成本选择运行档位",
        "先决定哪些内容可以出本机",
        "llm",
    ),
    (
        "local-knowledge-base",
        "本地知识库 + 本地嵌入向量模型搭建与选型",
        "数字自决权",
        "本地知识库",
        "以 Markdown 为原始资料，用本地嵌入模型建立可删除、可重建的私有检索索引。给出中文模型选型、离线路径与迁移验收，个人实测数据留待补充。",
        "Markdown 原始资料与向量索引分层保存",
        "原始资料与索引分开保存",
        "embedding",
    ),
    (
        "local-ocr",
        "本地 OCR 模型部署与使用",
        "数字自决权",
        "本地 OCR",
        "比较传统 OCR 与视觉模型在扫描 PDF、公式和表格上的分工，提供本地部署命令。保留逐页核对与数据退出路径，个人实测数据留待补充。",
        "传统 OCR 与视觉模型按页面结构分工",
        "传统 OCR 与视觉模型的分工",
        "ocr",
    ),
)
OLD_SOLUTION_SLUGS = (
    "data-sovereignty",
    "protocol-and-extension",
    "lightweight-runtime",
    "tiered-model-access",
    "engineering-guardrails",
)
PRACTICE_HREFS = [f"/solarpunk/{document[0]}/" for document in PRACTICE_DOCS]
PRACTICE_STATUS = "可复现指南 · 待本机实测"
BENCHMARK_LABELS = {
    "llm": "通用与端侧大模型",
    "embedding": "向量嵌入",
    "ocr": "文档解析与 OCR",
}

#: Elements whose src/poster/srcset make the browser request a URL.
_FETCHING_TAGS = frozenset(
    {"img", "script", "iframe", "source", "video", "audio", "embed", "track"}
)


class ParsedPage(HTMLParser):
    def __init__(self, html: str) -> None:
        super().__init__()
        self.links: list[dict[str, str | None]] = []
        self.nav_links: list[dict[str, str | None]] = []
        self.footer_links: list[dict[str, str | None]] = []
        self._header_nav_depth = 0
        self._footer_depth = 0
        self._nav_text: list[str] = []
        self._footer_text: list[str] = []
        self.stylesheet_hrefs: list[str] = []
        self.fetched_urls: list[str] = []
        self.canonical_hrefs: list[str] = []
        self.meta_descriptions: list[str] = []
        self.meta_refresh: list[str] = []
        self.body_classes: set[str] = set()
        self.ids: set[str] = set()
        self.svg_count = 0
        self._text: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = dict(attrs)
        if tag == "nav":
            # Zone headers are the only <nav>s whose class ends in "-nav"; the
            # document-level .solarpunk-document__adjacent nav is not 顶栏.
            if (attributes.get("class") or "").endswith("-nav"):
                self._header_nav_depth += 1
        if tag == "a":
            self.links.append(attributes)
            if self._header_nav_depth:
                self.nav_links.append(attributes)
            if self._footer_depth:
                self.footer_links.append(attributes)
        if tag == "footer":
            self._footer_depth += 1
        if tag == "link" and attributes.get("rel") == "stylesheet":
            if href := attributes.get("href"):
                self.stylesheet_hrefs.append(href)
        if tag == "link" and attributes.get("rel") != "canonical":
            # preload/prefetch/modulepreload all fetch, so they count too.
            if href := attributes.get("href"):
                self.fetched_urls.append(href)
        if tag in _FETCHING_TAGS:
            for attribute in ("src", "poster"):
                if url := attributes.get(attribute):
                    self.fetched_urls.append(url)
            for candidate in (attributes.get("srcset") or "").split(","):
                if parts := candidate.split():
                    self.fetched_urls.append(parts[0])
        if tag == "link" and attributes.get("rel") == "canonical":
            if href := attributes.get("href"):
                self.canonical_hrefs.append(href)
        if tag == "meta" and attributes.get("http-equiv") == "refresh":
            if content := attributes.get("content"):
                self.meta_refresh.append(content)
        if tag == "meta" and attributes.get("name") == "description":
            self.meta_descriptions.append(attributes.get("content") or "")
        if tag == "body":
            self.body_classes.update((attributes.get("class") or "").split())
        if element_id := attributes.get("id"):
            self.ids.add(element_id)
        if tag == "svg":
            self.svg_count += 1

    def handle_endtag(self, tag: str) -> None:
        if tag == "nav" and self._header_nav_depth:
            self._header_nav_depth -= 1
        if tag == "footer" and self._footer_depth:
            self._footer_depth -= 1

    def handle_data(self, data: str) -> None:
        self._text.append(data)
        if self._header_nav_depth:
            self._nav_text.append(data)
        if self._footer_depth:
            self._footer_text.append(data)

    @property
    def text(self) -> str:
        return " ".join(" ".join(self._text).split())

    @property
    def nav_text(self) -> str:
        return " ".join(" ".join(self._nav_text).split())

    @property
    def footer_text(self) -> str:
        return " ".join(" ".join(self._footer_text).split())


def read_page(relative_path: str) -> tuple[str, ParsedPage]:
    html = (SITE_ROOT / relative_path).read_text(encoding="utf-8")
    page = ParsedPage(html)
    page.feed(html)
    page.close()
    return html, page


def iter_html_routes() -> list[str]:
    return [
        path.relative_to(SITE_ROOT).as_posix()
        for path in sorted(SITE_ROOT.rglob("*.html"))
    ]


#: The site must ship its own assets; any absolute URL fetched at runtime is a
#: third-party dependency, whatever host it names. Derived from CNAME so the
#: allowed origin cannot drift from the domain the site is actually served on.
SITE_ORIGIN = "https://" + (SITE_ROOT.parent / "CNAME").read_text(
    encoding="utf-8"
).strip()


class SiteContractTest(unittest.TestCase):
    """Assertions both zones share, so no test class re-implements them."""

    def assert_quant_lab_absent(self, page: ParsedPage) -> None:
        for link in page.links:
            href = link.get("href") or ""
            self.assertFalse(
                href.startswith(("/dashboard", "/snail-cafe/lab")),
                f"Retained pages must not link to the retired Quant Lab: {href}",
            )

    def assert_shared_footer(self, page: ParsedPage) -> None:
        for href in (
            "https://creativecommons.org/licenses/by-sa/4.0/deed.zh-hans",
            "https://github.com/FreelanceSnail",
        ):
            self.assertTrue(
                any(link.get("href") == href for link in page.links),
                f"The shared footer must link to {href}",
            )

    def assert_nav_zone_isolation(
        self, page: ParsedPage, foreign_hrefs: tuple[str, ...]
    ) -> None:
        nav_hrefs = [link.get("href") or "" for link in page.nav_links]
        self.assertTrue(nav_hrefs, "Every zone must render its own header navigation")
        for href in foreign_hrefs:
            self.assertFalse(
                href in nav_hrefs,
                f"Header navigation must not cross into the other zone: {href}",
            )

    def assert_no_solarpunk_links(self, page: ParsedPage) -> None:
        """Café pages must not expose an entrance to the SolarPunkAI zone."""
        for link in page.links:
            href = link.get("href") or ""
            self.assertFalse(
                href.startswith(("/solarpunk", "/benchmarks", "#manifesto", "#practices")),
                f"Café pages must not link into SolarPunkAI: {href}",
            )
            self.assertNotEqual(
                href,
                "/snail-cafe/",
                "The old café home must not be linked; the café home is now /",
            )

    def assert_no_external_cdn(self, page: ParsedPage, route: str) -> None:
        """Only URLs the browser actually fetches count, so prose stays legal."""
        for url in page.fetched_urls:
            lowered = url.lower()
            same_origin = url.startswith("/") and not url.startswith("//")
            self.assertTrue(
                same_origin or url.startswith(SITE_ORIGIN),
                f"{route} must not fetch assets from another origin: {url}",
            )
            self.assertNotIn(
                "bootstrap",
                lowered,
                f"{route} must not load the external Bootstrap bundle: {url}",
            )


class SolarPunkContractTest(SiteContractTest):
    def test_home_identity_and_primary_navigation(self) -> None:
        _, page = read_page("solarpunk-ai/index.html")

        self.assertIn("SolarPunkAI", page.text)
        self.assert_shared_footer(page)
        self.assertEqual(
            ["#manifesto", "/benchmarks/", "#practices"],
            [link.get("href") for link in page.nav_links],
        )
        for label in ("核心主张", "开源模型榜单", "工程与实践"):
            self.assertIn(label, page.nav_text)
        self.assertNotIn("蜗牛咖啡馆", page.nav_text)
        self.assertTrue(
            any(link.get("href") == "/" for link in page.footer_links),
            "The Snail Cafe entrance belongs in the footer, not the header",
        )
        self.assertIn("GitHub (@FreelanceSnail)", page.footer_text)
        self.assert_quant_lab_absent(page)

    def test_home_defines_solarpunk_ai_with_a_greenhouse_computer_illustration(self) -> None:
        _, page = read_page("solarpunk-ai/index.html")

        for phrase in ("太阳朋克 AI", "什么是太阳朋克", "什么是太阳朋克 AI"):
            self.assertIn(phrase, page.text)
        self.assertIn("greenhouse-computer", page.ids)
        self.assertNotIn("open-architecture", page.ids)
        self.assertGreaterEqual(page.svg_count, 2)
        self.assertNotIn("最新文章", page.text)
        self.assertNotIn("咖啡馆日志", page.text)
        self.assertNotIn("SolarPunkAI Box", page.text)

    def test_home_manifesto_has_exactly_three_pillars_and_no_boundaries(self) -> None:
        _, page = read_page("solarpunk-ai/index.html")

        for pillar in ("AI 以人为本", "数字自决权", "分层智能"):
            self.assertIn(pillar, page.text)
        for retired_principle in (
            "低门槛普惠",
            "数字退出权",
            "尊重自主选择",
            "任务成功优先于口号",
            "公开实证与复用优先",
        ):
            self.assertNotIn(retired_principle, page.text)
        self.assertNotIn("boundaries", page.ids)
        for retired_boundary in (
            "边界说明",
            "我们不是什么",
            "不反商业闭源",
            "不是中心化托管云",
            "不承诺绝对安全",
        ):
            self.assertNotIn(retired_boundary, page.text)

        self.assertIn("本地 vs 云端翻译实践与对比", page.text)
        self.assertTrue(
            any(link.get("href") == PRACTICE_HREFS[0] for link in page.links),
            "The first practice card must link to its generated document",
        )

    def test_home_lists_all_three_practice_cards_with_metadata(self) -> None:
        _, page = read_page("solarpunk-ai/index.html")

        practice_links = [
            link.get("href")
            for link in page.links
            if (link.get("href") or "").startswith("/solarpunk/")
        ]
        self.assertEqual(PRACTICE_HREFS, practice_links)
        cards = re.findall(
            r'<article\b[^>]*class="[^"]*\bsolarpunk-practice-card\b[^"]*"[^>]*>.*?</article>',
            read_page("solarpunk-ai/index.html")[0],
            flags=re.DOTALL,
        )
        self.assertEqual(3, len(cards))
        for card, (slug, title, pillar, category, summary, highlight, _, tab) in zip(
            cards, PRACTICE_DOCS
        ):
            with self.subTest(slug=slug):
                card_page = ParsedPage(card)
                card_page.feed(card)
                text = card_page.text
                self.assertIn(f'href="/solarpunk/{slug}/"', card)
                self.assertIn("solarpunk-practice-card__status", card)
                for value in (title, pillar, category, PRACTICE_STATUS, summary, highlight):
                    self.assertIn(value, text)
                self.assertIn(f'href="/benchmarks/#{tab}"', card)
                self.assertIn(BENCHMARK_LABELS[tab], text)

    def test_all_practice_documents_render_metadata_and_adjacent_navigation(self) -> None:
        for index, (
            slug,
            title,
            pillar,
            category,
            summary,
            highlight,
            body_marker,
            tab,
        ) in enumerate(PRACTICE_DOCS):
            with self.subTest(slug=slug):
                html, page = read_page(f"solarpunk/{slug}/index.html")
                source = (SITE_ROOT.parent / "_solarpunk" / f"{slug}.md").read_text()

                self.assertGreater(len(page.text), 300)
                for value in (title, pillar, category, PRACTICE_STATUS, summary, highlight, body_marker):
                    self.assertIn(value, page.text)
                for field, value in (
                    ("pillar", pillar),
                    ("category", category),
                    ("status", PRACTICE_STATUS),
                    ("order", str(index + 1)),
                    ("benchmark_tab", tab),
                ):
                    self.assertIn(f"{field}:", source)
                    self.assertIn(value, source)
                self.assertIn("待本机实测补充", page.text)
                self.assertIn("<article", html)
                self.assertIn("<aside", html)
                tables = re.findall(r"<table\b[^>]*>", html)
                self.assertTrue(tables)
                for table in tables:
                    self.assertIn('tabindex="0"', table)
                    self.assertRegex(table, r'aria-label="[^"]+"')
                for selector in (
                    "solarpunk-document__pillar",
                    "solarpunk-document__status",
                    "solarpunk-document__benchmark",
                ):
                    self.assertIn(selector, html)
                self.assertNotIn("highlights:", page.text)
                self.assertNotIn("SolarPunkAI Box", page.text)
                self.assert_shared_footer(page)
                self.assertTrue(
                    any(link.get("href") == "/solarpunk-ai/#practices" for link in page.links),
                    "Every document must offer a route back to the practice shelf",
                )
                benchmark_links = [
                    link
                    for link in page.links
                    if "solarpunk-document__benchmark" in (link.get("class") or "")
                ]
                self.assertEqual(1, len(benchmark_links))
                self.assertEqual(f"/benchmarks/#{tab}", benchmark_links[0].get("href"))
                self.assertIn(BENCHMARK_LABELS[tab], page.text)

                previous_href = PRACTICE_HREFS[index - 1] if index > 0 else None
                next_href = (
                    PRACTICE_HREFS[index + 1]
                    if index + 1 < len(PRACTICE_HREFS)
                    else None
                )
                for relation, expected_href in (("prev", previous_href), ("next", next_href)):
                    matching_links = [
                        link for link in page.links if link.get("rel") == relation
                    ]
                    if expected_href is None:
                        self.assertEqual([], matching_links)
                    else:
                        self.assertTrue(
                            any(link.get("href") == expected_href for link in matching_links),
                            f"The {relation} link must target {expected_href}",
                        )

    def test_old_solution_documents_and_routes_are_removed(self) -> None:
        _, home = read_page("solarpunk-ai/index.html")
        for slug in OLD_SOLUTION_SLUGS:
            with self.subTest(slug=slug):
                self.assertFalse((SITE_ROOT.parent / "_solarpunk" / f"{slug}.md").exists())
                self.assertFalse((SITE_ROOT / "solarpunk" / slug / "index.html").exists())
                self.assertNotIn(
                    f"/solarpunk/{slug}/",
                    [link.get("href") for link in home.links],
                )


class BenchmarkContractTest(SiteContractTest):
    DIMENSIONS = (
        "long_agentic",
        "reasoning",
        "coding",
        "browser",
        "data_analysis",
        "research",
        "design",
    )

    def read_dataset(self) -> dict:
        html, _ = read_page("benchmarks/index.html")
        match = re.search(
            r'<script type="application/json" id="benchmark-data">(.*?)</script>',
            html,
            re.DOTALL,
        )
        self.assertIsNotNone(match, "The page must expose its single source dataset")
        return json.loads(match.group(1))

    def test_benchmark_route_and_static_fallback_exist(self) -> None:
        html, page = read_page("benchmarks/index.html")

        self.assertIn("开源模型榜单", page.text)
        self.assertIn("DeepSeek V4.1 Flash", page.text)
        self.assertIn("Qwen3.8-Flash-Next", page.text)
        self.assertIn("Gemma 4 26B A4B", page.text)
        self.assertIn("Gemma 3 4B", page.text)
        self.assertIn("solarpunk-benchmarks", page.body_classes)
        self.assertEqual(html.count("<tr data-model-id="), 32)
        for control_id in (
            "benchmark-mode-composite",
            "benchmark-mode-local",
            "benchmark-mode-arena",
            "dimension-sort",
            "arena-sort",
            "memory-filter",
            "show-closed",
            "formula-info-button",
            "formula-popover",
            "benchmark-config",
        ):
            self.assertIn(control_id, page.ids)
        self.assertIn("参数（总 / 激活）", page.text)
        self.assertIn("官方权重", page.text)
        self.assertNotIn("Q4 权重 GB", page.text)
        self.assertNotIn('type="range"', html)
        self.assertEqual(html.count('class="benchmark-badge benchmark-badge--closed"'), 6)
        for track_id in ("llm", "embedding", "ocr"):
            self.assertIn(f"benchmark-tab-{track_id}", page.ids)
            self.assertIn(f"benchmark-panel-{track_id}", page.ids)
        self.assertIn("C-MTEB 检索", page.text)
        self.assertIn("OmniDocBench", page.text)
        self.assertIn("OCRBench v2", page.text)
        self.assertTrue(any(
            href == "/assets/js/benchmark-core.js" for href in page.fetched_urls
        ))
        self.assertTrue(any(
            href == "/assets/js/benchmarks.js" for href in page.fetched_urls
        ))
        self.assert_no_external_cdn(page, "benchmarks/index.html")

    def test_dataset_has_traceable_decoupled_scores_and_reserved_tracks(self) -> None:
        dataset = self.read_dataset()
        self.assertEqual({"llm", "embedding", "ocr"}, set(dataset["tracks"]))
        for track_id, dimensions in (
            ("embedding", {"cmteb_retrieval", "mteb_multilingual"}),
            ("ocr", {"omnidocbench", "ocrbench_v2"}),
        ):
            track = dataset["tracks"][track_id]
            models = track["models"]
            self.assertTrue(5 <= len(models) <= 8)
            self.assertTrue(any(model["license"] == "closed" for model in models))
            self.assertEqual(dimensions, set(track["default_weights"]))
            self.assertAlmostEqual(sum(track["default_weights"].values()), 1.0)
            composites = [model["composite"] for model in models]
            self.assertEqual(composites, sorted(composites, reverse=True))
            for source in track["sources"].values():
                self.assertRegex(source["url"], r"^https://")
                self.assertRegex(source["sampled_at"], r"^20\d\d-\d\d-\d\dT\d\d:\d\d:\d\dZ$")
            for model in models:
                with self.subTest(track=track_id, model=model["id"]):
                    self.assertEqual(dimensions, set(model["scores"]))
                    self.assertTrue(model["source_refs"])
                    self.assertTrue(model["note"])
                    for score in model["scores"].values():
                        self.assertTrue(score is None or 0 <= score <= 100)
                    available_weight = sum(
                        track["default_weights"][dimension]
                        for dimension in dimensions
                        if model["scores"][dimension] is not None
                    )
                    expected_composite = round(
                        sum(
                            model["scores"][dimension] * track["default_weights"][dimension]
                            for dimension in dimensions
                            if model["scores"][dimension] is not None
                        ) / available_weight,
                        1,
                    )
                    self.assertEqual(model["composite"], expected_composite)
                    for source_id in model["source_refs"]:
                        self.assertIn(source_id, track["sources"])
                    if model["license"] == "open":
                        self.assertGreater(model["total_params_b"], 0)
                        self.assertGreater(model["min_ram_gb"], 0)
                    else:
                        self.assertIsNone(model["min_ram_gb"])
                    if track_id == "embedding":
                        self.assertGreater(model["dimensions"], 0)
                        self.assertGreater(model["max_tokens"], 0)

        models = dataset["tracks"]["llm"]["models"]
        sources = dataset["tracks"]["llm"]["sources"]
        open_models = [model for model in models if model["license"] == "open"]
        local_models = [model for model in open_models if model["deploy_tier"] == "local"]
        closed_models = [model for model in models if model["license"] == "closed"]

        self.assertEqual(len(open_models), 14)
        self.assertEqual(len(local_models), 9)
        self.assertEqual(len(closed_models), 3)
        self.assertTrue(any(m["total_params_b"] <= 8 for m in local_models))
        self.assertTrue(any(8 < m["total_params_b"] <= 16 for m in local_models))
        self.assertTrue(any(16 < m["total_params_b"] <= 32 for m in local_models))

        self.assertRegex(dataset["updated_at"], r"^20\d\d-\d\d-\d\dT\d\d:\d\d:\d\dZ$")
        self.assertRegex(dataset["source_release"], r"^20\d\d-\d\d-\d\d$")
        self.assertRegex(dataset["arena_release"], r"^20\d\d-\d\d-\d\d$")
        self.assertRegex(dataset["arena_webdev_release"], r"^20\d\d-\d\d-\d\d$")

        for source_id, source in sources.items():
            with self.subTest(source=source_id):
                self.assertTrue(source["name"])
                self.assertRegex(source["url"], r"^https://")
                self.assertTrue(source["scale"])
                self.assertRegex(source["sampled_at"], r"^20\d\d-\d\d-\d\dT\d\d:\d\d:\d\dZ$")

        for model in models:
            with self.subTest(model=model["id"]):
                self.assertEqual(set(self.DIMENSIONS), set(model["scores"]))
                self.assertTrue(model["source_refs"])
                for score in model["scores"].values():
                    self.assertTrue(score is None or 0 <= score <= 100)
                for arena_key in ("text", "coding", "webdev"):
                    entry = model["arena"][arena_key]
                    if entry is not None:
                        self.assertGreater(entry["elo"], 0)
                        self.assertGreaterEqual(entry["rank"], 1)
                        self.assertGreaterEqual(entry["total"], entry["rank"])
                self.assertNotIn("min_ram_gb", model)
                if model["deploy_tier"] == "local":
                    self.assertGreater(model["total_params_b"], 0)
                    self.assertGreater(model["active_params_b"], 0)
                    self.assertRegex(model["official_weights"]["url"], r"^https://huggingface\.co/")

    def test_backend_weights_and_scheduled_refresh_are_configured(self) -> None:
        config = json.loads((SITE_ROOT.parent / "_data/benchmark_config.json").read_text())
        self.assertEqual(set(self.DIMENSIONS), set(config["default_weights"]))
        self.assertAlmostEqual(sum(config["default_weights"].values()), 1.0)
        self.assertAlmostEqual(
            config["local_score"]["capability"] + config["local_score"]["lightweight"], 1.0
        )
        workflow = (SITE_ROOT.parent / ".github/workflows/refresh-benchmarks.yml").read_text()
        self.assertIn('cron: "0 4 * * 1"', workflow)
        self.assertIn("workflow_dispatch:", workflow)
        self.assertIn("scripts/update_benchmark_models.py", workflow)

    def test_home_preview_is_driven_by_the_same_dataset(self) -> None:
        dataset = self.read_dataset()
        html, page = read_page("solarpunk-ai/index.html")

        self.assertIn("benchmarks-preview", page.ids)
        self.assertLess(
            html.index('id="manifesto"'),
            html.index('id="benchmarks-preview"'),
        )
        self.assertLess(
            html.index('id="benchmarks-preview"'),
            html.index('id="practices"'),
        )
        self.assertIn('class="sp-console__meter"', html)
        self.assertTrue(any(link.get("href") == "/benchmarks/" for link in page.links))
        for href in ("/benchmarks/#llm", "/benchmarks/#embedding", "/benchmarks/#ocr"):
            self.assertTrue(any(link.get("href") == href for link in page.links), href)

        weights = json.loads((SITE_ROOT.parent / "_data/benchmark_config.json").read_text())["default_weights"]

        def composite(model: dict) -> float:
            available = [d for d in self.DIMENSIONS if model["scores"][d] is not None]
            return sum(model["scores"][d] * weights[d] for d in available) / sum(weights[d] for d in available)

        open_top = max(
            (m for m in dataset["tracks"]["llm"]["models"] if m["license"] == "open" and any(v is not None for v in m["scores"].values())),
            key=composite,
        )
        closed_top = max(
            (m for m in dataset["tracks"]["llm"]["models"] if m.get("benchmark_reference")),
            key=composite,
        )
        self.assertIn(open_top["name"], page.text)
        self.assertIn(closed_top["name"], page.text)


class SnailCafeContractTest(SiteContractTest):
    POSTS = (
        (
            "2026/06/29/v2raya-geoip-geosite-dat-missing/",
            "v2raya更新后丢失geoip.dat和geosite.dat的问题解决",
            "循环自引用的符号链接",
        ),
        (
            "2025/05/05/resetting-the-snail/",
            "重启：蜗牛咖啡馆",
            "将博客清空重建，是一次必要的“减法”",
        ),
    )

    def assert_cafe_context(self, html: str, page: ParsedPage) -> None:
        self.assertIn("蜗牛咖啡馆", page.text)
        for href in ("/", "/snail-cafe/blog/", "/snail-cafe/about/"):
            self.assertTrue(
                any(link.get("href") == href for link in page.links),
                f"Snail Cafe navigation must link to {href}",
            )
        self.assert_quant_lab_absent(page)
        self.assert_no_solarpunk_links(page)
        for forbidden in ("SolarPunkAI", "太阳朋克 AI", "太阳朋克AI"):
            self.assertNotIn(forbidden, page.text)
        self.assertIn('href="/feed.xml"', html)
        self.assertIn("https://github.com/FreelanceSnail", html)

    def test_cafe_home_preserves_original_content_in_the_new_context(self) -> None:
        html, page = read_page("index.html")

        self.assert_cafe_context(html, page)
        self.assertIn(
            "一个极简、安静的角落，用来记录长期投资、自由职业实践、哲学思考与学习笔记。",
            page.text,
        )
        for title, description in (
            ("投资笔记", "自下而上的研究、资产配置、风控节奏。"),
            ("自由职业生活", "从项目到产品，从习惯到系统"),
            ("哲学感悟", "在不确定中寻找秩序"),
            ("学习日志", "学习方法、读书卡片和技能拆解"),
        ):
            self.assertIn(title, page.text)
            self.assertIn(description, page.text)
        self.assertIn("最新咖啡馆日志", page.text)
        for _, title, _ in self.POSTS:
            self.assertIn(title, page.text)
        self.assertNotIn(", and ", page.text)

    def test_cafe_archive_and_about_are_complete_and_isolated(self) -> None:
        archive_html, archive = read_page("snail-cafe/blog/index.html")
        self.assert_cafe_context(archive_html, archive)
        self.assertNotIn(", and ", archive.text)
        for permalink, title, _ in self.POSTS:
            self.assertIn(title, archive.text)
            self.assertTrue(any(link.get("href") == f"/{permalink}" for link in archive.links))

        about_html, about = read_page("snail-cafe/about/index.html")
        self.assert_cafe_context(about_html, about)
        self.assertIn("关于蜗牛咖啡馆", about.text)
        self.assertIn("计算机专业本硕", about.text)
        self.assertIn("仅使用自有资金，不替任何其他人打理", about.text)
        self.assertIn("如果你也在做类似的探索，欢迎交流。", about.text)

    def test_posts_keep_their_permalinks_and_use_the_cafe_layout(self) -> None:
        for permalink, title, body_marker in self.POSTS:
            with self.subTest(permalink=permalink):
                html, page = read_page(f"{permalink}index.html")
                self.assert_cafe_context(html, page)
                self.assertIn(title, page.text)
                self.assertIn(body_marker, page.text)
                self.assertNotIn(", and ", page.text)
                self.assertTrue(
                    page.meta_descriptions and all(page.meta_descriptions),
                    "Every post must retain a non-empty meta description",
                )
                if permalink.startswith("2026/"):
                    self.assertIn('<pre tabindex="0"', html)
                self.assertTrue(
                    any(link.get("href") == "/snail-cafe/blog/" for link in page.links),
                    "Every post must offer a route back to the cafe archive",
                )

    def test_feed_still_publishes_the_existing_posts(self) -> None:
        feed = (SITE_ROOT / "feed.xml").read_text(encoding="utf-8")
        for permalink, title, _ in self.POSTS:
            self.assertIn(title, feed)
            self.assertRegex(feed, rf"https?://[^<\s]+/{re.escape(permalink)}")

    def test_quant_lab_routes_and_assets_are_absent(self) -> None:
        for retired_path in (
            "dashboard/index.html",
            "dashboard/momentum-rotation/index.html",
            "dashboard/nav-chart/index.html",
            "snail-cafe/lab/index.html",
            "snail-cafe/lab/momentum-rotation/index.html",
            "snail-cafe/lab/nav-chart/index.html",
            "lab/momentum-data.json",
            "lab/nav-data.json",
            "lab/momentum-rotation.css",
            "lab/nav-chart.css",
            "lab/tools/momentum_rotation.py",
            "scripts/export-momentum-json.sh",
            "scripts/export-nav-json.sh",
        ):
            with self.subTest(retired_path=retired_path):
                self.assertFalse((SITE_ROOT / retired_path).exists())

    def test_legacy_blog_and_about_pages_redirect_with_fallbacks(self) -> None:
        for legacy_path, target in (
            ("snail-cafe/", "/"),
            ("blog/", "/snail-cafe/blog/"),
            ("about/", "/snail-cafe/about/"),
        ):
            with self.subTest(legacy_path=legacy_path):
                _, page = read_page(f"{legacy_path}index.html")
                self.assertEqual([f"0; url={target}"], page.meta_refresh)
                self.assertEqual([f"https://snail-cafe.cn{target}"], page.canonical_hrefs)
                self.assertTrue(
                    any(link.get("href") == target for link in page.links),
                    f"The legacy {legacy_path} page must include a manual "
                    f"fallback to {target}",
                )


class RequiredRoutesContractTest(SiteContractTest):
    ROUTES = (
        "index.html",
        "solarpunk-ai/index.html",
        "benchmarks/index.html",
        *(f"solarpunk/{document[0]}/index.html" for document in PRACTICE_DOCS),
        "snail-cafe/index.html",
        "snail-cafe/blog/index.html",
        "snail-cafe/about/index.html",
        "2025/05/05/resetting-the-snail/index.html",
        "2026/06/29/v2raya-geoip-geosite-dat-missing/index.html",
        "404.html",
        "blog/index.html",
        "about/index.html",
        "feed.xml",
    )

    #: Redirect stubs carry no prose and the feed is XML; both are verified for
    #: existence only. Every other route must render enough text that a broken
    #: layout cannot pass on a stray label alone.
    NO_PROSE_ROUTES = (
        "snail-cafe/index.html",
        "blog/index.html",
        "about/index.html",
        "feed.xml",
    )
    MIN_ROUTE_TEXT = 200

    def test_required_routes_exist_and_render_content(self) -> None:
        for route in self.ROUTES:
            with self.subTest(route=route):
                path = SITE_ROOT / route
                self.assertTrue(path.is_file(), f"The build must generate {route}")
                if route in self.NO_PROSE_ROUTES:
                    continue
                _, page = read_page(route)
                self.assertGreaterEqual(
                    len(page.text), self.MIN_ROUTE_TEXT, f"{route} must render prose"
                )

    def test_required_routes_cover_every_practice_document(self) -> None:
        for href in PRACTICE_HREFS:
            with self.subTest(href=href):
                self.assertIn(
                    f"{href.strip('/')}/index.html",
                    self.ROUTES,
                    f"{href} is part of the public contract and must be verified",
                )

    def test_required_routes_cover_every_generated_html_page(self) -> None:
        self.assertEqual(
            set(self.ROUTES),
            set(iter_html_routes()) | {"feed.xml"},
            "Every generated HTML page must be explicitly covered by RequiredRoutesContractTest.ROUTES",
        )

    def test_required_routes_carry_no_external_framework_or_font_cdn(self) -> None:
        for route in iter_html_routes():
            with self.subTest(route=route):
                _, page = read_page(route)
                self.assert_no_external_cdn(page, route)

    def test_cname_is_preserved_in_build_output(self) -> None:
        source_cname = (SITE_ROOT.parent / "CNAME").read_text(encoding="utf-8").strip()
        built_cname = SITE_ROOT / "CNAME"
        self.assertTrue(built_cname.is_file(), "The build output must preserve CNAME")
        self.assertEqual(source_cname, built_cname.read_text(encoding="utf-8").strip())

    def test_all_internal_links_and_fragments_resolve_without_dead_links(self) -> None:
        pages_by_route: dict[str, ParsedPage] = {}
        for rel in iter_html_routes():
            _, pages_by_route[f"/{rel}"] = read_page(rel)

        for route, page in pages_by_route.items():
            for link in page.links:
                href = link.get("href") or ""
                if not href or href.startswith(("http://", "https://", "mailto:")):
                    continue
                with self.subTest(source=route, href=href):
                    parsed = urlsplit(urljoin(route, href))
                    target_route = (
                        f"{parsed.path}index.html"
                        if parsed.path.endswith("/")
                        else parsed.path
                    )
                    resolved = SITE_ROOT / target_route.lstrip("/")
                    self.assertTrue(
                        resolved.is_file(),
                        f"Broken internal link on {route}: {href}",
                    )
                    if parsed.fragment and resolved.suffix == ".html":
                        target_page = pages_by_route[target_route]
                        self.assertIn(
                            parsed.fragment,
                            target_page.ids,
                            f"Broken fragment on {route}: {href} (missing id={parsed.fragment!r})",
                        )

    def test_benchmarks_tracks_and_practices_form_bidirectional_deep_links(self) -> None:
        benchmarks_html, _ = read_page("benchmarks/index.html")
        for slug, title, _, _, _, _, _, tab in PRACTICE_DOCS:
            practice_href = f"/solarpunk/{slug}/"
            with self.subTest(tab=tab, slug=slug):
                panel_match = re.search(
                    rf'<section\b[^>]*id="benchmark-panel-{re.escape(tab)}"[^>]*>(.*?)</section>',
                    benchmarks_html,
                    flags=re.DOTALL,
                )
                self.assertIsNotNone(panel_match, f"Missing panel for track {tab}")
                panel_page = ParsedPage(panel_match.group(1))
                panel_page.feed(panel_match.group(1))
                panel_page.close()
                self.assertTrue(
                    any(link.get("href") == practice_href for link in panel_page.links),
                    f"/benchmarks/ track {tab} must link back to practice {practice_href}",
                )
                self.assertIn(title, panel_page.text)

                _, practice_page = read_page(f"solarpunk/{slug}/index.html")
                self.assertTrue(
                    any(
                        link.get("href") == f"/benchmarks/#{tab}"
                        for link in practice_page.links
                    ),
                    f"Practice {slug} must link to /benchmarks/#{tab}",
                )


class HeaderNavigationContractTest(SiteContractTest):
    MAIN_ZONE_ROUTES = (
        "solarpunk-ai/index.html",
        "benchmarks/index.html",
        *(f"solarpunk/{document[0]}/index.html" for document in PRACTICE_DOCS),
    )
    SUB_ZONE_ROUTES = (
        "index.html",
        "snail-cafe/blog/index.html",
        "snail-cafe/about/index.html",
        "2025/05/05/resetting-the-snail/index.html",
        "2026/06/29/v2raya-geoip-geosite-dat-missing/index.html",
        "404.html",
    )
    _MAIN_ZONE_CONTEXT_HREFS = (
        "/solarpunk-ai/#manifesto",
        "/solarpunk-ai/#practices",
        "#manifesto",
        "#practices",
        "/benchmarks/",
        "/solarpunk-ai/",
    )

    def test_main_zone_header_has_only_three_internal_destinations(self) -> None:
        for route in self.MAIN_ZONE_ROUTES:
            with self.subTest(route=route):
                _, page = read_page(route)
                prefix = "" if route == "solarpunk-ai/index.html" else "/solarpunk-ai/"
                self.assertEqual(
                    [
                        f"{prefix}#manifesto",
                        "/benchmarks/",
                        f"{prefix}#practices",
                    ],
                    [link.get("href") for link in page.nav_links],
                )
                self.assertEqual(
                    "核心主张 开源模型榜单 工程与实践",
                    page.nav_text,
                )
                self.assertNotIn("蜗牛咖啡馆", page.nav_text)
                footer_hrefs = [link.get("href") for link in page.footer_links]
                for expected_footer_href in (
                    "https://creativecommons.org/licenses/by-sa/4.0/deed.zh-hans",
                    "https://github.com/FreelanceSnail",
                    "/",
                ):
                    self.assertIn(expected_footer_href, footer_hrefs)

    def test_main_zone_header_never_links_the_snail_cafe_sub_pages(self) -> None:
        for route in self.MAIN_ZONE_ROUTES:
            with self.subTest(route=route):
                _, page = read_page(route)
                self.assert_nav_zone_isolation(
                    page,
                    (
                        "/snail-cafe/",
                        "/snail-cafe/blog/",
                        "/snail-cafe/about/",
                        "/snail-cafe/lab/",
                    ),
                )

    def test_sub_zone_header_never_links_the_main_zone_sections(self) -> None:
        for route in self.SUB_ZONE_ROUTES:
            with self.subTest(route=route):
                _, page = read_page(route)
                self.assert_nav_zone_isolation(
                    page, self._MAIN_ZONE_CONTEXT_HREFS + tuple(PRACTICE_HREFS)
                )
                footer_hrefs = [link.get("href") for link in page.footer_links]
                for expected_footer_href in (
                    "/feed.xml",
                    "https://github.com/FreelanceSnail",
                ):
                    self.assertIn(expected_footer_href, footer_hrefs)
                for foreign_href in self._MAIN_ZONE_CONTEXT_HREFS + tuple(PRACTICE_HREFS):
                    self.assertNotIn(foreign_href, footer_hrefs)

    def test_cafe_pages_never_offer_a_route_into_the_solarpunk_zone(self) -> None:
        routes = self.SUB_ZONE_ROUTES + (
            "snail-cafe/index.html",
            "blog/index.html",
            "about/index.html",
        )
        for route in routes:
            with self.subTest(route=route):
                _, page = read_page(route)
                self.assert_no_solarpunk_links(page)
                self.assertNotIn("SolarPunkAI", page.text)

    def test_zone_body_classes_remain_strictly_isolated(self) -> None:
        for route in self.MAIN_ZONE_ROUTES:
            with self.subTest(zone="main", route=route):
                _, page = read_page(route)
                self.assertIn("solarpunk-body", page.body_classes)
                self.assertNotIn("snail-cafe-body", page.body_classes)

        for route in self.SUB_ZONE_ROUTES:
            with self.subTest(zone="snail-cafe", route=route):
                _, page = read_page(route)
                self.assertIn("snail-cafe-body", page.body_classes)


class RetiredPagesContractTest(SiteContractTest):
    def test_repository_docs_are_not_published(self) -> None:
        for unpublished_path in (
            "AGENTS.md",
            "GLOSSARY.md",
            "CODING_STANDARDS.md",
            "docs",
            "scripts",
            ".scratch",
            ".agents",
        ):
            with self.subTest(unpublished_path=unpublished_path):
                self.assertFalse(
                    (SITE_ROOT / unpublished_path).exists(),
                    f"Repository documentation must not ship to {unpublished_path}",
                )

    def test_retired_app_pages_and_math_game_are_absent(self) -> None:
        for retired_path in (
            "apps",
            "lab/eggy-math",
        ):
            with self.subTest(retired_path=retired_path):
                self.assertFalse(
                    (SITE_ROOT / retired_path).exists(),
                    f"The build output must not contain {retired_path}",
                )

    def test_no_published_page_offers_a_quant_lab_entrance(self) -> None:
        """The ticket retires every 量化实验室 *入口*, not the phrase itself.

        Body prose is deliberately not scanned: a future retrospective log that
        names the retired lab as history must stay publishable.
        """
        for route in iter_html_routes():
            with self.subTest(route=route):
                _, page = read_page(route)
                self.assert_quant_lab_absent(page)


class NotFoundContractTest(SiteContractTest):
    def test_not_found_page_uses_the_cafe_shell(self) -> None:
        html, page = read_page("404.html")

        # The 404 is a café page now: it must not expose the SolarPunkAI zone.
        self.assertIn("solarpunk-body", page.body_classes)
        self.assertIn("snail-cafe-body", page.body_classes)
        for target in ("/", "/snail-cafe/blog/"):
            self.assertTrue(
                any(link.get("href") == target for link in page.links),
                f"The 404 page must offer a way back to {target}",
            )
        self.assertEqual(
            ["/", "/snail-cafe/blog/", "/snail-cafe/about/"],
            [link.get("href") for link in page.nav_links],
        )
        self.assertIn('href="/feed.xml"', html)
        self.assertIn("https://github.com/FreelanceSnail", html)
        self.assert_no_solarpunk_links(page)
        self.assertNotIn("SolarPunkAI", page.text)
        self.assert_quant_lab_absent(page)

    def test_not_found_page_is_chinese_and_free_of_external_frameworks(self) -> None:
        _, page = read_page("404.html")

        self.assertIn("404", page.text)
        for phrase in ("这间咖啡馆", "没有这一页"):
            self.assertIn(phrase, page.text)
        self.assert_no_external_cdn(page, "404.html")
        self.assertNotIn("SolarPunkAI Box", page.text)
        # GLOSSARY.md:20 confines the term to existing log bodies.
        self.assertNotIn("量化实验室", page.text)


class StylesheetContractTest(SiteContractTest):
    #: Rules left behind by the deleted page.html/default.html layouts. Every
    #: one rendered nothing after the 404 moved onto the SolarPunk shell.
    RETIRED_LAYOUT_RULES = (
        "callout",
        "card",
        "eyebrow",
        "footer-inner",
        "footer-meta",
        "grid",
        "hero",
        "lead",
        "list",
        "list__item",
        "list__meta",
        "list__summary",
        "list__title",
        "muted",
        "page",
        "page__header",
        "page__title",
        "post",
        "post__content",
        "post__title",
        "section-title",
        "site-footer",
    )

    def test_solarpunk_tokens_replace_the_retired_cold_baseline(self) -> None:
        source = (SITE_ROOT.parent / "assets/css/site.css").read_text(encoding="utf-8")
        expected_tokens = {
            "--sp-paper": "#F6F1E3",
            "--sp-surface": "#FDFBF4",
            "--sp-surface-alt": "#EBE3CE",
            "--sp-ink": "#14221B",
            "--sp-muted": "#4A5B52",
            "--sp-forest": "#165B40",
            "--sp-solar": "#D97706",
            "--sp-signal": "#10B981",
            "--sp-border": "#14221B",
            "--sp-console-bg": "#13211A",
            "--sp-console-ink": "#E5F5EC",
        }
        for name, value in expected_tokens.items():
            with self.subTest(token=name):
                self.assertIn(f"{name}: {value};", source)
        for retired_value in ("#f8f9fb", "#0f172a", "#1c64f2"):
            self.assertNotIn(retired_value, source)

    def test_retired_layout_rules_are_gone(self) -> None:
        source = (SITE_ROOT.parent / "assets/css/site.css").read_text(encoding="utf-8")
        for rule in self.RETIRED_LAYOUT_RULES:
            with self.subTest(rule=rule):
                self.assertNotRegex(
                    source,
                    rf"\.{rule}(?![\w-])",
                    f"Deleting the layouts must also delete .{rule} from site.css",
                )

    def test_generated_stylesheet_and_scripts_match_the_source(self) -> None:
        for asset_path in (
            "assets/css/site.css",
            "assets/js/benchmark-core.js",
            "assets/js/benchmarks.js",
        ):
            with self.subTest(asset=asset_path):
                source = SITE_ROOT.parent / asset_path
                generated = SITE_ROOT / asset_path
                self.assertEqual(
                    source.read_bytes(),
                    generated.read_bytes(),
                    f"Jekyll must publish {asset_path} unchanged",
                )

    def test_all_layouts_cache_bust_the_shared_stylesheet(self) -> None:
        for route in iter_html_routes():
            with self.subTest(route=route):
                _, page = read_page(route)
                self.assertTrue(
                    any(
                        re.fullmatch(r"/assets/css/site\.css\?v=\d+", href)
                        for href in page.stylesheet_hrefs
                    ),
                    f"{route} must version the shared stylesheet URL",
                )


if __name__ == "__main__":
    if not SITE_ROOT.is_dir():
        raise SystemExit("_site/ is missing; run `bundle exec jekyll build` first.")
    unittest.main()
