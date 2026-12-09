# Q-05 r4 results (recorded)

**Written:** Sat 28 Nov 2026, about 12:10 PM PST. Pre-registration: `Q05-R4-PREREGISTRATION.md`
(commit `81535c5`, before any r4 run); harness commit `988ae1c`. The rule was
not changed after seeing results.

Results: `/workspace/ywsim-results/q05-pyadm1-r4/` (400 d, rtol 1e-8 / atol 1e-12)
and `/workspace/ywsim-results/q05-pyadm1-r4-refine/` (400 d, 1e-10 / 1e-14).
Box, nice 19, 2 + 2 workers.

| Check | Result |
| --- | --- |
| C1 band, 15 points, unchanged scorer | **PASS 15/15** (refine run also 15/15) |
| C2 Q-02 anchor (existing `q02-fullstate-r3`) | **PASS** |
| C3 convergence vs 100x tighter tolerances | **PASS** all 15; worst 4.1e-6 relative (limit 1e-4) |
| C4 gas CH4 balance at 400 d | **PASS** all 15; worst 4.3e-5 (limit 1e-3) |
| C5 pinned qsdsan checksums | **PASS** |

All C1-C5 pass, so by the pre-registered rule **r4 replaces the Nov 22 Q-05 FAIL**.

CH4_kgCOD_d relative error vs the stored qsdsan row (r2 = Nov 22, r3 = 200 d with
fix, r4 = 400 d with fix):

| Key | r2 | r3 | r4 | limit |
| --- | ---: | ---: | ---: | ---: |
| brewery T35 Q170 s1 | 7.644% | 0.0019% | 0.0015% | 5% |
| brewery T30 Q68 s0.5 | 5.283% | 0.343% | 0.0101% | 5% |
| brewery T40 Q255 s1.5 | 3.520% | 0.0005% | 0.0005% | 5% |
| bsm2 T35 Q170 s1 (centre) | 3.217% | 0.0034% | 0.0033% | 5% |
| bsm2 T40 Q68 s0.5 | 2.569% | 0.0041% | 0.0028% | 5% |
| DGS3A bsm2 T40 Q255 s4 (Class O) | 1.885% | 0.927% | 0.102% | 10% |

Full 15-key table: `before-after-r4.txt` (also in the r4 result directory).
Worst margin per metric at r4: S_ac 2.77% (brewery T30 Q68 s0.5, limit 5%),
S_ch4 0.14% (5%), pH 0.019 (0.10), CH4 0.102% on the Class O point (10%).

## Disclosure (not a criterion)

PyADM1 is run to 400 d but the 13 DGS2/DGS3A qsdsan rows are 200 d runs. For
`DGS:brewery:T30:Q68:s0.5` (HRT 50 d) the system is still settling at 200 d, so
the S_ac difference to the 200 d qsdsan row grew from 0.29% (r3, 200 d) to 2.77%
(r4, 400 d). That is the point still moving, not a solver effect, and it is
inside the band. A like-for-like 400 d qsdsan row would be a new study.

Q-05 remains a code-to-code agreement check. It does not validate any model
result against measurements; digester outputs stay labeled "not validated".
