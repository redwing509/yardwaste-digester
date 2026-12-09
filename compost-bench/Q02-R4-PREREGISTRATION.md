# Q-02 r4 pre-registration (PyADM1 solver-tolerance fix)

**Written:** Sat 28 Nov 2026, before any Q-02 r4 integration (America/Los_Angeles, UTC-8).
James chose (t1467s7970) to apply the Q-05 solver-tolerance fix to the Q-02 runner.
This file is committed before the Q-02 r4 runs and must not be edited after seeing
r4 numbers.

## Unchanged

`PRE-REGISTERED-BAND-Q02.md` (case, classes A-D, limits 1% / 5% / 2% / 5%,
required variables, three-way rule), `config/rosen-jeppsson-2006-sec7-table6.json`,
the Table 5 influent, Q = 170 m3/d, 35 C, 200 d, 0.25 d steps, official PyADM1
`simulate()` + `DAESolve()` with DOP853, official PyADM1 tree unedited. The
existing Q-02 r3 result (`/workspace/ywsim-results/q02-fullstate-r3/`, three-way
PASS, PyADM1 Qgas 3.36% from Table 6) stays on record.

## What changes (only this)

`src/adm1_fullstate_pyadm1.py` `run_pyadm1()` wraps the official `simulate()` with
the same checked wrapper as Q-05 (`adm1_sweep_pyadm1.wrap_simulate_checked`):
`rtol = 1e-8`, `atol = 1e-12` instead of SciPy's default 1e-3 / 1e-6. It also
records the end-state gas CH4 out / transfer rates. Tolerances were fixed by the
Q-05 convergence rule, not by Table 6.

## Runs

Python `/workspace/venv-ywsim/bin/python` (has QSDsan and PyADM1 dependencies),
one CPU, nice 19, via `launch-adm1-fullstate-q02.sh` (compare = QSDsan + PyADM1 +
three-way):

- `/workspace/ywsim-results/q02-fullstate-r4/` at 1e-8 / 1e-12.
- `/workspace/ywsim-results/q02-fullstate-r4-refine/` PyADM1 only, with env
  `YWSIM_PYADM1_RTOL=1e-10`, `YWSIM_PYADM1_ATOL=1e-14`.

## Checks (all must pass for r4 to replace r3 as the Q-02 record)

- **K1 three-way:** unchanged `adm1_fullstate_band.py`: QSDsan vs Table 6, PyADM1
  vs Table 6, and code-to-code all PASS.
- **K2 convergence:** `tools/q05-check` binary `q02-check`: every finite numeric
  variable of r4 and r4-refine (excluding inputs Qad, Top) agrees within 1e-4
  relative (1e-12 absolute floor when the refined value is 0).
- **K3 gas balance:** methane out in the gas equals liquid-to-gas transfer within 0.1%.
- **K4 no regression:** no variable that passed in r3 fails in r4 (reported
  per variable; K1 already implies it for the band).

If K1-K4 do not all pass, r3 stays the Q-02 record, r4 is reported beside it with
the failing check named, and nothing is changed afterwards. The QSDsan side is not
altered; its rerun is a reproducibility check of r2/r3 values and is reported.
A Q-02 PASS is code verification on a published BSM2 case, not validation of any
yard-waste result; digester outputs stay labeled "not validated".

## Expectation (not a criterion)

Liquid states already agree with Table 6 to ~1e-3 or better. The tolerance fix is
expected to mainly move Qgas (r3: 3.36% high), Pgas and the CO2 gas terms toward
Table 6.
