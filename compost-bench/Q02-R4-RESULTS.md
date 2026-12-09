# Q-02 r4 results (recorded)

**Written:** Sat 28 Nov 2026, about 12:15 PM PST. Pre-registration:
`Q02-R4-PREREGISTRATION.md` (commit `2ed8d66`, before any Q-02 r4 run); runner
commit `f2b5a28`. The band and rule were not changed.

Results: `/workspace/ywsim-results/q02-fullstate-r4/` (QSDsan + PyADM1 at
1e-8 / 1e-12, three-way) and `/workspace/ywsim-results/q02-fullstate-r4-refine/`
(PyADM1 only, 1e-10 / 1e-14). venv-ywsim, one CPU each, nice 19.

| Check | Result |
| --- | --- |
| K1 three-way (QSDsan vs Table 6, PyADM1 vs Table 6, code-to-code) | **PASS** (all three) |
| K2 convergence r4 vs refine, every numeric variable | **PASS**, worst 1.1e-9 relative (limit 1e-4) |
| K3 gas CH4 balance | **PASS**, 5.1e-7 (limit 1e-3) |
| K4 no regression vs r3 | **PASS**, 0 of 46 rows regressed |

K1-K4 all pass, so by the pre-registered rule **r4 replaces r3 as the Q-02 record**.

PyADM1 vs Rosen & Jeppsson 2006 Table 6 (relative error, r3 default tolerances
-> r4 fixed tolerances; class limit):

| Variable | Class (limit) | r3 | r4 |
| --- | --- | ---: | ---: |
| Qgas | D (5%) | 3.361% | 0.0001% |
| Pgas | C (2%) | 0.167% | 0.0000% |
| Sgas,co2 / pgas,co2 | C (2%) | 0.450% | 0.0001% |
| Sgas,ch4 / pgas,ch4 | C (2%) | 0.024% | 0.0001% |
| Sgas,h2 / pgas,h2 | B (5%) | 0.018% | 0.0000% |
| S_ac | A (1%) | 0.098% | 0.0047% |
| S_ch4 | A (1%) | 0.0042% | 0.0001% |
| pH | A (1%) | 0.0037% | 0.0001% |

Largest PyADM1 error over all 46 rows at r4 is 0.0047% (S_ac). The QSDsan code is
unchanged and reproduced r3 exactly (46 of 46 predicted values identical;
QSDsan Qgas 0.20%). Code-to-code largest difference: 3.448% (Qgas) in r3 ->
0.519% (S_ac) in r4. Full tables: `q02-before-after.txt` in the r4 result directory.

The PyADM1 gas terms now match the published Table 6 to about 1e-6, which is an
independent confirmation (the published Matlab reference, not the qsdsan rows)
that the loose SciPy default tolerance was what biased the old Qgas.

This is code verification on a published BSM2 case, not validation of a
yard-waste result; digester outputs stay labeled "not validated".
