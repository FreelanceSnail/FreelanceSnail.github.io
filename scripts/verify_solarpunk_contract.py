#!/usr/bin/env python3
"""Verify the public SolarPunkAI contract in Jekyll's generated _site output."""

from html.parser import HTMLParser
from pathlib import Path
import re
import unittest


SITE_ROOT = Path(__file__).resolve().parents[1] / "_site"

SOLUTION_DOCS = (
    (
        "data-sovereignty",
        "数据主权层",
        "数据层 / DATA",
        "把对话、知识与配置保存在用户可读取、可备份的本地开放格式中。",
        "导出与恢复纳入常规验收，而非事后补救",
        "personal-ai-data/",
    ),
    (
        "protocol-and-extension",
        "协议与扩展层",
        "协议层 / PROTOCOL",
        "用开放协议连接模型、工具与数据，让扩展能力可以独立替换。",
        "开放协议连接模型、工具与数据",
        "能力目录",
    ),
    (
        "lightweight-runtime",
        "轻量无头运行时",
        "运行时 / RUNTIME",
        "让同一套任务能力同时服务 Web UI 与 CLI，而不是把逻辑锁在界面里。",
        "Web UI 与 CLI 共用同一任务边界",
        "personal-ai-app/",
    ),
    (
        "tiered-model-access",
        "分级模型接入",
        "模型层 / MODEL",
        "把模型选择变成显式档位，在断网降级、本地推理与云端 API 之间自由切换。",
        "档位 0 至档位 3 可显式切换",
        "档位 1",
    ),
    (
        "engineering-guardrails",
        "工程护栏与实证",
        "验证层 / PROOF",
        "用任务成功率、校验门禁与状态落盘，把个人 AI 从演示推进到可复现的工程实践。",
        "以任务成功率评价真实完成能力",
        "任务集版本",
    ),
)
SOLUTION_HREFS = [f"/solarpunk/{document[0]}/" for document in SOLUTION_DOCS]


class ParsedPage(HTMLParser):
    def __init__(self, html: str) -> None:
        super().__init__()
        self.links: list[dict[str, str | None]] = []
        self.stylesheet_hrefs: list[str] = []
        self.canonical_hrefs: list[str] = []
        self.meta_descriptions: list[str] = []
        self.meta_refresh: list[str] = []
        self.ids: set[str] = set()
        self.svg_count = 0
        self._text: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = dict(attrs)
        if tag == "a":
            self.links.append(attributes)
        if tag == "link" and attributes.get("rel") == "stylesheet":
            if href := attributes.get("href"):
                self.stylesheet_hrefs.append(href)
        if tag == "link" and attributes.get("rel") == "canonical":
            if href := attributes.get("href"):
                self.canonical_hrefs.append(href)
        if tag == "meta" and attributes.get("http-equiv") == "refresh":
            if content := attributes.get("content"):
                self.meta_refresh.append(content)
        if tag == "meta" and attributes.get("name") == "description":
            self.meta_descriptions.append(attributes.get("content") or "")
        if element_id := attributes.get("id"):
            self.ids.add(element_id)
        if tag == "svg":
            self.svg_count += 1

    def handle_data(self, data: str) -> None:
        self._text.append(data)

    @property
    def text(self) -> str:
        return " ".join(" ".join(self._text).split())


def read_page(relative_path: str) -> tuple[str, ParsedPage]:
    html = (SITE_ROOT / relative_path).read_text(encoding="utf-8")
    page = ParsedPage(html)
    page.feed(html)
    page.close()
    return html, page


def assert_quant_lab_absent(test: unittest.TestCase, page: ParsedPage) -> None:
    for link in page.links:
        href = link.get("href") or ""
        test.assertFalse(
            href.startswith(("/dashboard", "/snail-cafe/lab")),
            f"Retained pages must not link to the retired Quant Lab: {href}",
        )


