"""Engine B: empirical gas yield per digestible substance group + first-order kinetics.

Gas yields and CH4 shares are FNR, Guide to Biogas (5th ed., 2010), Table 2.3
("Specific biogas yield and methane concentration of the respective
substance groups"): digestible protein 700 L/kg VS at 71 % CH4, digestible
fat 1,250 L/kg VS at 68 %, digestible carbohydrates 790 L/kg VS at 50 %.
FNR states the method "is only suitable for estimating" yields; the higher
CH4 share for protein reflects CO2 bound by released ammonia, so this is
an empirical table, not Buswell stoichiometry.

Retention time: first-order hydrolysis, conversion kθ/(1+kθ) for an ideal
CSTR or 1-exp(-kθ) for plug flow. Status: run, not validated.
"""
from __future__ import annotations

import math

FNR_2010_TABLE_2_3 = {
    "protein": (700.0, 0.71),
    "lipid": (1250.0, 0.68),
    "carbohydrate": (790.0, 0.50),
}


def conversion(k_per_d: float, hrt_d: float, reactor: str = "cstr") -> float:
    x = k_per_d * hrt_d
    if reactor == "cstr":
        return x / (1 + x)
    if reactor == "pfr":
        return 1 - math.exp(-x)
    raise ValueError(reactor)


def predict(fractions_of_vs: dict, digestibility: float = 1.0,
            k_hyd_per_d: float | None = None, hrt_d: float | None = None,
            reactor: str = "cstr") -> dict:
    """``fractions_of_vs``: kg substance group per kg VS (sum <= 1).

    ``digestibility`` is applied equally to every group (the case uses the
    COD-based biodegradable fraction fd). If k and HRT are given, the yield
    is scaled by the first-order conversion.
    """
    if sum(fractions_of_vs.values()) > 1.0 + 1e-9:
        raise ValueError("substance-group fractions exceed 1 kg/kg VS")
    biogas = ch4 = 0.0
    for group, f in fractions_of_vs.items():
        y, share = FNR_2010_TABLE_2_3[group]
        biogas += f * y
        ch4 += f * y * share
    conv = 1.0
    if k_hyd_per_d is not None and hrt_d is not None:
        conv = conversion(k_hyd_per_d, hrt_d, reactor)
    return {
        "ch4_frac": ch4 / biogas,
        "biogas_l_per_kg_vs_ultimate": biogas * digestibility,
        "ch4_l_per_kg_vs_ultimate": ch4 * digestibility,
        "ch4_l_per_kg_vs": ch4 * digestibility * conv,
        "conversion": conv,
    }
