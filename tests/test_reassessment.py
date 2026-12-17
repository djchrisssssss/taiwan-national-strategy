"""Closed cohort, publication parity, local controls and cost switching values."""
import hashlib
import json
import unittest
from collections import Counter
from datetime import date, datetime, timezone
from unittest.mock import patch

from scripts import policy_evaluation as model
from scripts import reassessment
from scripts import vintage_review as review
from scripts import validate_repository as validator


class ReassessmentTest(unittest.TestCase):
    def test_review_date_at_taiwan_midnight(self):
        before = datetime(2026, 12, 16, 15, 59, 59, tzinfo=timezone.utc)
        after = datetime(2026, 12, 16, 16, 0, 0, tzinfo=timezone.utc)
        self.assertEqual(validator.taiwan_review_date(before), date(2026, 12, 16))
        self.assertEqual(validator.taiwan_review_date(after), date(2026, 12, 17))
        with self.assertRaises(ValueError):
            validator.taiwan_review_date(before.replace(tzinfo=None))
        errors = []
        validator.validate_statistics_freshness(errors, [], validator.taiwan_review_date(before))
        self.assertTrue(any("as_of 2026-12-17 is in the future" in line for line in errors))

    def test_fixed_cohort_and_current_use(self):
        vintage, stats, sources = review.load_data()
        rows = review.reassessed()
        bindings = json.loads((review.ROOT / "references/fulltext-statistics.json").read_text())
        # Sorted ID, period and source ID from the 55 unverified records at 41ca058.
        snapshot = sorted(" ".join(row[f] for f in ("id", "prior_period", "prior_source"))
                          for row in rows)
        self.assertEqual(hashlib.sha256("\n".join(snapshot).encode()).hexdigest(),
                         "77705e925aed6604058d648ac646b988d2353366a038153e0804ee2b0d18fec1")
        self.assertEqual(len({row["id"] for row in rows}), 55)
        self.assertEqual(Counter(row["decision"] for row in rows),
                         dict(recover=3, alternate=12, retire=25, open=15))
        old_holds = {r["id"] for r in vintage if r["decision"] == "hold"}
        self.assertEqual(len({r["id"] for r in rows} - old_holds), 8)
        self.assertEqual({row["id"] for row in rows if row["decision"] != "recover"},
                         {k for k, v in stats.items() if not v["verified"]})
        targets = set()
        for r in rows:
            key = r["id"]
            active = r["used_ids"].split()
            refs = r["sources"].split()
            with self.subTest(key=key):
                self.assertTrue(r["zh"].strip() and r["en"].strip())
                self.assertIn(r["prior_source"], refs)
                self.assertTrue(all(key[:4] in sources[i]["chapters_cited"] for i in refs))
                self.assertEqual(bool(active), r["decision"] in ("recover", "alternate"))
                if r["decision"] == "recover":
                    self.assertEqual(active, [key])
                else:
                    self.assertNotIn(key, bindings)
                    self.assertEqual(stats[key]["value"], "unverified")
                    self.assertEqual(stats[key]["source"]["url"], sources[r["prior_source"]]["url"])
                    self.assertEqual(stats[key]["date"], r["prior_period"])
                    self.assertNotIn(key, active)
                    targets.update(active)
                for target in active:
                    self.assertTrue(stats[target]["verified"])
                    self.assertIn(bindings[target]["source_id"], refs)
        self.assertEqual(len(targets), 14)
        # Five pre-existing measures. ECFA uses a new ID with an existing source.
        existing = {"ch13-024", "ch13-025", "ch13-026", "ch15-011", "ch15-013"}
        self.assertEqual(targets - existing, {"ch02-015", "ch02-016", "ch05-024", "ch06-016",
                                              "ch11-015", "ch11-016", "ch13-027", "ch13-028", "ch13-029"})
        for key, value, period in (("ch09-007", 38, "2024-12-19"),
                                   ("ch11-007", 11000, "2024-05-18"),
                                   ("ch13-012", 1, "2025")):
            self.assertEqual((stats[key]["value"], stats[key]["date"]), (value, period))

    def test_parallel_ledgers(self):
        for language in ("zh-TW", "en"):
            published = (review.ROOT / "docs" / language / "reassessment.md").read_text()
            self.assertEqual(published, reassessment.render(language))
            self.assertEqual(published.count("\n| ch"), 55)
            self.assertEqual(published.count("\n- "), 7)


