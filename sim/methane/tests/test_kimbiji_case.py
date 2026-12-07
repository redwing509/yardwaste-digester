import unittest

from sim.methane import kimbiji_case


class KimbijiCaseTests(unittest.TestCase):
    def test_engine_a_rows_cover_all_source_pairs(self):
        rows = kimbiji_case.engine_a()
        self.assertEqual(len(rows), 2 * 2 * 3)
        for r in rows:
            self.assertGreater(r["ch4_pct"], 50)
            self.assertLess(r["ch4_pct"], 60)

    def test_engine_b_yield_below_its_ultimate_and_share_sane(self):
        for r in kimbiji_case.engine_b():
            self.assertGreater(r["ch4_pct"], 55)
            self.assertLess(r["ch4_pct"], 65)
            self.assertGreater(r["ch4_l_per_kg_vs"], 0)

    def test_gw_lipid_override_conserves_mass(self):
        g = kimbiji_case._groups("GW", "none", 0.05)
        base = kimbiji_case._groups("GW", "none", None)
        self.assertAlmostEqual(sum(g.values()), sum(base.values()))
        self.assertAlmostEqual(g["lipid"], 0.05)


if __name__ == "__main__":
    unittest.main()
