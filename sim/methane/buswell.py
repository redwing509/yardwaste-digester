"""Engine A: Buswell-Boyle stoichiometry from elemental analysis.

CaHbOcNdSe + (a - b/4 - c/2 + 3d/4 + e/2) H2O
    -> (a/2 + b/8 - c/4 - 3d/8 - e/4) CH4
     + (a/2 - b/8 + c/4 + 3d/8 + e/4) CO2 + d NH3 + e H2S

Boyle's form as written in Brown et al. (2020, Biomass Bioenergy 138:105570)
and Orangun et al. (2021, Energies 14:1952, eq. 1-2); sulphur term as in
Boyle (1977). Molar gas volume 22.414 L/mol (0 C, 1 atm).

Assumes complete conversion of the analysed organic matter and ignores CO2
held in the liquid as bicarbonate, so the CH4 share is the gas generated,
not the gas leaving a real digester. Status: run, not validated.
"""
from __future__ import annotations

MW = {"C": 12.011, "H": 1.008, "O": 15.999, "N": 14.007, "S": 32.06}
MOLAR_VOLUME_L = 22.414


def mix(parts):
    """Mass-weighted elemental mix. ``parts`` = [(composition, weight), ...]."""
    total = sum(w for _, w in parts)
    if abs(total - 1.0) > 1e-9:
        raise ValueError(f"weights must sum to 1, got {total}")
    out = {}
    for comp, w in parts:
        for el, v in comp.items():
            out[el] = out.get(el, 0.0) + w * v
    return out


def predict(comp: dict) -> dict:
    """Mass composition (any consistent basis, ash excluded) -> gas prediction.

    Returns CH4 share of CH4+CO2, H2S share of total gas, theoretical
    methane yield (L CH4 per g of the analysed organic mass, i.e. per g VS
    when the composition is ash-free) and the formula normalised to N = 1.
    """
    for el in comp:
        if el not in MW:
            raise KeyError(el)
    mol = {el: comp.get(el, 0.0) / MW[el] for el in MW}
    a, b, c, d, e = (mol[k] for k in ("C", "H", "O", "N", "S"))
    n_ch4 = a / 2 + b / 8 - c / 4 - 3 * d / 8 - e / 4
    n_co2 = a / 2 - b / 8 + c / 4 + 3 * d / 8 + e / 4
    if a <= 0 or n_ch4 <= 0 or n_co2 < 0:
        raise ValueError("composition gives no physical CH4/CO2 split")
    mass = sum(comp.get(el, 0.0) for el in MW)
    formula = {el: (mol[el] / d if d else None) for el in MW}
    return {
        "ch4_frac": n_ch4 / (n_ch4 + n_co2),
        "h2s_frac_total": e / (n_ch4 + n_co2 + e),
        "tmy_l_per_g": MOLAR_VOLUME_L * n_ch4 / mass,
        "formula_per_N": formula,
    }
