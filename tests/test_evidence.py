"""Regression tests for bilingual claims, using read-only fixtures and in-memory edits."""

import re
import unittest
from collections import Counter
from unittest.mock import patch

from scripts import fulltext_evidence as evidence
from scripts import validate_repository as validator


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.key = "ch14-007"
        self.tag = "0.695<!--stat:ch14-007:2025:births per woman-->"
        self.points = {
            self.key: dict(value=0.695, date="2025", unit="births per woman", verified=True)
        }

    def check_value(self, text):
        errors = []
        bindings = {self.key: dict(occurrences=1)}
        evidence.check_markers(text, self.points, bindings, "fixture", errors)
        return errors

    def test_exact_value(self):
        self.assertEqual(self.check_value(self.tag), [])

    def test_value_period_unit_and_missing_marker(self):
        for altered in ("0.695", self.tag * 2, self.tag.replace("695", "690"),
                        self.tag.replace("2025", "2024"), self.tag.replace("woman", "couple")):
            with self.subTest(altered=altered):
                self.assertTrue(self.check_value(altered))

    def test_unverified_item_cannot_appear_as_a_bound_value(self):
        self.points[self.key]["verified"] = False
        self.assertTrue(self.check_value(self.tag))

    def test_withdrawn_data_permitted_but_false_verification_rejected(self):
        errors = []
        evidence.validate_evidence(errors)
        self.assertEqual(errors, [])
        original_read = evidence.read

        def altered_read(path):
            data = original_read(path)
            for point in data.get("statistics", []):
                if point["id"] == "ch13-014":
                    point["verified"] = True
            return data

        with patch.object(evidence, "read", altered_read):
            evidence.validate_evidence(errors)
        self.assertTrue(any("ch13-014" in error for error in errors))

    def test_legacy_statistic_references(self):
        points = {"ch07-001": {"verified": True}, "ch07-002": {"verified": False}}
        for marker, valid in [("[ch7-001]", True), ("[ch07-001]", True),
                              ("[ch7-002]", False), ("[ch07-002]", False),
                              ("[ch7-999]", False)]:
            with self.subTest(marker=marker):
                errors = []
                evidence.check_markers(marker, points, {}, "fixture", errors)
                self.assertEqual(not errors, valid)

    def test_customs_population_and_gold_arithmetic(self):
        values = {
            p["id"]: p["value"]
            for path in (evidence.ROOT / "data/statistics").glob("*.json")
            for p in evidence.read(path)["statistics"]
        }
        # ROC 113 in customs tables 4, 8 and 9. Amounts in US$ million.
        self.assertEqual(values["ch09-008"], 474925 + 394350)
        self.assertEqual(values["ch15-009"], 111362 + 46659)
        self.assertEqual(values["ch15-011"], round(100 * 165042 / 474925, 2))
        # The dashboard file uses US$100 million throughout.
        self.assertEqual(values["ch15-005"], round(100 * 74.0 / 1650.42, 2))
        self.assertEqual(values["ch15-012"], round(100 * 82.0 / 2091.68, 2))
        self.assertEqual(values["ch14-018"], sum(values[f"ch14-{i:03}"] for i in (19, 20, 21)))
        self.assertEqual(round(values["ch14-020"] / values["ch14-021"], 2), 3.26)
        self.assertEqual(round(values["ch09-010"] * 31.1034768), 424)

    def test_wrong_source_even_on_same_host(self):
        original_read = evidence.read

        def altered_read(path):
            data = original_read(path)
            for point in data.get("statistics", []):
                if point["id"] == self.key:
                    point["source"]["url"] += "?wrong_document"
            return data

        errors = []
        with patch.object(evidence, "read", altered_read):
            evidence.validate_evidence(errors)
        self.assertTrue(any(self.key in error for error in errors))

    def test_reference_identity_and_section_order_are_enforced(self):
        original = validator.parse_fulltext
        with patch.object(validator, "parse_fulltext") as parse:
            zh, en = (original(path) for path in validator.FULLTEXT_FILES.values())
            en["references"][277] += " changed"
            en["sections"][0][1].append(277)
            parse.side_effect = [zh, en]
            errors = []
            validator.validate_fulltext_citations(errors, [])
        self.assertTrue(any("shared catalog" in error for error in errors))
        self.assertTrue(any("Citation order" in error for error in errors))

    def test_numbers_in_parallel_sections(self):
        # Order varies with translation. Citation sequences have a separate, stricter check.
        docs = [path.read_text() for path in evidence.DOCS]
        for section in ("5.10", "8.5", "9.8", "10.7", "10.8", "13.12", "14.8", "14.9", "14.10", "15.8", "17.6", "17.7", "17.8", "17.9"):
            with self.subTest(section=section):
                values = []
                for doc in docs:
                    heading = "\n## " + section + " "
                    self.assertEqual(doc.count(heading), 1)
                    body = doc.split(heading)[1].split("\n## ")[0]
                    body = re.sub(r"<!--.*?-->|\[\d+\]", "", body)
                    values.append(Counter(re.findall(r"\d+(?:[,.]\d+)*", body)))
                self.assertEqual(values[0], values[1])


if __name__ == "__main__":
    unittest.main()