class EvaluationTest(unittest.TestCase):
    def test_checked_in_outputs_and_source_ids(self):
        with patch.object(model, "fetch", side_effect=AssertionError("offline mode")):
            for name, content in model.outputs().items():
                self.assertEqual((model.DIR / name).read_text(), content)
        for name in ("alerts", "local-cases", "village-counts", "water-coverage", "dsp-taiwan"):
            for row in model.read(name + ".csv"):
                self.assertIn(row["source_id"], model.BIB)
        for desc in model.HASHES["files"].values():
            self.assertRegex(desc["sha256"], r"^[0-9a-f]{64}$")
            self.assertIn(desc["source_id"], model.BIB)

    def test_cases_stay_separate(self):
        alerts = model.read("alerts.csv")
        counts = model.read("village-counts.csv")
        self.assertEqual((len(alerts), len(counts)), (12, 24))
        cases = {r["case"]: r for r in model.local_cases(alerts, counts)}
        self.assertEqual({k: r["households_sep"] for k, r in cases.items()},
                         dict(U1=6893, R1=370, I1=276, U3=5405, R3=1341, I3=1464))
        self.assertEqual({r["villages"] for r in cases.values()}, {1, 3})
        self.assertEqual(cases["U1"]["source_id"], cases["U3"]["source_id"])
        self.assertEqual(cases["I3"]["age65plus_pct"], round(100 * 938 / 3925, 1))
        for r in counts:
            self.assertLessEqual(int(r["age65plus"]), int(r["population"]))
        with self.assertRaises(ValueError):
            model.local_cases(alerts + alerts[:1], counts)
        with self.assertRaises(ValueError):
            model.local_cases(alerts, counts + counts[:1])
        with self.assertRaises(ValueError):
            model.local_cases([dict(r, case="U1") if r["case"] == "U3" else r for r in alerts], counts)

    def test_tables_match_both_texts(self):
        for language in ("zh-TW", "en"):
            doc = (model.ROOT / "docs" / language / "full-text.md").read_text()
            section = doc.split("\n## 17.9 ")[1].split("\n---")[0]
            lines = [line for line in section.splitlines() if line.startswith("| ")]
            for r in model.read("local-cases.csv"):
                line, = [line for line in lines if line.startswith("| " + r["case"] + " ")]
                self.assertIn(r["date"][5:].replace("-", "/"), line)
                fields = ("villages", "households_sep", "households_nov", "persons_sep", "age65plus_sep")
                expected = [f"{int(r[k]):,}" for k in fields] + [r["age65plus_pct"] + "%"]
                self.assertEqual(line.strip("| ").split(" | ")[2:], expected)
            for r in model.read("water-coverage.csv"):
                self.assertEqual(r["period"], "unknown")
                self.assertEqual(round(100 * int(r["served"]) / int(r["population"]), 2), float(r["pct"]))
                self.assertIn(r["pct"] + "%", section)
            actual = [x.strip("| ").split(" | ")[3:] for x in lines if x.startswith(("| 100 ", "| 300 "))]
            expected = [[f"{int(r[k]):,}" for k in ("fees", "economic_ntd", "extra")]
                        + [f"{float(r['ntd_per_extra']):.2f}", r["minimum_extra"]]
                        for r in model.read("incremental-costs.csv") if r["gain_pp"] == "5"]
            self.assertEqual(actual, expected)

    def test_cost_thresholds(self):
        spec = model.HASHES["experiment"]
        rows = model.scenarios(spec)
        self.assertEqual(len(rows), 40)
        for row in rows:
            extra = row["extra"]
            self.assertEqual(row["economic_ntd"], row["fees"] + row["staff"])
            self.assertEqual(row["meets_cap"], int(extra >= row["minimum_extra"]))
            if extra <= 0:
                self.assertEqual(row["ntd_per_extra"], "")
        old, new = [r for r in rows if r["network"] == "off" and r["n"] == 300 and r["gain_pp"] == 5]
        self.assertEqual((old["minimum_extra"], old["ntd_per_extra"], old["meets_cap"]), (10, 120.27, 1))
        self.assertEqual((new["minimum_extra"], new["ntd_per_extra"], new["meets_cap"]), (20, 253.6, 0))
        self.assertEqual(200 * old["extra"] - old["economic_ntd"], 1196)
        self.assertEqual(new["deposit_excluded"], 5000)
        local, = [r for r in model.scenarios(dict(spec, hours=12))
                  if (r["n"], r["gain_pp"], r["account"], r["network"]) == (300, 5, "existing", "off")]
        self.assertEqual((local["economic_ntd"], local["minimum_extra"], local["ntd_per_extra"]),
                         (3372, 17, 224.8))
        self.assertEqual(model.compare(2000, 210, 220, 200)["meets_cap"], 1)
        with self.assertRaises(ValueError):
            model.scenarios(dict(spec, sample_per_village=1000))

    def test_dsp_sample(self):
        years = model.read("dsp-taiwan.csv")
        self.assertEqual([int(r["year"]) for r in years], list(range(2017, 2026)))
        for r in years:
            self.assertGreaterEqual(int(r["tw_raters"]), 4)
            self.assertEqual((r["rank"], r["ties_other"]), ("1", "0"))
            self.assertGreater(int(r["overlaps_other"]), 0)
        last = years[-1]
        self.assertEqual([last[f] for f in ("eligible", "tw_raters", "estimate", "overlaps_other")],
                         ["149", "4", "-3.876", "6"])

    def test_score_direction_and_ties(self):
        lines = ["country_text_id,year,v2smfordom,v2smfordom_nr,v2smfordom_codelow,v2smfordom_codehigh"]
        for year in range(2017, 2026):
            for code, score, nr in (("TWN", -2, 4), ("AAA", -2, 5), ("BBB", -4, 3),
                                    ("CCC", -3, 7), ("DDD", 1, 5), ("EEE", "NA", 7)):
                lines.append(f"{code},{year},{score},{nr},{score},{score}")
        for r in model.survey("\n".join(lines).encode()):
            self.assertEqual((r["rank"], r["ties_other"], r["overlaps_other"], r["eligible"]), (2, 1, 1, 4))
