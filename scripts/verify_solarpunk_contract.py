#!/usr/bin/env python3
"""Verify the public SolarPunkAI contract in Jekyll's generated _site output."""

from html.parser import HTMLParser
from pathlib import Path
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
        self.ids: set[str] = set()
        self.svg_count = 0
        self._text: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = dict(attrs)
        if tag == "a":
            self.links.append(attributes)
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


if __name__ == "__main__":
    if not SITE_ROOT.is_dir():
        raise SystemExit("_site/ is missing; run `bundle exec jekyll build` first.")
    unittest.main()
