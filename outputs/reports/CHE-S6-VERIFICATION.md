# Chemistry (043) · S6 verification · B04 · 2026-12-12
_Written by outputs/tools/che_final_check.py from check_s6.py and the vault; every number computed._

Each unit: che_s6 check and gate check re-run on a scratch copy, coverage (every row decided, every code VERIFIED in REGISTRY), and a blind sample of 10% of its rows (at least 8, fixed seed) coded again by a reader who did not see the decisions; each disagreement settled by the CHE-10 §3 test. Proof files: outputs/logs/s6check/<unit>__PROOF.md.

| Unit | Rows on TODO | Decided | Sample | Agreement | Disagreements | Fixes | Checks |
|---|---|---|---|---|---|---|---|
| S6-CH01 | 131 | 131 | 14 | 14 of 14 = 100.0% | 0 | 0 | all PASS |
| S6-CH02 | 184 | 184 | 19 | 19 of 19 = 100.0% | 0 | 0 | all PASS |
| S6-CH03 | 143 | 143 | 15 | 15 of 15 = 100.0% | 0 | 0 | all PASS |
| S6-CH04 | 214 | 214 | 22 | 22 of 22 = 100.0% | 0 | 0 | all PASS |
| S6-CH05 | 228 | 228 | 23 | 23 of 23 = 100.0% | 0 | 0 | all PASS |
| S6-CH06 | 159 | 159 | 16 | 16 of 16 = 100.0% | 0 | 0 | all PASS |
| S6-CH07 | 144 | 144 | 15 | 15 of 15 = 100.0% | 0 | 0 | all PASS |
| S6-CH08 | 219 | 219 | 22 | 21 of 22 = 95.5% | 1 | 1 | all PASS |
| S6-CH09-1 | 83 | 83 | 9 | 9 of 9 = 100.0% | 0 | 0 | all PASS |
| S6-CH09-2 | 82 | 82 | 9 | 9 of 9 = 100.0% | 0 | 0 | all PASS |
| S6-CH10 | 202 | 202 | 21 | 21 of 21 = 100.0% | 0 | 0 | all PASS |
| **All 11 units** | 1789 | 1789 | 185 | 184 of 185 = 99.5% | 1 | 1 | 11 of 11 all PASS |

## Units that changed decisions after the chapters (through ERRATA, gate checks PASS)
| Unit | ERRATA rows (batch 4) |
|---|---|
| S6-FIX-CH08 | 3 |
| S6-REVIEW-1 | 55 |
| S6-REVIEW-2 | 109 |

Final check: every line PASS.
