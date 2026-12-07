import math
import unittest

from sim.methane import buswell


class BuswellTests(unittest.TestCase):
    def test_glucose_gives_half_methane_and_known_yield(self):
        # C6H12O6 -> 3 CH4 + 3 CO2; 3 * 22.414 L / 180.156 g = 0.3733 L/g
        r = buswell.predict({"C": 6 * 12.011, "H": 12 * 1.008, "O": 6 * 15.999})
        self.assertAlmostEqual(r["ch4_frac"], 0.5, places=6)
        self.assertAlmostEqual(r["tmy_l_per_g"], 3 * 22.414 / 180.156, places=4)

    def test_methane_itself_is_pure_methane(self):
        r = buswell.predict({"C": 12.011, "H": 4 * 1.008})
        self.assertAlmostEqual(r["ch4_frac"], 1.0, places=6)

    def test_palmitic_triglyceride_matches_hand_value(self):
        # C51H98O6 (Poggio et al. 2016 Table 1 lipid formula)
        a, b, c = 51, 98, 6
        n_ch4 = a / 2 + b / 8 - c / 4
        r = buswell.predict({"C": a * 12.011, "H": b * 1.008, "O": c * 15.999})
        self.assertAlmostEqual(r["ch4_frac"], n_ch4 / a, places=6)
        self.assertGreater(r["ch4_frac"], 0.70)

    def test_boyle_nitrogen_lowers_methane(self):
        base = {"C": 48.8, "H": 7.2, "O": 33.1}
        with_n = dict(base, N=3.3)
        self.assertLess(buswell.predict(with_n)["ch4_frac"],
                        buswell.predict(base)["ch4_frac"])

    def test_mix_is_mass_weighted(self):
        a = {"C": 6 * 12.011, "H": 12 * 1.008, "O": 6 * 15.999}
        b = {"C": 12.011, "H": 4 * 1.008}
        m = buswell.mix([(a, 0.5), (b, 0.5)])
        for k in ("C", "H", "O"):
            self.assertAlmostEqual(m[k], 0.5 * a.get(k, 0) + 0.5 * b.get(k, 0))

    def test_mix_rejects_weights_not_summing_to_one(self):
        with self.assertRaises(ValueError):
            buswell.mix([({"C": 1}, 0.5), ({"C": 1}, 0.4)])

    def test_rejects_negative_methane(self):
        # pure CO2-like composition gives no methane
        with self.assertRaises(ValueError):
            buswell.predict({"C": 12.011, "O": 2 * 15.999})

    def test_poggio_food_waste_formula_reproduced(self):
        # Poggio et al. 2016 report C17.0H30.1N1O8.7 for FW (Table 4 data)
        r = buswell.predict({"C": 48.8, "H": 7.2, "N": 3.3, "S": 0.10, "O": 33.1})
        f = r["formula_per_N"]
        # Table 4 inputs are rounded, so allow ~2 %
        self.assertAlmostEqual(f["C"], 17.0, delta=0.3)
        self.assertAlmostEqual(f["H"], 30.1, delta=0.3)
        self.assertAlmostEqual(f["O"], 8.7, delta=0.1)
        self.assertTrue(math.isfinite(r["tmy_l_per_g"]))


if __name__ == "__main__":
    unittest.main()
