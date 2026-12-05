import unittest
from rebar_bbs import unit_weight_kg_per_m, RebarEntry, generate_bbs_report


class TestRebarBBS(unittest.TestCase):
    def test_unit_weight_12mm_and_16mm(self):
        self.assertAlmostEqual(unit_weight_kg_per_m(12), 0.888, places=3)
        self.assertAlmostEqual(unit_weight_kg_per_m(16), 1.578, places=3)

    def test_bar_count_and_weight(self):
        entry = RebarEntry(
            label="Test Bars",
            diameter_mm=10,
            straight_length_m=2.0,
            spacing_mm=150,
            distribution_span_m=3.0,
            hooks_90_deg=0,
        )
        summary = entry.summary()
        self.assertEqual(summary["bars"], 21)
        self.assertAlmostEqual(summary["total_length_m"], 42.0, places=2)
        self.assertAlmostEqual(summary["total_weight_kg"], 25.89, places=2)

    def test_report_with_wastage(self):
        entry = RebarEntry("Test", 10, 2.0, 150, 3.0, 0)
        report = generate_bbs_report([entry], wastage_percent=3.0)
        self.assertAlmostEqual(report["total_kg"], 25.89 * 1.03, places=1)


if __name__ == "__main__":
    unittest.main()
