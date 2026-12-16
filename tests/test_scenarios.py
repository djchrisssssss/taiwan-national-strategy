"""Regressions for the published assumptions and independent feasibility checks."""

import unittest
from copy import deepcopy
from unittest.mock import patch

from scripts import scenario_model as model
from scripts import validate_repository as validator


class ScenarioTests(unittest.TestCase):
    def setUp(self):
        self.spec = model.read("data/scenarios/assumptions.json")
        self.records = model.rows("data/dependencies/matrix.csv")
        self.anchors = model.rows("data/scenarios/ndc-2026.csv")

    def test_graph_direction_ties_and_evidence_sensitivity(self):
        ranking = model.network(self.records)
        self.assertEqual(len(self.records), 37)
        self.assertEqual(sum(r["out_weight"] for r in ranking), sum(r["in_weight"] for r in ranking))
        self.assertEqual([(r["ch"], r["out_weight"], r["targets"], r["without_H"],
                           r["best"], r["worst"]) for r in ranking[:3]],
                         [(5, 15, 6, 6, 1, 1), (8, 12, 6, 0, 2, 2), (14, 10, 5, 0, 3, 3)])
        self.assertEqual([r["ch"] for r in sorted(ranking, key=lambda r: -r["without_H"])[:3]],
                         [5, 10, 6])

    def test_invalid_rows(self):
        for change in ({"weight": "4"}, {"basis": ""}, {"mechanism_en": ""}, {"to_ch": "1"}):
            with self.assertRaises(ValueError):
                model.edges([dict(self.records[0], **change)])
        with self.assertRaises(ValueError):
            model.edges(self.records + [self.records[0]])
        with self.assertRaises(ValueError):
            model.population(self.anchors + [self.anchors[0]], self.spec)
        with self.assertRaises(ValueError):
            model.population([dict(self.anchors[0], total_k=42)] + self.anchors[1:], self.spec)

    def test_projection_anchors_and_interpolation(self):
        rows = model.population(self.anchors, self.spec)
        self.assertEqual(len(rows), 18)
        self.assertTrue(all(r["capacity_index"] == 100 for r in rows if r["year"] == 2026))
        base = {r["year"]: r for r in rows if r["scenario"] == "baseline"}
        self.assertEqual(base[2035]["working_k"], 14159)
        self.assertEqual(base[2050]["working_k"], (11562 + 8917) / 2)
        self.assertEqual(base[2050]["older_k"], 7530)
        self.assertEqual(base[2050]["potential_support"], 1.36)
        self.assertEqual({r["scenario"]: r["capacity_index"] for r in rows if r["year"] == 2050},
                         {"pressure": 32.6, "baseline": 41.9, "retention": 51.0})

    def test_first_year_renewal_and_staff_constraint(self):
        plan = model.allocate(self.spec, 300000, 500)
        self.assertEqual((plan["cash_sites"], plan["sites"], plan["spent"], plan["hours"]),
                         (12, 10, 250000, 440))
        self.assertEqual((plan["renewal"], plan["three_year"]), (188000, 626000))
        self.assertEqual(model.allocate(self.spec, 300000, 520)["spent"], 298400)
        self.assertEqual(model.allocate(self.spec, 300000, 500, 20)["available"], 0)
        self.assertEqual(model.allocate(self.spec, 299999, 500, 20)["sites"], 8)
        self.assertEqual(model.allocate(self.spec, 0, 120)["spent"], 0)
        self.assertEqual(model.allocate(self.spec, 56400, 119)["sites"], 0)
        self.assertEqual(model.allocate(self.spec, 56400, 120)["sites"], 2)
        for args in ((-1, 1), (1, -1), (0, 0, -1)):
            with self.assertRaises(ValueError):
                model.allocate(self.spec, *args)

    def test_whole_class_fees_and_staffing(self):
        for name, cap in (("campus", 40), ("offsite", 70)):
            for shock in (0, 20):
                for money, hours in self.spec["plans"].values():
                    result = model.group_contract(self.spec, name, money, hours, shock)
                    feasible = []
                    for n in range(2, 102, 2):
                        cost = 8000 + 18000*n + ((n*4 + cap-1)//cap)*cap*2600
                        if cost * (100 + shock) <= money*100 and 40+40*n <= hours:
                            feasible.append(n)
                    self.assertEqual(result["sites"], max(feasible, default=0))
                    self.assertEqual(result["booked"], result["used"] + result["vacant"])
                    self.assertLessEqual(result["first_year_ntd"], money)
        self.assertEqual(model.group_contract(self.spec, "campus", 292000, 500)["sites"], 10)
        self.assertEqual(model.group_contract(self.spec, "campus", 291999, 500)["sites"], 8)
        self.assertEqual(model.group_contract(self.spec, "campus", 432000, 520)["classes"], 2)
        self.assertEqual(model.group_contract(self.spec, "offsite", 150000, 500)["first_year_ntd"], 0)

    def test_optimum_matches_enumeration(self):
        for money, hours in self.spec["plans"].values():
            for shock in (0, 20):
                r = model.allocate(self.spec, money, hours, shock)
                feasible = [n for n in range(2, 100, 2)
                            if (8000 + 24200 * n) * (100 + shock) <= money * 100
                            and 40 + 40 * n <= hours]
                self.assertEqual(r["sites"], max(feasible, default=0))

    def test_reviews_and_prerequisites(self):
        actions = model.rows("data/recommendations.csv")
        data = model.program_reviews(actions, self.spec)
        self.assertEqual([sum(r[key] for r in data) for key in ("domains", "low_hours", "high_hours")],
                         [16, 256, 512])
        broken = deepcopy(actions)
        broken[0]["depends_on"] = "P1"
        with self.assertRaises(ValueError):
            model.program_reviews(broken, self.spec)

    def test_same_host_different_page_fails_for_other_statistics_too(self):
        mapping = validator.parse_statistic_reference_map()
        registry = {"entries": model.read("references/source-registry.json")["registry"]}
        src = next(r for r in registry["entries"] if r["source_id"] == "src-256")
        src["url"] += "?unrelated"
        errors = []
        validator.validate_statistics_source_links(registry, mapping, errors)
        self.assertTrue(any("ch02-002" in text for text in errors))

    def test_inputs_and_rendered_outputs_agree(self):
        errors = []
        model.verify(errors)
        self.assertEqual(errors, [])
        spec = deepcopy(self.spec)
        spec["reference_rates"]["training_ntd"] = "src-224"
        original = model.read
        with patch.object(model, "read", side_effect=lambda p: spec if p.endswith("assumptions.json") else original(p)):
            model.verify(errors)
        self.assertTrue(any("cost references" in text for text in errors))


if __name__ == "__main__":
    unittest.main()
