"""Engine C: the repository's QSDsan/EXPOsan ADM1 CSTR, fed from a biochemical
fractionation instead of the BSM2 influent.

Reuses ``exposan.adm.system.create_system`` (the same engine as
``sim/models/adm1_cstr.py``); only the influent and reactor flow are new.
Feed data: Poggio et al. (2016), Waste Management 53:40-54, Tables 4, 5 and
7 (model X, batch fit), UK household food waste (FW) and green waste (GW).

The influent mapping and gas arithmetic are stdlib only; ``run`` imports
exposan lazily and refuses unless YWSIM_ALLOW_INTEGRATION=1.
ADM1 kinetic constants are Rosen & Jeppsson (2006) values at 35 C; QSDsan
adjusts equilibria and gas solubility to T but not the kinetic rates.
Status: run, not validated.
"""
from __future__ import annotations

import os

# Poggio et al. 2016. cod_share_*: % of CODth from elemental analysis
# (Table 5); vfa_cod_share = CODth from VFA/alcohols / total CODth (Table 5);
# fd, k_hyd: model X batch fit (Table 7); tan_mg_kg, cod_kg_kg: Table 4/5;
# san_M: Table 6. Values are for UK household wastes, not Kimbiji feed.
POGGIO_2016 = {
    "FW": {"cod_kg_kg": 0.453, "vfa_cod_share": 0.013 / 0.453,
           "ch": 0.363, "pr": 0.202, "li": 0.435,
           "fd": 0.747, "k_hyd": 1.09, "tan_mg_kg": 528.0, "san_M": 0.012},
    "GW": {"cod_kg_kg": 0.397, "vfa_cod_share": 0.006 / 0.397,
           "ch": 0.547, "pr": 0.191, "li": 0.262,
           "fd": 0.300, "k_hyd": 0.682, "tan_mg_kg": 630.0, "san_M": 0.004},
}
_KEYS = ("vfa_cod_share", "ch", "pr", "li", "fd", "k_hyd", "tan_mg_kg", "san_M")


def mix_feeds(parts):
    """Mix POGGIO_2016 feeds by wet-mass weight; COD-weighted properties."""
    total = sum(w for _, w in parts)
    if abs(total - 1.0) > 1e-9:
        raise ValueError(f"weights must sum to 1, got {total}")
    cod = sum(POGGIO_2016[n]["cod_kg_kg"] * w for n, w in parts)
    out = {"cod_kg_kg": cod}
    P = POGGIO_2016
    deg = sum(P[n]["cod_kg_kg"] * P[n]["fd"] * w for n, w in parts)
    for k in _KEYS:
        if k in ("tan_mg_kg", "san_M"):        # per kg wet feed
            out[k] = sum(P[n][k] * w for n, w in parts)
        elif k in ("ch", "pr", "li", "k_hyd"):  # describe degradable COD
            out[k] = sum(P[n][k] * P[n]["cod_kg_kg"] * P[n]["fd"] * w
                         for n, w in parts) / deg
        else:                                   # share of total COD
            out[k] = sum(P[n][k] * P[n]["cod_kg_kg"] * w
                         for n, w in parts) / cod
    return out


def influent_kg_m3(feed: dict, cod_kg_m3: float) -> dict:
    """COD-basis ADM1 influent (kg COD/m3) for a feed at total COD cod_kg_m3."""
    vfa = cod_kg_m3 * feed["vfa_cod_share"]
    part = cod_kg_m3 - vfa
    deg = part * feed["fd"]
    return {"S_ac": vfa, "X_ch": deg * feed["ch"], "X_pr": deg * feed["pr"],
            "X_li": deg * feed["li"], "X_I": part * (1 - feed["fd"])}


def ch4_frac(ch4_kgcod_d: float, co2_kgc_d: float) -> float:
    n_ch4 = ch4_kgcod_d / 64.0   # 64 g COD per mol CH4
    n_co2 = co2_kgc_d / 12.0     # QSDsan S_IC is on a carbon basis
    return n_ch4 / (n_ch4 + n_co2)


def run(feed: dict, wet_kg_per_m3: float, hrt_d: float, T_C: float,
        t_days: int = 200, V_liq: float = 3400.0) -> dict:
    if os.environ.get("YWSIM_ALLOW_INTEGRATION") != "1":
        raise RuntimeError("set YWSIM_ALLOW_INTEGRATION=1 to integrate")
    import numpy as np
    from chemicals.elements import molecular_weight as get_mw
    from exposan.adm import system as S

    cod = feed["cod_kg_kg"] * wet_kg_per_m3
    conc = {k: 1e-6 for k in ("S_su", "S_aa", "S_fa", "S_va", "S_bu",
                              "S_pro", "S_h2", "S_ch4", "S_I", "X_c")}
    conc.update(influent_kg_m3(feed, cod))
    conc["S_IN"] = feed["tan_mg_kg"] * wet_kg_per_m3 / 1e6   # kg N/m3
    conc["S_IC"] = 1e-6
    conc["S_cat"] = 1e-6
    conc["S_an"] = feed["san_M"] * wet_kg_per_m3 / 1000.0   # kmol/m3, diluted
    Q = V_liq / hrt_d
    S.Q = Q
    S.Temp = 273.15 + T_C
    k = feed["k_hyd"]
    sys = S.create_system(
        inf_kwargs={"concentrations": conc, "units": ("m3/d", "kg/m3")},
        adm_kwargs={"q_ch_hyd": k, "q_pr_hyd": k, "q_li_hyd": k})
    sys.simulate(state_reset_hook="reset_cache", t_span=(0, t_days),
                 t_eval=np.arange(0, t_days + 5, 5), method="BDF")
    AD = sys.path[0]
    bg, eff = AD.outs
    ch4 = bg.imass["S_ch4"] * 24
    co2 = bg.imass["S_IC"] * 24
    vs_kg_d = Q * wet_kg_per_m3 * 0.2745   # Poggio Table 4: FW 274.4, GW 274.6 g VS/kg
    return {"hrt_d": hrt_d, "T_C": T_C, "wet_kg_m3": wet_kg_per_m3,
            "olr_kgcod_m3_d": cod / hrt_d,
            "ch4_frac": ch4_frac(ch4, co2),
            "ch4_l_per_kg_vs": ch4 / 64.0 * 1000 * 22.414 / vs_kg_d,
            "pH": eff.pH, "S_ac_mg_L": eff.iconc["S_ac"],
            "S_IN_mg_L": eff.iconc["S_IN"]}
