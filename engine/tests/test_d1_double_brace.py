"""Tests for defect D1: double-brace heading ids are rejected, scaffold template fixed."""

import tempfile
import shutil
import unittest
from pathlib import Path

from engine.build.parser import Heading, parse
from engine.errors import ContentError
from engine.lint import lint
from engine.tools_core import CONTENT_TEMPLATE, scaffold_document
from engine.build.builder import build_document
from engine.tests.support import make_project


class DoubleBraceHeadingTests(unittest.TestCase):
    def test_double_brace_heading_raises_content_error(self):
        with self.assertRaisesRegex(ContentError, "line 1:.*single braces"):
            parse("# Title {{#ch-example}}\n")

    def test_single_brace_id_still_parses(self):
        blocks = parse("# Title {#ch-example}\n")
        self.assertEqual(blocks[0], Heading(line=1, level=1, text="Title", ref_id="ch-example", numbered=True))

    def test_nonum_still_parses(self):
        blocks = parse("# Title {#ch-example .nonum}\n")
        self.assertEqual(blocks[0], Heading(line=1, level=1, text="Title", ref_id="ch-example", numbered=False))

    def test_heading_without_attributes_unchanged(self):
        blocks = parse("# Title\n")
        self.assertEqual(blocks[0], Heading(line=1, level=1, text="Title", ref_id=None, numbered=True))

    def test_double_brace_with_trailing_spaces_rejected(self):
        with self.assertRaisesRegex(ContentError, "line 1:.*single braces"):
            parse("# Title {{#ch-example}}  \n")

    def test_scaffold_round_trip(self):
        base = tempfile.mkdtemp()
        try:
            root = make_project(Path(base))
            doc_dir = "courses/test-scaffold"
            scaffold_document(root, doc_dir, "Test Scaffold", "Test Author")
            content = (root / doc_dir / "content.md").read_text(encoding="utf-8")
            self.assertNotIn("{{", content)
            blocks = parse(content)
            issues = lint(blocks, forbidden=())
            self.assertEqual(issues, [])
            result = build_document(root, doc_dir)
            self.assertGreater(result.pages, 0)
        finally:
            shutil.rmtree(base)

    def test_scaffold_template_uses_single_braces(self):
        self.assertNotIn("{{#", CONTENT_TEMPLATE)
        self.assertIn("{#ch-first}", CONTENT_TEMPLATE)


if __name__ == "__main__":
    unittest.main()
