"""End-to-end regression fixture and negative tests for the fixed defects.

The fixture is a small neutral document that exercises the engine features that
were broken by D1 through D4: numbered headings with single-brace ids, glossary
terms where one contains the other, sentence-initial glossary terms, lowercase
and capitalized forms of the same term, bullets and a table.  It must build and
pass every audit check including A17, proving the fixed engine produces a clean
PDF.

The negative tests confirm that the D1 and D4 defects still raise the specific
content error when the source is deliberately defective.
"""
import io
import re
import unittest
from pathlib import Path

from pypdf import PdfReader

from engine.build.builder import build_document
from engine.errors import ContentError
from engine.tests.support import TempProject

FIXTURE_DIR = Path(__file__).resolve().parent / "fixtures" / "regression"
FIXTURE_META = (FIXTURE_DIR / "meta.yaml").read_text(encoding="utf-8")
FIXTURE_CONTENT = (FIXTURE_DIR / "content.md").read_text(encoding="utf-8")


def _flatten_outline_titles(reader):
    titles = []
    def walk(items):
        for item in items:
            if isinstance(item, list):
                walk(item)
            else:
                titles.append(str(item.title))
    walk(reader.outline)
    return titles


class RegressionFixtureTests(unittest.TestCase):
    def test_fixture_builds_and_passes_all_audit_checks(self):
        with TempProject(content=FIXTURE_CONTENT, meta=FIXTURE_META) as root:
            result = build_document(root, "courses/doc")
        self.assertTrue(
            result.audit.passed,
            f"audit failed: {[(c.id, c.status, c.detail) for c in result.audit.checks if not c.passed]}",
        )
        a17 = next(c for c in result.audit.checks if c.id == "A17")
        self.assertTrue(a17.passed, f"A17 failed: {a17.detail}")

    def test_glossary_terms_preserve_source_letter_case(self):
        with TempProject(content=FIXTURE_CONTENT, meta=FIXTURE_META) as root:
            result = build_document(root, "courses/doc")
            reader = PdfReader(io.BytesIO(result.pdf_path.read_bytes()))
        full_text = " ".join(p.extract_text() or "" for p in reader.pages)
        normalized = " ".join(full_text.split())
        self.assertIn("a failure", normalized)
        self.assertIn("Failure is", normalized)
        self.assertIn("cascading failure", normalized)

    def test_headings_have_one_number_each(self):
        with TempProject(content=FIXTURE_CONTENT, meta=FIXTURE_META) as root:
            result = build_document(root, "courses/doc")
            reader = PdfReader(io.BytesIO(result.pdf_path.read_bytes()))
        titles = _flatten_outline_titles(reader)
        self.assertTrue(len(titles) > 0, "outline is empty")
        for title in titles:
            self.assertIsNone(
                re.match(r"\d+\.\d+(?:\.\d+)* \d+\.\d+(?:\.\d+)* ", title),
                f"Double number prefix in outline entry: {title!r}",
            )

    def test_circuit_breaker_init_renders_double_underscores(self):
        """The Circuit Breaker code block must render __init__ with double underscores.

        The inline formatter (inline.to_markup) treats ``*`` as an emphasis marker.
        If it were ever to also treat ``_`` as an emphasis marker, ``__init__``
        would be consumed as bold markup and the rendered PDF would show ``init``
        with no underscores.  This test guards against that regression by asserting
        that the exact string ``__init__`` (double underscores on both sides)
        appears in the extracted PDF text.
        """
        with TempProject(content=FIXTURE_CONTENT, meta=FIXTURE_META) as root:
            result = build_document(root, "courses/doc")
            reader = PdfReader(io.BytesIO(result.pdf_path.read_bytes()))
        full_text = "\n".join(p.extract_text() or "" for p in reader.pages)
        self.assertIn(
            "__init__",
            full_text,
            "Circuit Breaker code block must render __init__ with double underscores, "
            "not _init_ with single underscores",
        )


class NegativeDefectTests(unittest.TestCase):
    def test_d1_double_brace_heading_raises_content_error(self):
        content = "# Title {{#ch-example}}\n\nText.\n"
        with self.assertRaisesRegex(ContentError, "single braces"):
            with TempProject(content=content, meta=FIXTURE_META) as root:
                build_document(root, "courses/doc")

    def test_d4_typed_number_in_numbered_document_raises_content_error(self):
        content = "# 2.6 Secret Redaction\n\nText.\n"
        with self.assertRaisesRegex(ContentError, "typed number"):
            with TempProject(content=content, meta=FIXTURE_META) as root:
                build_document(root, "courses/doc")


if __name__ == "__main__":
    unittest.main()
