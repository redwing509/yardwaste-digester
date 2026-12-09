# Q-05 r3: PyADM1 solver-tolerance fix (proposed rerun, not a band change)

**Written:** Sat 28 Nov 2026, before the r3 integrations of the 15 frozen keys
(America/Los_Angeles, UTC-8). James asked (t1465u) to fix Q-05 without widening
the band, changing targets, or tuning model parameters.

`PRE-REGISTERED-BAND-Q05.md`, `config/q05-subset.json`, the pinned qsdsan rows,
the metric definitions, and the Class S / Class O limits are **unchanged**. The
official r2 verdict (FAIL, 13/15, 22 Nov 2026) stays on record.

## Root cause found

Official PyADM1 `simulate()` calls `scipy.integrate.solve_ivp(..., method=DOP853)`
with SciPy's default tolerances, `rtol = 1e-3` and `atol = 1e-6`.

- `atol = 1e-6` is larger than the liquid hydrogen state (`S_h2` about 2.4e-7
  kg COD/m3 at the brewery centre) and only ~10x below `S_gas_h2`.
- The gas-outlet valve `q_gas = k_p (P_gas - P_atm)` with `k_p = 50000 m3/d/bar`
  is very stiff. With loose error control the explicit DOP853 solver leaves the
  headspace in a step-size-limited chatter: inside one 0.25 d step `S_gas_ch4`
  zig-zags between ~1.3417 and ~1.3423 kg COD/m3 (brewery centre, t = 200 d).
- The run *looks* steady from step to step, but the gas-phase CH4 balance does
  not close. At the r2 end state (brewery centre): methane leaving
  `q_head * S_gas_ch4 = 892.885` kg COD/d versus liquid-to-gas transfer
  `k_L_a (S_ch4 - 64 K_H_ch4 p_gas_ch4) V_liq = 969.927` kg COD/d (7.9% open).
  In ADM1 eq. 34 these two must be equal at steady state.
- Because the methane mass rate is scored from the instantaneous end-of-run
  overpressure `P_gas - P_atm` (only ~0.013 bar at the brewery centre), the
  chatter is amplified exactly where the r2 FAILs occurred. This replaces the
  vapor-pressure explanation in `Q05-CH4-DIAGNOSTIC.md`, which Q-05b already
  argued against (jADM1_BSM uses the same Rosen vapor formula as PyADM1 but
  agrees with qsdsan).

Brewery centre `DGS:brewery:T35:Q170:s1`, same official PyADM1 code, method and
0.25 d steps, only the tolerances changed (diagnostic, 28 Nov 2026):

| rtol / atol | CH4_kgCOD_d | transfer | S_ac mg/L | pH |
| --- | ---: | ---: | ---: | ---: |
| 1e-3 / 1e-6 (SciPy default, r2) | 892.885 | 969.927 | 41.6082 | 6.745906 |
| 1e-6 / 1e-10 | 966.727 | 966.777 | 41.6136 | 6.745802 |
| 1e-8 / 1e-12 | 966.772 | 966.775 | 41.6136 | 6.745802 |
| 1e-10 / 1e-14 | 966.772 | 966.775 | 41.6136 | 6.745802 |

## Fix (harness only; the official PyADM1 tree is not edited)

- `src/adm1_sweep_pyadm1.py`: the existing `simulate_checked` wrapper now passes
  explicit `rtol = 1e-8`, `atol = 1e-12` (env `YWSIM_PYADM1_RTOL/ATOL` may only
  tighten past 1e-6 / 1e-10). Same `ADM1_ODE`, `DOP853`, `DAESolve()` and 0.25 d
  steps as the frozen method. It also records the gas CH4 transfer rate.
- `src/run_q05.py`: the tolerances are part of the run identity, so r2 rows are
  never reused.
- `tools/q05-check` (Rust, std only): numerical acceptance check that does not
  look at qsdsan values. Every point must (a) change by at most 1e-4 relative
  (pH 1e-4 absolute) when rerun at 100x tighter tolerances (1e-10 / 1e-14), and
  (b) close the gas-phase CH4 balance within 0.1%.

## Rule for using r3 (fixed before the r3 runs)

1. Run all 15 frozen keys at 1e-8 / 1e-12 (r3) and at 1e-10 / 1e-14 (r3-refine).
2. If `q05-check` fails for any key, r3 is not scored as a PASS.
3. Score r3 with the unchanged `adm1_q05_band.py` and the unchanged Q-02 anchor.
4. Report r2 and r3 side by side. Whether r3 supersedes r2 is James's decision.

## r3 results (added after the runs, 28 Nov 2026, 11:28 AM PST)

Result directories (outside the checkout): `/workspace/ywsim-results/q05-pyadm1-r3/`
(1e-8 / 1e-12) and `/workspace/ywsim-results/q05-pyadm1-r3-refine/` (1e-10 / 1e-14).
Harness commit `ca395aa`. Box, nice 19, 2 + 2 workers.

- Band scoring (unchanged `adm1_q05_band.py`, unchanged Q-02 anchor): **15/15
  points PASS, Q-02 anchor PASS, `Q-05 PASS`** at both tolerance levels.
- Brewery CH4_kgCOD_d vs qsdsan: T35 Q170 s1 0.0019% (r2 7.644%); T30 Q68 s0.5
  0.343% (r2 5.283%); T40 Q255 s1.5 0.0005% (r2 3.520%). BSM2 centre 0.0034%
  (r2 3.217%). The r3 brewery values also agree with jADM1_BSM (Q-05b) to <0.4%.
- `q05-check` convergence: every key and metric changes by at most 1.1e-6
  relative under 100x tighter tolerances (limit 1e-4). PASS for all 15.
- `q05-check` gas CH4 balance: 14/15 close within 0.1%. **`DGS:brewery:T30:Q68:s0.5`
  is open by 0.257%**, so the rule fixed above (step 2) says r3 is not scored as
  a PASS on its own.

Why that one key is open: it is not numerical (it is converged to 1.1e-6). It is
the frozen 200 d horizon. That point has HRT = 3400/68 = 50 d and very low
loading, so at 200 d (4 HRTs) the digester is still settling from the shared
initial state. A diagnostic continuation of the same key with the r3 settings
(`transient-brewery-T30.txt`, not scored) shows the gas-balance gap shrinking
smoothly: 1.78% at 100 d, 0.57% at 160 d, 0.26% at 200 d, 0.034% at 300 d,
0.004% at 400 d, with CH4 rising from 195.48 to 196.18 kg COD/d. That is a slow
transient, not solver chatter (r2 chatter left the brewery centre 7.9% open
with no trend). The balance test assumed steady state, which this frozen key
does not reach. The check was not changed after the run; the decision on
whether to accept r3 with this disclosed is James's.
