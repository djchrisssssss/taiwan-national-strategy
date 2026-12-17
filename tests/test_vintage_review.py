"""Check the fixed 2026-12-16 sample, both appendices and selected calculations."""
import hashlib
import unittest
from collections import Counter
from datetime import date

from scripts import fulltext_evidence as evidence
from scripts import vintage_review as review
from scripts.validate_repository import period_end


class VintageReviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows, cls.stats, cls.sources = review.load_data()

    def test_baseline_selection_and_dispositions(self):
        # A shallow checkout need not fetch fe4037f. The digest is over sorted
        # "id date" lines from its annual and quarterly observations >366 days old.
        original = [r["id"] + " " + r["previous_period"] for r in self.rows if r["decision"] != "new"]
        self.assertEqual(len(original), 118)
        self.assertEqual(hashlib.sha256("\n".join(sorted(original)).encode()).hexdigest(),
                         "a86f9947a7b58ea3088bb6e41451e0f389a33abd86cea0413b8302ff29200c56")
        self.assertEqual(len(set(r["id"] for r in self.rows)), len(self.rows))
        self.assertEqual(Counter(r["decision"] for r in self.rows),
                         dict(update=26, scope=31, keep=14, hold=47, new=4))
        older = Counter(r["decision"] for r in self.rows
                        if (date(2026, 12, 16) - period_end(r["period"])).days > 366)
        self.assertEqual(older, dict(update=5, scope=11, keep=14, hold=47))

    def test_value_period_and_source(self):
        recovered = {r["id"]: r for r in review.reassessed() if r["decision"] == "recover"}
        self.assertEqual(set(recovered), {"ch09-007", "ch11-007", "ch13-012"})
        bindings = evidence.read("references/fulltext-statistics.json")
        for row in self.rows:
            key = row["id"]
            with self.subTest(key=key):
                item = self.stats[key]
                for field in ("period", "metric_zh", "zh", "en", "sources"):
                    self.assertTrue(row[field].strip())
                if key in recovered:
                    # The frozen snapshot must still show a withheld value and its old source.
                    before = recovered[key]
                    self.assertEqual((row["decision"], row["value"]), ("hold", "unverified"))
                    for field in ("period", "unit"):
                        self.assertEqual(row[field], before["prior_" + field])
                    self.assertEqual(row["sources"].split()[0], before["prior_source"])
                    self.assertTrue(item["verified"])
                    self.assertIn(key, bindings)
                    continue
                self.assertEqual((row["period"], row["value"], row["unit"]),
                                 (item["date"], str(item["value"]), item["unit"]))
                sources = [self.sources[n] for n in row["sources"].split()]
                self.assertEqual(item["source"]["url"], sources[0]["url"])
                self.assertTrue(all(key[:4] in s["chapters_cited"] for s in sources))
                self.assertEqual(item["verified"], row["decision"] != "hold")
                if row["decision"] == "hold":
                    self.assertNotIn(key, bindings)
                    self.assertEqual(row["value"], "unverified")
                else:
                    self.assertTrue(sources[0]["locator"])
                    self.assertNotEqual(row["value"], "unverified")
                if row["decision"] == "keep":
                    self.assertEqual(row["previous_period"], row["period"])

    def test_bilingual_appendices(self):
        for lang in ("zh-TW", "en"):
            current = (review.ROOT / "docs" / lang / "vintage-review.md").read_text(encoding="utf-8")
            self.assertEqual(current, review.render(lang, self.rows, self.stats, self.sources))
            self.assertEqual(current.count("\n| ch"), len(self.rows))

    def test_unmarked_withdrawn_claims(self):
        # Historical text had these figures outside the machine-readable markers.
        phrases = {"en": ["approximately 10 countries have legalized", "program has invested over $100 million",
                          "Pilot phase across 29 nations", "imports for wheat (99.9%)"],
                   "zh-TW": ["約有 10 個國家已將", "N3）計畫已投資超過 1 億美元",
                             "29 國試驗階段", "小麥進口依賴度接近 100%（99.9%）"]}
        for path in evidence.DOCS:
            body = evidence.HEADING.split(path.read_text(encoding="utf-8"))[0]
            for phrase in phrases[path.parent.name]:
                self.assertFalse(phrase in body, phrase)

    def test_conversions_and_derived_observations(self):
        for key, number in [("ch02-008", "6,522.5"), ("ch10-001", "5.074296"),
                            ("ch10-007", "277.1"), ("ch11-002", "40.6")]:
            self.assertEqual(evidence.display_value(self.stats[key], "en"), (number, "NT$ billion"))
        self.assertEqual(evidence.display_value(self.stats["ch13-001"], "en"),
                         ("2.314", "million messages, strict lower bound"))
        self.assertAlmostEqual(sum(self.stats[k]["value"] for k in ("ch06-009", "ch06-010", "ch06-011")), 100)
        self.assertEqual(self.stats["ch07-005"]["value"], round(7781 * 100000 / 23299132, 1))
        self.assertEqual(self.stats["ch09-013"]["value"], 639962 + 485110)
        self.assertEqual(self.stats["ch15-014"]["value"], 198258 + 49018)
