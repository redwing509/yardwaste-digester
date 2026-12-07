# VERIFICATION: three-engine check of the Kimbiji pilot (65 ± 1 vol% CH4)

Run Mon Dec 7, 2026, PST. Agreement band frozen before the runs in
[PRE-REGISTERED-BAND.md](PRE-REGISTERED-BAND.md). Raw outputs:
`results/engines-a-b.json`, `results/engine-c-adm1.json`.

**Bottom line: all three engines predict less methane than Kimbiji reported.
None reaches the frozen band (63.1 to 69.1 % CH4 of CH4 + CO2). The
three engines broadly agree with each other (about 54 to 61 %), so this is
a cross-checked under-prediction, not a validation.** The likely reason is
that the engines run on proxy UK feeds, not on Kimbiji's own feed, which
the opened abstract does not characterise (see "Why no validation").

## Engines

| Engine | Method | Existing or new | Inputs | Code |
|---|---|---|---|---|
| A | Buswell-Boyle stoichiometry from elemental analysis | **new** | C, H, O, N, S of FW and grass/GW (Poggio 2016, Orangun 2021, Brown 2020) | `sim/methane/buswell.py` |
| B | Empirical gas yield and CH4 share per digestible substance group (FNR 2010 Table 2.3) + first-order hydrolysis for HRT | **new** | carbohydrate/protein/lipid % VS, fd, khyd (Poggio 2016) | `sim/methane/nutrient_class.py` |
| C | ADM1 (IWA, Rosen & Jeppsson 2006 parameters) as an anaerobic CSTR in QSDsan/EXPOsan 1.5.3 | **existing** engine (`sim/models/adm1_cstr.py`, same `exposan.adm` system); **new** feed adapter | COD fractionation, fd, khyd, TAN, anions (Poggio 2016) | `sim/methane/adm1_feed.py`, `sim/methane/run_kimbiji_adm1.py` |

Other engines in the repository and why they are not counted: the Q-02,
Q-05 and Q-05b harness runs (QSDsan, PyADM1, jADM1_BSM, including the
"third" brewery ADM1 check) are implementations of the same ADM1 model, so
they would not be independent of engine C. `diy/src/digester/sizing.py` uses
a fixed blend BMP (180 m3 CH4/t VS) and does not respond to feed
composition. There was no stoichiometric or substance-group engine before
this change.

Independence: A uses elemental analysis and pure stoichiometry. B uses a
different input (substance groups) and empirical gas tables. C models
kinetics, acid-base chemistry and CO2 transfer. B and C share the Poggio
substance-group data and fd, and every engine shares the same proxy-feed
limitation, so their agreement does not remove that common bias.

## Prediction vs measured

Measured (Nsekela et al. 2026, abstract): 65 ± 1 vol% CH4, 33.3 ± 1 vol% CO2,
which is **66.1 %** of CH4 + CO2. Methane yield: **UNKNOWN** (not reported in
anything we could open).

| Engine | Predicted CH4, % of CH4 + CO2 (full input range) | At 75:25, central inputs | Predicted CH4 yield, L/kg VS | vs 66.1 % (band 63.1-69.1) | Label |
|---|---|---|---|---|---|
| A Buswell-Boyle | 53.6 to 56.4 | 53.7 to 56.0 (4 source pairs) | 477 to 552 (theoretical ceiling, full conversion) | **DISAGREES**, 9.7 to 12.5 points low | executed; cross-checked (A, B and C all under-predict) |
| B FNR substance groups + first order | 59.5 to 60.4 | 60.3 | 287 to 357 (HRT 30-60 d, CSTR or plug flow); 317 at 40 d CSTR | **DISAGREES**, 5.7 to 6.6 points low | executed; cross-checked |
| C ADM1 (QSDsan) | 60.5 to 60.8 | 60.8 (40 d, 28.8 °C, 250 kg/m3) | 316 to 327 | **DISAGREES**, 5.3 to 5.6 points low | executed; cross-checked |
| Measured, Kimbiji | 66.1 (65 ± 1 as reported) | | UNKNOWN | | measured |

