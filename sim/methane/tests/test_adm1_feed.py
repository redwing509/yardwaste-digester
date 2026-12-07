import unittest

from sim.methane import adm1_feed


class Adm1FeedMappingTests(unittest.TestCase):
    """Influent mapping only; no QSDsan import and no integration."""

    def setUp(self):
        self.fw = adm1_feed.POGGIO_2016["FW"]

    def test_cod_conserved(self):
        inf = adm1_feed.influent_kg_m3(self.fw, cod_kg_m3=100.0)
        parts = ["X_ch", "X_pr", "X_li", "X_I", "S_ac"]
        self.assertAlmostEqual(sum(inf[p] for p in parts), 100.0, places=6)

    def test_inert_share_is_one_minus_fd(self):
        inf = adm1_feed.influent_kg_m3(self.fw, cod_kg_m3=100.0)
        vfa = 100.0 * self.fw["vfa_cod_share"]
        self.assertAlmostEqual(inf["X_I"], (100.0 - vfa) * (1 - self.fw["fd"]),
                               places=6)

    def test_mix_weights_must_sum_to_one(self):
        with self.assertRaises(ValueError):
            adm1_feed.mix_feeds([("FW", 0.75), ("GW", 0.20)])

    def test_mix_75_25_is_between_parents(self):
        m = adm1_feed.mix_feeds([("FW", 0.75), ("GW", 0.25)])
        self.assertLess(m["fd"], adm1_feed.POGGIO_2016["FW"]["fd"])
        self.assertGreater(m["fd"], adm1_feed.POGGIO_2016["GW"]["fd"])

    def test_mix_composition_weights_degradable_cod(self):
        P = adm1_feed.POGGIO_2016
        m = adm1_feed.mix_feeds([("FW", 0.75), ("GW", 0.25)])
        wf = 0.75 * P["FW"]["cod_kg_kg"] * P["FW"]["fd"]
        wg = 0.25 * P["GW"]["cod_kg_kg"] * P["GW"]["fd"]
        want = (P["FW"]["ch"] * wf + P["GW"]["ch"] * wg) / (wf + wg)
        self.assertAlmostEqual(m["ch"], want)
        self.assertAlmostEqual(m["ch"] + m["pr"] + m["li"], 1.0, places=6)

    def test_gas_fraction_from_flows(self):
        # 64 kg COD CH4 = 1 kmol; 12 kg C CO2 = 1 kmol
        self.assertAlmostEqual(adm1_feed.ch4_frac(64.0, 12.0), 0.5)

    def test_module_does_not_import_qsdsan(self):
        import sys
        self.assertNotIn("qsdsan", sys.modules)


if __name__ == "__main__":
    unittest.main()