class SolarPunkContractTest(unittest.TestCase):
    def assert_shared_footer(self, page: ParsedPage) -> None:
        for href in (
            "https://creativecommons.org/licenses/by-sa/4.0/deed.zh-hans",
            "https://github.com/FreelanceSnail",
        ):
            self.assertTrue(
                any(link.get("href") == href for link in page.links),
                f"The shared footer must link to {href}",
            )

    def test_home_identity_and_primary_navigation(self) -> None:
        _, page = read_page("index.html")

        self.assertIn("SolarPunkAI", page.text)
        self.assert_shared_footer(page)
        for section_id in ("manifesto", "solutions", "boundaries"):
            self.assertIn(section_id, page.ids)
            self.assertTrue(
                any(link.get("href") == f"#{section_id}" for link in page.links),
                f"Home navigation must link to #{section_id}",
            )
        self.assertTrue(
            any(link.get("href") == "/snail-cafe/" for link in page.links),
            "SolarPunkAI navigation must expose the Snail Cafe entrance",
        )
        assert_quant_lab_absent(self, page)

    def test_home_presents_the_manifesto_open_workshop_and_first_solution(self) -> None:
        _, page = read_page("index.html")

        for principle in (
            "低门槛普惠",
            "数字退出权",
            "尊重自主选择",
            "任务成功优先于口号",
            "公开实证与复用优先",
        ):
            self.assertIn(principle, page.text)
        for boundary in ("不反商业闭源", "不是中心化托管云", "不承诺绝对安全"):
            self.assertIn(boundary, page.text)

        self.assertIn("open-architecture", page.ids)
        self.assertIn("数据主权层", page.text)
        self.assertTrue(
            any(link.get("href") == "/solarpunk/data-sovereignty/" for link in page.links),
            "The first solution card must link to its generated document",
        )
        self.assertNotIn("最新文章", page.text)
        self.assertNotIn("SolarPunkAI Box", page.text)

    def test_solution_document_preserves_its_editorial_contract(self) -> None:
        html, page = read_page("solarpunk/data-sovereignty/index.html")

        self.assertIn("数据主权层", page.text)
        self.assertIn("数据层 / DATA", page.text)
        self.assert_shared_footer(page)
        self.assertNotIn("SolarPunkAI Box", page.text)
        self.assertIn(
            "把对话、知识与配置保存在用户可读取、可备份的本地开放格式中。",
            page.text,
        )
        for highlight in (
            "Markdown、JSON 与 SQLite 等可审计格式优先",
            "原始数据、派生索引与缓存分层保存",
            "导出与恢复纳入常规验收，而非事后补救",
        ):
            self.assertIn(highlight, page.text)
        for rendered_markdown in ("原始资料", "派生索引", "运行缓存", "personal-ai-data/"):
            self.assertIn(rendered_markdown, page.text)
        self.assertIn("<article", html)
        self.assertIn("<aside", html)
        self.assertNotIn("highlights:", page.text)

        for section_id in ("manifesto", "solutions", "boundaries"):
            self.assertTrue(
                any(link.get("href") == f"/#{section_id}" for link in page.links),
                f"Document navigation must return to /#{section_id}",
            )
        self.assertTrue(
            any(link.get("href") == "/#solutions" for link in page.links),
            "The document must offer a route back to the solution shelf",
        )

    def test_home_lists_all_five_solution_cards_in_order(self) -> None:
        _, page = read_page("index.html")

        solution_links = [
            link.get("href")
            for link in page.links
            if (link.get("href") or "").startswith("/solarpunk/")
        ]
        self.assertEqual(SOLUTION_HREFS, solution_links)
        for _, title, category, summary, _, _ in SOLUTION_DOCS:
            self.assertIn(title, page.text)
            self.assertIn(category, page.text)
            self.assertIn(summary, page.text)

    def test_all_solution_documents_render_content_and_adjacent_navigation(self) -> None:
        for index, (slug, title, category, summary, highlight, body_marker) in enumerate(SOLUTION_DOCS):
            with self.subTest(slug=slug):
                html, page = read_page(f"solarpunk/{slug}/index.html")

                self.assertGreater(len(page.text), 300)
                self.assertIn(title, page.text)
                self.assertIn(category, page.text)
                self.assertIn(summary, page.text)
                self.assertIn(highlight, page.text)
                self.assertIn(body_marker, page.text)
                self.assertIn("<article", html)
                self.assertIn("<aside", html)
                self.assertNotIn("highlights:", page.text)
                self.assertNotIn("SolarPunkAI Box", page.text)
                self.assert_shared_footer(page)
                self.assertTrue(
                    any(link.get("href") == "/#solutions" for link in page.links),
                    "Every document must offer a route back to the solution shelf",
                )

                previous_href = SOLUTION_HREFS[index - 1] if index > 0 else None
                next_href = SOLUTION_HREFS[index + 1] if index + 1 < len(SOLUTION_HREFS) else None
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


class SnailCafeContractTest(unittest.TestCase):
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
        self.assertIn("← SolarPunkAI", page.text)
        for href in (
            "/snail-cafe/",
            "/snail-cafe/blog/",
            "/snail-cafe/about/",
            "/",
        ):
            self.assertTrue(
                any(link.get("href") == href for link in page.links),
                f"Snail Cafe navigation must link to {href}",
            )
        assert_quant_lab_absent(self, page)
        for href in ("#manifesto", "#solutions", "#boundaries"):
            self.assertFalse(
                any(link.get("href") == href for link in page.links),
                f"Snail Cafe navigation must not reuse the SolarPunkAI anchor {href}",
            )
        self.assertIn('href="/feed.xml"', html)
        self.assertIn("https://github.com/FreelanceSnail", html)

    def test_cafe_home_preserves_original_content_in_the_new_context(self) -> None:
        html, page = read_page("snail-cafe/index.html")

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

    def test_cafe_archive_and_about_are_complete_and_isolated(self) -> None:
        archive_html, archive = read_page("snail-cafe/blog/index.html")
        self.assert_cafe_context(archive_html, archive)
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


class StylesheetContractTest(unittest.TestCase):
    def test_generated_stylesheet_matches_the_source(self) -> None:
        source = SITE_ROOT.parent / "assets/css/site.css"
        generated = SITE_ROOT / "assets/css/site.css"
        self.assertEqual(
            source.read_bytes(),
            generated.read_bytes(),
            "Jekyll must not replace the site stylesheet with a theme asset",
        )

    def test_all_layouts_cache_bust_the_shared_stylesheet(self) -> None:
        for route in ("index.html", "snail-cafe/index.html", "404.html", "blog/index.html"):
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
