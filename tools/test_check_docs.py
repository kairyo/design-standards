# SPDX-License-Identifier: MIT
# Copyright (c) 2026 kairyo and contributors
"""Regression tests for local Markdown section links. No network or project writes."""

from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from urllib.parse import quote

if __package__:
    from . import check_docs
else:
    import check_docs


class SectionLinks(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()
        root = patch.object(check_docs, "ROOT", self.root)
        root.start()
        self.addCleanup(root.stop)

    def check(self, files):
        errors = []
        documents = {}
        for name, content in files.items():
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
            documents[path] = check_docs.markdown_body(content, name, errors)
        count = check_docs.check_local_links(documents, errors)
        return count, errors

    def test_repository_headings_and_broken_variants(self):
        for title, fragment in (
            ("工作范围", "工作范围"),
            ("macOS 桌面控件", "macos-桌面控件"),
            ("从代码线索复核 Duo 导航", "从代码线索复核-duo-导航"),
            ("iPhone Duo 的官方指导范围", "iphone-duo-的官方指导范围"),
            ("Android TV", "android-tv"),
            ("tvOS", "tvos"),
            ("TV 2-3 与 D-pad", "tv-2-3-与-d-pad"),
        ):
            with self.subTest(fragment=fragment):
                target = f"docs/05.md#{fragment}"
                pages = {"index.md": f"[go]({target})", "docs/05.md": f"### {title}"}
                self.assertEqual(self.check(pages), (1, []))
                pages["index.md"] = f"[go]({target}-missing)"
                self.assertEqual(self.check(pages), (1, [
                    f"missing section anchor in index.md: {target}-missing"
                ]))

    def test_encoded_path_and_fragment(self):
        link = quote("示例 2.md") + "#" + quote("复跑步骤")
        pages = {"index.md": f"[go]({link})", "示例 2.md": "## 复跑步骤"}
        self.assertEqual(self.check(pages), (1, []))
        pages["示例 2.md"] = "## 已改名"
        self.assertIn("missing section anchor", self.check(pages)[1][0])
        pages["示例 2.md"] = "## 复跑步骤"
        self.assertEqual(self.check(pages), (1, []))

    def test_duplicate_headings_and_suffix_collision(self):
        pages = {"a.md": "## TV\n## TV-1\n## TV\n## TV\n[go](#tv-3)\n[bad](#tv-4)"}
        self.assertEqual(self.check(pages), (2, ["missing section anchor in a.md: #tv-4"]))

    def test_simple_formatting_spaces_and_punctuation(self):
        body = "  ## _Intro_ / **TV** 与 `task_id`！ ###\n### [API 2](other.md)"
        self.assertEqual(check_docs.heading_anchors(body), {"intro--tv-与-task_id", "api-2"})

    def test_literal_identifier_is_not_emphasis(self):
        body = "## _API_ ``__init__``\n[`call`](#api-__init__) [bad](#api-init)"
        self.assertEqual(self.check({"a.md": body}),
                         (2, ["missing section anchor in a.md: #api-init"]))

    def test_emphasis_around_code_preserves_only_literal_underscores(self):
        for title in ("_API `__init__`_", "__API `__init__`__", "_API ``__init__``_"):
            with self.subTest(title=title):
                self.assertEqual(check_docs.heading_anchors("## " + title), {"api-__init__"})

    def test_inline_backticks_do_not_hide_following_heading(self):
        body = "```[code](#bad)```\n## Next\n[go](#next)"
        self.assertEqual(self.check({"a.md": body}), (1, []))

    def test_fenced_examples_do_not_create_links_or_anchors(self):
        for marker in ("````", "~~~~"):
            with self.subTest(marker=marker):
                body = f"{marker}md\n{marker[:3]}\n# Fake\n[code](#bad)\n{marker}\n[go](#fake)"
                self.assertEqual(self.check({"a.md": body}),
                                 (1, ["missing section anchor in a.md: #fake"]))

    def test_unclosed_fence_is_reported(self):
        self.assertEqual(self.check({"a.md": "~~~\n# Fake"}),
                         (0, ["unbalanced fenced code: a.md"]))

    def test_registered_source_still_requires_exact_level_two_heading(self):
        for title in ("### S33", "## s33", "```md\n## S33\n```"):
            with self.subTest(title=title):
                self.assertEqual(self.check({"a.md": f"{title}\n[go](#s33)"}),
                                 (1, ["missing source anchor in a.md: #s33"]))
        self.assertEqual(self.check({"a.md": "## S33\n[go](#s33)"}), (1, []))

    def test_file_and_skill_package_checks_still_apply(self):
        src = "skills/adaptive-ui-review/SKILL.md"
        pages = {src: "[out](../../a.md#ok) [gone](gone.md#ok)", "a.md": "## OK"}
        self.assertEqual(self.check(pages), (2, [
            f"skill-local link escapes package in {src}: ../../a.md#ok",
            f"invalid local target in {src}: gone.md#ok",
        ]))

    def test_external_fragments_stay_out_of_local_lookup(self):
        self.assertEqual(self.check({"a.md": "[go](https://example.org/page#remote)"}), (0, []))


if __name__ == "__main__":
    unittest.main()
