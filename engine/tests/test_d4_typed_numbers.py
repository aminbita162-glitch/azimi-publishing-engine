"""Tests for defect D4: typed heading numbers rejected when the engine numbers headings."""

import unittest

from engine.build.parser import parse
from engine.lint import lint
from engine.build.builder import build_document
from engine.tests.support import REAL_ROOT


class TypedNumberHeadingTests(unittest.TestCase):
    """D4: when numbering is on, a heading that starts with a dotted number is an error."""

    def _check(self, content, numbered):
        return lint(parse(content), forbidden=(), numbered=numbered)

    def test_2_6_prefix_errors_with_line_number(self):
        issues = self._check("# 2.6 Secret Redaction\n\nText.\n", numbered=True)
        self.assertEqual(len(issues), 1)
        self.assertIn("typed number", issues[0].message)
        self.assertEqual(issues[0].line, 1)

    def test_2_6_1_prefix_errors(self):
        issues = self._check("# Chapter\n\n## 2.6.1 Deep Section\n\nText.\n", numbered=True)
        self.assertEqual(len(issues), 1)

    def test_1_12_prefix_errors(self):
        issues = self._check("# 1.12 Long Title\n\nText.\n", numbered=True)
        self.assertEqual(len(issues), 1)

    def test_2024_roadmap_passes(self):
        issues = self._check("# 2024 Roadmap\n\nText.\n", numbered=True)
        self.assertEqual(issues, [])

    def test_5g_networks_passes(self):
        issues = self._check("# 5G Networks\n\nText.\n", numbered=True)
        self.assertEqual(issues, [])

    def test_nonum_heading_with_typed_number_passes(self):
        issues = self._check("# 2.6 Appendix {#app .nonum}\n\nText.\n", numbered=True)
        self.assertEqual(issues, [])

    def test_numbering_off_passes(self):
        issues = self._check("# 2.6 Secret Redaction\n\nText.\n", numbered=False)
        self.assertEqual(issues, [])

    def test_heading_without_prefix_passes(self):
        issues = self._check("# Secret Redaction\n\nText.\n", numbered=True)
        self.assertEqual(issues, [])

    def test_sample_course_still_builds(self):
        result = build_document(REAL_ROOT, "courses/ape-v2-5-0-87-cpgmre9g")
        self.assertTrue(result.audit.passed)
        self.assertGreater(result.pages, 0)


if __name__ == "__main__":
    unittest.main()
