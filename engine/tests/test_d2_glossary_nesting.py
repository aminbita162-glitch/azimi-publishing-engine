"""Tests for defect D2: glossary terms replaced in a single pass so markers never nest."""

import re
import unittest

from engine.render.document import _replace_glossary_terms


GLOSSARY = {
    "cascading failure": "cascading-failure",
    "failure": "failure",
    "approval gate": "approval-gate",
    "gate": "gate",
}


class GlossarySinglePassTests(unittest.TestCase):
    def test_reproduction_yields_two_non_nested_markers(self):
        text = "A cascading failure needs an approval gate."
        result = _replace_glossary_terms(text, GLOSSARY)
        self.assertEqual(result, "A [[gloss-cascading-failure]] needs an [[gloss-approval-gate]].")
        markers = re.findall(r"\[\[gloss-[a-z-]+\]\]", result)
        self.assertEqual(len(markers), 2)
        for m in markers:
            self.assertEqual(m.count("[["), 1)

    def test_lone_short_term_still_links(self):
        result = _replace_glossary_terms("A failure occurred.", GLOSSARY)
        self.assertEqual(result, "A [[gloss-failure]] occurred.")

    def test_term_inside_inline_code_is_untouched(self):
        result = _replace_glossary_terms("Use `failure` to debug.", GLOSSARY)
        self.assertEqual(result, "Use `failure` to debug.")

    def test_existing_reference_is_untouched(self):
        result = _replace_glossary_terms("See [[gloss-failure]] for details.", GLOSSARY)
        self.assertEqual(result, "See [[gloss-failure]] for details.")

    def test_two_adjacent_terms(self):
        result = _replace_glossary_terms("The approval gate and cascading failure are linked.", GLOSSARY)
        self.assertIn("[[gloss-approval-gate]]", result)
        self.assertIn("[[gloss-cascading-failure]]", result)
        self.assertNotIn("[[gloss-failure]]", result)
        self.assertNotIn("[[gloss-gate]]", result)

    def test_term_at_start_and_end(self):
        result = _replace_glossary_terms("Cascading failure is a gate.", GLOSSARY)
        self.assertTrue(result.startswith("[[gloss-cascading-failure]]"))
        self.assertTrue(result.endswith("[[gloss-gate]]."))

    def test_no_more_brackets_than_markers_plus_pre_existing(self):
        cases = [
            ("A cascading failure needs an approval gate.", GLOSSARY),
            ("A failure occurred.", GLOSSARY),
            ("Use `failure` to debug.", GLOSSARY),
            ("See [[gloss-failure]] for details.", GLOSSARY),
            ("The approval gate and cascading failure are linked.", GLOSSARY),
            ("Cascading failure is a gate.", GLOSSARY),
            ("Plain text with no terms.", GLOSSARY),
            ("A [[gloss-gate]] and a failure.", GLOSSARY),
        ]
        for text, glossary in cases:
            with self.subTest(text=text):
                result = _replace_glossary_terms(text, glossary)
                pre_existing = text.count("[[")
                inserted = len(re.findall(r"\[\[gloss-", result)) - len(re.findall(r"\[\[gloss-", text))
                total = result.count("[[")
                self.assertLessEqual(total, pre_existing + inserted,
                    f"output has {total} [[ but only {pre_existing} pre-existing + {inserted} inserted for {text!r}")


if __name__ == "__main__":
    unittest.main()
