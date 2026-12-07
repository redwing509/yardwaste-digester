"""Engines A and B on the Tanzania Kimbiji case (stdlib only). Run, not validated.

  python -m sim.methane.kimbiji_case            # prints JSON

Kimbiji feed composition is NOT reported in the opened abstract, so the
inputs are literature proxies (cited in docs/case-studies/tanzania-kimbiji).
Every number below comes from an opened source; ranges come from swapping
sources and from the unknown mixing basis of the reported 75:25 ratio.
"""
import itertools
import json

from sim.methane import buswell, nutrient_class

# Elemental analysis, % of dry matter (ash excluded by normalisation below).
ELEMENTAL = {
    # Poggio et al. 2016, Waste Manag. 53:40-54, Table 4 (UK household FW, GW)
    "FW_poggio2016": {"C": 48.8, "H": 7.2, "N": 3.3, "S": 0.10, "O": 33.1},
    "GW_poggio2016": {"C": 34.7, "H": 4.5, "N": 2.0, "S": 0.03, "O": 27.2},
    # Orangun et al. 2021, Energies 14:1952, Table 1 (food waste)
    "FW_orangun2021": {"C": 47.0, "H": 7.3, "N": 2.7, "S": 0.2, "O": 42.9},
    # Brown et al. 2020, Biomass Bioenergy 138:105570, Table 3 (fresh verge grass mean)
    "GW_brown2020": {"C": 41.1, "H": 5.4, "N": 2.1, "S": 0.2, "O": 33.4},
}
FW_SETS = ("FW_poggio2016", "FW_orangun2021")
GW_SETS = ("GW_poggio2016", "GW_brown2020")

# Poggio et al. 2016 Table 5, fractionation of total VS (kg/kg VS).
BIOCHEM = {
    "FW": {"carbohydrate": 0.478, "protein": 0.257, "lipid": 0.236, "vfa": 0.029},
    "GW": {"carbohydrate": 0.646, "protein": 0.207, "lipid": 0.128, "vfa": 0.019},
}
# Poggio et al. 2016 Table 7, model X batch fit: biodegradable COD share fd
# and first-order hydrolysis constant khyd (1/d).
FD = {"FW": 0.747, "GW": 0.300}
KHYD = {"FW": 1.09, "GW": 0.682}

FOOD_SHARE = (0.65, 0.75, 0.85)   # 0.75 reported; basis (wet/VS) not reported
HRT_D = (30, 40, 60)              # not reported; assumption


def _norm(c):
    s = sum(c.values())
    return {k: v / s for k, v in c.items()}


def engine_a():
    rows = []
    for fw, gw, x in itertools.product(FW_SETS, GW_SETS, FOOD_SHARE):
        comp = buswell.mix([(_norm(ELEMENTAL[fw]), x),
                            (_norm(ELEMENTAL[gw]), 1 - x)])
        r = buswell.predict(comp)
        rows.append({"fw": fw, "gw": gw, "food_share": x,
                     "ch4_pct": 100 * r["ch4_frac"],
                     "tmy_l_per_kg_vs": 1000 * r["tmy_l_per_g"]})
    return rows


def _groups(name, vfa_as, gw_lipid_override=None):
    g = dict(BIOCHEM[name])
    if name == "GW" and gw_lipid_override is not None:
        # Poggio 2016 sec. 3.1: GW lipid (12.8 % VS) likely inflated by lignin;
        # ECN/Phyllis averages "around 5%". Move the excess to carbohydrate.
        g["carbohydrate"] += g["lipid"] - gw_lipid_override
        g["lipid"] = gw_lipid_override
    vfa = g.pop("vfa")
    if vfa_as == "carbohydrate":
        g["carbohydrate"] += vfa
    return g


def engine_b():
    rows = []
    for x, vfa_as, gwl, hrt, reactor in itertools.product(
            FOOD_SHARE, ("none", "carbohydrate"), (None, 0.05), HRT_D,
            ("cstr", "pfr")):
        ch4 = biogas = y = 0.0
        for name, w in (("FW", x), ("GW", 1 - x)):
            r = nutrient_class.predict(_groups(name, vfa_as, gwl),
                                       digestibility=FD[name],
                                       k_hyd_per_d=KHYD[name], hrt_d=hrt,
                                       reactor=reactor)
            ch4 += w * r["ch4_l_per_kg_vs_ultimate"]
            biogas += w * r["biogas_l_per_kg_vs_ultimate"]
            y += w * r["ch4_l_per_kg_vs"]
        rows.append({"food_share": x, "vfa_as": vfa_as, "gw_lipid": gwl,
                     "hrt_d": hrt, "reactor": reactor,
                     "ch4_pct": 100 * ch4 / biogas, "ch4_l_per_kg_vs": y})
    return rows


def summary(rows, key):
    vals = [r[key] for r in rows]
    return {"min": min(vals), "max": max(vals)}


def main():
    a, b = engine_a(), engine_b()
    central_a = [r for r in a if r["food_share"] == 0.75]
    central_b = [r for r in b if r["food_share"] == 0.75 and r["hrt_d"] == 40
                 and r["vfa_as"] == "none" and r["gw_lipid"] is None
                 and r["reactor"] == "cstr"][0]
    out = {
        "status": "run, not validated",
        "engine_a": {"ch4_pct": summary(a, "ch4_pct"),
                     "ch4_pct_at_75_25": summary(central_a, "ch4_pct"),
                     "tmy_l_per_kg_vs": summary(a, "tmy_l_per_kg_vs"),
                     "rows": a},
        "engine_b": {"ch4_pct": summary(b, "ch4_pct"),
                     "ch4_l_per_kg_vs": summary(b, "ch4_l_per_kg_vs"),
                     "central": central_b, "rows": b},
    }
    print(json.dumps(out, indent=1))
    return out


if __name__ == "__main__":
    main()