Validated against experiment: **no** for every engine (see below).

Input ranges swept:
- A: two food-waste elemental sets × two grass/GW sets × food share 0.65,
  0.75, 0.85 (the 75:25 basis, wet or VS, is not reported).
- B: food share 0.65/0.75/0.85; VFA counted as nothing or as carbohydrate;
  GW lipid 12.8 % (as measured) or 5 % (Poggio's own caveat that lignin
  inflates lipid; "around 5%" in ECN/Phyllis); HRT 30/40/60 d; CSTR or
  plug flow.
- C: HRT 30/40/60 d (assumed; 42.5 d is the design HRT of the ARTI plant in
  Dar es Salaam); 28.8 and 30.9 °C (that plant's measured reactor means,
  used as a proxy); feed 250 or 500 kg wet per m3 influent (about 1:3 and
  1:1 feed:water, assumed). All 12 points ran; pH 6.99 to 7.34, effluent
  acetate 21 to 58 mg COD/L, so no point was acid-stressed. ADM1 kinetics
  are 35 °C values; QSDsan corrects only equilibria and gas solubility for
  temperature.

Literature yield anchors (measured, not engine output): Poggio 2016 lab
semi-continuous yields mixed 75:25 linearly give 0.75 × 449 + 0.25 × 175 =
381 L CH4/kg VS. Engines B and C (287 to 357) sit below that and A's
ceiling (477 to 552) above it, which is the expected order. None of these
can be compared with Kimbiji because its yield is UNKNOWN.

Other Tanzanian measurement: the ARTI plant in Dar es Salaam (Vögeli et al.
2009) measured 56.8 % CH4 on food waste and 66.4 % on market waste. The
engines' 54 to 61 % range sits near the food-waste value. That paper does
not give feed elemental or substance-group data either, so it is context,
not a validation.

## Why the engines are low (hypotheses, not tested)

1. **Proxy feed.** Engines run on UK household food and garden waste. A
   feed richer in lipid or protein raises the CH4 share; Kimbiji's feed
   composition is UNKNOWN.
2. **CO2 leaving in the liquid.** Gas from a floating-drum digester can be
   richer in CH4 than stoichiometry because CO2 dissolves and leaves with the
   digestate. A ignores this; C includes it for an ideal CSTR at the assumed
   dilution only.
3. **Measurement basis.** 65 + 33.3 = 98.3 %; the remaining 1.7 % and the
   analyser type and calibration are not in the abstract.
4. **Grass/leaves stand-in.** No leaf-specific composition was used.

## Why no validation

The frozen rule says a result can be "validated against experiment" only if
the feed composition, HRT, temperature and loading come from the Kimbiji
paper itself. None of those is in the opened abstract, and the full text
could not be opened legally (closed access; UHasselt server restricted;
ScienceDirect bot check). The inputs are therefore **not adequately
documented** for validation. Re-run with Kimbiji's own feed data if the
full text becomes available (author version embargo ends 2027-02-01).

## Reproduce

    python3 -m unittest discover -s sim/methane/tests -t . -v
    python3 -m sim.methane.kimbiji_case > engines-a-b.json
    YWSIM_ALLOW_INTEGRATION=1 nice -n 19 taskset -c 7 \
      /path/to/venv-with-exposan/bin/python -m sim.methane.run_kimbiji_adm1 engine-c-adm1.json

Engine C ran with Python 3.13.5, exposan 1.5.3, qsdsan 1.5.3, 200-day
integration per point (about 30 s each on one core at nice 19).

## Reviews

| Check | Reviewer | Status |
|---|---|---|
| 1 | executor self-check (unit tests, hand values) | done |
| 2 | Claude code and physics review | **pending** (Claude use on hold by owner, Dec 7, 2026) |
| 3 | free model (NVIDIA Nemotron) | see PR description |

Status of every number in this file: run, not validated.
