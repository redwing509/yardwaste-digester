import unittest

from sim.methane import nutrient_class as nc


class NutrientClassTests(unittest.TestCase):
    def test_table_values_are_fnr_2010_table_2_3(self):
        self.assertEqual(nc.FNR_2010_TABLE_2_3["protein"], (700.0, 0.71))
        self.assertEqual(nc.FNR_2010_TABLE_2_3["lipid"], (1250.0, 0.68))
        self.assertEqual(nc.FNR_2010_TABLE_2_3["carbohydrate"], (790.0, 0.50))

    def test_fnr_grass_silage_worked_example(self):
        # FNR 2010 Table 2.5: 517.1 L biogas and 274.5 L CH4 from 0.0694
        # protein, 0.0255 fat and 0.5527 carbohydrate (kg digestible per kg
        # DM). FNR's worked example multiplies these per-kg-DM masses
        # directly, although the table header says "per kg VS".
        r = nc.predict({"protein": 0.0694, "lipid": 0.0255,
                        "carbohydrate": 0.5527}, digestibility=1.0)
        self.assertAlmostEqual(r["biogas_l_per_kg_vs_ultimate"], 517.1, delta=0.6)
        self.assertAlmostEqual(r["ch4_l_per_kg_vs_ultimate"], 274.5, delta=0.6)
        self.assertAlmostEqual(r["ch4_frac"], 274.5 / 517.1, delta=0.002)

    def test_pure_carbohydrate_is_fifty_percent(self):
        r = nc.predict({"carbohydrate": 1.0})
        self.assertAlmostEqual(r["ch4_frac"], 0.50)

    def test_cstr_first_order_conversion(self):
        self.assertAlmostEqual(nc.conversion(1.0, 9.0, "cstr"), 0.9)
        self.assertAlmostEqual(nc.conversion(0.0, 9.0, "cstr"), 0.0)

    def test_plug_flow_beats_cstr(self):
        self.assertGreater(nc.conversion(0.5, 10.0, "pfr"),
                           nc.conversion(0.5, 10.0, "cstr"))

    def test_yield_scales_with_digestibility_and_conversion(self):
        full = nc.predict({"carbohydrate": 1.0}, digestibility=1.0)
        half = nc.predict({"carbohydrate": 1.0}, digestibility=0.5,
                          k_hyd_per_d=1.0, hrt_d=9.0)
        self.assertAlmostEqual(half["ch4_l_per_kg_vs"],
                               full["ch4_l_per_kg_vs_ultimate"] * 0.5 * 0.9)

    def test_unknown_class_rejected(self):
        with self.assertRaises(KeyError):
            nc.predict({"lignin": 1.0})

    def test_fractions_over_one_rejected(self):
        with self.assertRaises(ValueError):
            nc.predict({"carbohydrate": 0.8, "lipid": 0.4})


if __name__ == "__main__":
    unittest.main()
