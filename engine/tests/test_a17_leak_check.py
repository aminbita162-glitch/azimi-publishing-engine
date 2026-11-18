"""A17 audit check: output has no template or numbering leaks."""
import io
import unittest

import yaml
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

from engine.audit import audit_pdf
from engine.schemas.meta import parse_meta
from engine.tests.support import META


def _meta():
    return parse_meta(yaml.safe_load(META))


def _a17(report):
    return next(c for c in report.checks if c.id == "A17")


def _text_pdf(*lines: str) -> bytes:
    """A single-page PDF with the given lines of text."""
    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=A4)
    c.setFont("Helvetica", 10)
    y = 700
    for line in lines:
        c.drawString(72, y, line)
        y -= 20
    c.showPage()
    c.save()
    return buf.getvalue()


def _outline_pdf(title: str) -> bytes:
    """A single-page PDF with one outline entry of the given title."""
    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=A4)
    c.setFont("Helvetica", 10)
    c.drawString(72, 700, "Body text for the page.")
    c.bookmarkPage("bm1")
    c.addOutlineEntry(title, "bm1", level=0)
    c.showPage()
    c.save()
    return buf.getvalue()


class A17LeakCheckTests(unittest.TestCase):
    def test_clean_text_passes(self):
        report = audit_pdf(_text_pdf("A clean paragraph of body text."), _meta(), ())
        self.assertTrue(_a17(report).passed)

    def test_double_brace_id_fails(self):
        report = audit_pdf(_text_pdf("Heading {{#ch-example}}"), _meta(), ())
        a17 = _a17(report)
        self.assertFalse(a17.passed)
        self.assertTrue(any("page 1" in i and "double-brace" in i for i in a17.issues))

    def test_glossary_marker_fails(self):
        report = audit_pdf(_text_pdf("Text [[gloss-term]] here"), _meta(), ())
        a17 = _a17(report)
        self.assertFalse(a17.passed)
        self.assertTrue(any("page 1" in i and "glossary" in i for i in a17.issues))

    def test_leftover_reference_fails(self):
        report = audit_pdf(_text_pdf("See [[some-id]] for details"), _meta(), ())
        a17 = _a17(report)
        self.assertFalse(a17.passed)
        self.assertTrue(any("page 1" in i and "reference" in i for i in a17.issues))

    def test_double_number_outline_fails(self):
        report = audit_pdf(_outline_pdf("3.6 2.6 Secret Redaction"), _meta(), ())
        a17 = _a17(report)
        self.assertFalse(a17.passed)
        self.assertTrue(any("double number" in i for i in a17.issues))

    def test_nested_list_negative_passes(self):
        report = audit_pdf(_text_pdf("result = [[1, 2], [3, 4]]"), _meta(), ())
        self.assertTrue(_a17(report).passed)

    def test_shell_test_negative_passes(self):
        report = audit_pdf(_text_pdf("if [[ -f file ]]; then"), _meta(), ())
        self.assertTrue(_a17(report).passed)

    def test_template_syntax_negative_passes(self):
        report = audit_pdf(_text_pdf("{{ name }}"), _meta(), ())
        self.assertTrue(_a17(report).passed)


if __name__ == "__main__":
    unittest.main()
