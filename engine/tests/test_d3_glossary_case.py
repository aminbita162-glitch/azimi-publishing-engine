"""Tests for defect D3: glossary terms print with the letter case of the source text."""

import unittest

from engine.render.document import _replace_glossary_terms
from engine.render.inline import to_markup, reference_ids, LINK_COLOR
from engine.errors import ContentError


GLOSSARY = {
    "cascading failure": "cascading-failure",
    "failure": "failure",
    "approval gate": "approval-gate",
    "gate": "gate",
}

REFS = {
    "gloss-cascading-failure": "Cascading Failure",
    "gloss-failure": "Failure",
    "gloss-approval-gate": "Approval Gate",
    "gloss-gate": "Gate",
}


class GlossaryCasePreservationTests(unittest.TestCase):
    def test_lowercase_source_word_keeps_lowercase(self):
        replaced = _replace_glossary_terms("A failure occurred.", GLOSSARY)
        markup = to_markup(replaced, refs=REFS)
        self.assertIn("failure</a>", markup)
        self.assertNotIn("Failure</a>", markup)

    def test_capitalized_source_word_keeps_capital(self):
        replaced = _replace_glossary_terms("A Failure occurred.", GLOSSARY)
        markup = to_markup(replaced, refs=REFS)
        self.assertIn("Failure</a>", markup)

    def test_sentence_initial_term_keeps_its_case(self):
        replaced = _replace_glossary_terms("Failure is a problem.", GLOSSARY)
        markup = to_markup(replaced, refs=REFS)
        self.assertTrue(markup.startswith('<a href="#gloss-failure"'))
        self.assertIn("Failure</a>", markup)

    def test_mixed_case_in_multi_word_term_kept_as_written(self):
        replaced = _replace_glossary_terms("A Cascading Failure happened.", GLOSSARY)
        markup = to_markup(replaced, refs=REFS)
        self.assertIn("Cascading Failure</a>", markup)

    def test_link_target_and_color_unchanged(self):
        replaced = _replace_glossary_terms("A failure occurred.", GLOSSARY)
        markup = to_markup(replaced, refs=REFS)
        self.assertIn(f'href="#gloss-failure"', markup)
        self.assertIn(f'color="{LINK_COLOR}"', markup)

    def test_plain_marker_still_prints_glossary_label(self):
        markup = to_markup("A [[gloss-failure]] occurred.", refs=REFS)
        self.assertIn("Failure</a>", markup)

    def test_unknown_id_raises_cross_reference_error(self):
        with self.assertRaisesRegex(ContentError, "unknown cross-reference"):
            to_markup("A [[gloss-nonexistent]] occurred.", refs=REFS)

    def test_reference_ids_returns_slug_for_both_forms(self):
        ids = reference_ids("[[gloss-failure]] and [[gloss-failure|Failure]]")
        self.assertEqual(ids, ["gloss-failure", "gloss-failure"])


if __name__ == "__main__":
    unittest.main()
