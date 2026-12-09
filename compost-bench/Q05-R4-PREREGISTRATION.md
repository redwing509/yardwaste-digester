# Q-05 r4 pre-registration (400-day horizon, tolerance fix)

**Written:** Sat 28 Nov 2026, before any r4 integration (America/Los_Angeles, UTC-8).
James chose this path (t1467s7970): run the pre-registered 400-day check on all
Q-05 points. This file is committed before the r4 runs and must not be edited
after seeing r4 numbers. Anything learned later goes in a new file.

## Unchanged

`PRE-REGISTERED-BAND-Q05.md`, `config/q05-subset.json` (15 keys, classes, pinned
SHA-256 of the qsdsan files), Class S 5% / pH 0.10 and Class O 10% / pH 0.20
limits, the metric definitions, and the pinned qsdsan reference rows. The
qsdsan rows are **not** re-run or replaced. For the 13 keys whose qsdsan row is a
200 d run, PyADM1 r4 is scored against that same stored 200 d row. The official
r2 (22 Nov, FAIL 13/15) and r3 (28 Nov, band PASS 15/15, one open balance check)
records are kept as they are.

## What r4 changes (only these)

1. PyADM1 horizon: every point is integrated for **400 d** (keys 14 and 15 are
   already 400 d). Implemented as env `YWSIM_Q05_HORIZON_D=400`: the PyADM1 run
   length is `max(point t_days, horizon)`. The stored point `t_days` (the qsdsan
   row horizon used for identity matching) is not altered. The horizon is part of
   the run identity.
2. Solver tolerances as in r3: `rtol = 1e-8`, `atol = 1e-12`, DOP853, 0.25 d steps,
   `DAESolve()` each step, official PyADM1 code unedited.
3. Refinement run (r4-refine) at `rtol = 1e-10`, `atol = 1e-14`, same 400 d.

## Checks (all must pass)

- **C1 band:** `adm1_q05_band.py` unchanged, 15/15 points PASS on r4.
- **C2 anchor:** Q-02 anchor PASS, scored from the existing
  `/workspace/ywsim-results/q02-fullstate-r3/` files exactly as before (the Q-02
  rerun in the next step is a separate study and does not feed this check).
- **C3 convergence:** `tools/q05-check` convergence: every scored metric of every
  point differs between r4 and r4-refine by at most 1e-4 relative (pH 1e-4 abs).
- **C4 gas balance:** `tools/q05-check` balance: methane leaving in the gas equals
  liquid-to-gas transfer within 0.1% for every point at 400 d.
- **C5 source checksums:** pinned qsdsan file hashes verify at run time.

## Decision rule (fixed now)

r4 replaces the Nov 22 Q-05 FAIL **only if C1-C5 all pass**. If any check fails,
the Nov 22 FAIL stands, r3 and r4 are reported side by side with the failing
check named, and no threshold, key, horizon or tolerance is changed afterwards.
No claim of a validated model follows from a PASS: Q-05 is a code-to-code
agreement check; digester results stay labeled "not validated" until James says
otherwise. Whether any of this goes to GitHub is a separate decision.

## Expectation (not a criterion)

The only r3 miss was the gas balance of `DGS:brewery:T30:Q68:s0.5` (0.257% at
200 d, HRT 50 d, still settling). A diagnostic continuation of that key (not
scored) reached 0.004% at 400 d. Other keys have shorter HRT and were already
closed at 200 d. These expectations are not part of the decision rule.

## Runs

Box, nice 19, at most 4 cores (2 + 2 workers):
`/workspace/ywsim-results/q05-pyadm1-r4/` (1e-8 / 1e-12) and
`/workspace/ywsim-results/q05-pyadm1-r4-refine/` (1e-10 / 1e-14), via
`launch-q05.sh` with `YWSIM_Q05_HORIZON_D=400`.
