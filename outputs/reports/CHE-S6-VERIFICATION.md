# Chemistry (043) · S6 verification · B04 (2025, 2026), B05 (2024) and B06 (2023)
_Written by outputs/tools/che_final_check.py from check_s6.py and the vault; every number computed._

Each unit: che_s6 check and gate check re-run on a scratch copy, coverage (every row decided, every code VERIFIED in REGISTRY), and a blind sample of 10% of its rows (at least 8, fixed seed) coded again by a reader who did not see the decisions; each disagreement settled by the CHE-10 §3 test. Proof files: outputs/logs/s6check/<unit>__PROOF.md.

## 2025 and 2026 (B04, 2026-12-12)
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
| **2025 and 2026 (B04): 11 units** | 1789 | 1789 | 185 | 184 of 185 = 99.5% | 1 | 1 | 11 of 11 all PASS |

## 2024 (B05, 2026-12-14)
| Unit | Rows on TODO | Decided | Sample | Agreement | Disagreements | Fixes | Checks |
|---|---|---|---|---|---|---|---|
| S6-CH01-r1010 | 63 | 63 | 8 | 7 of 8 = 87.5% | 1 | 1 | all PASS |
| S6-CH02-r1017 | 73 | 73 | 8 | 7 of 8 = 87.5% | 1 | 1 | all PASS |
| S6-CH03-r1023 | 65 | 65 | 8 | 6 of 8 = 75.0% | 2 | 2 | all PASS |
| S6-CH04-r1029 | 85 | 85 | 9 | 9 of 9 = 100.0% | 0 | 0 | all PASS |
| S6-CH05-r1033 | 88 | 88 | 9 | 9 of 9 = 100.0% | 0 | 0 | all PASS |
| S6-CH06-r1038 | 80 | 80 | 8 | 8 of 8 = 100.0% | 0 | 0 | all PASS |
| S6-CH07-r1043 | 71 | 71 | 8 | 8 of 8 = 100.0% | 0 | 0 | all PASS |
| S6-CH08-r1047 | 98 | 98 | 10 | 10 of 10 = 100.0% | 0 | 0 | all PASS |
| S6-CH09-r1052 | 64 | 64 | 8 | 8 of 8 = 100.0% | 0 | 0 | all PASS |
| S6-CH10-r1057 | 88 | 88 | 9 | 9 of 9 = 100.0% | 0 | 0 | all PASS |
| **2024 (B05): 10 units** | 775 | 775 | 85 | 81 of 85 = 95.3% | 4 | 4 | 10 of 10 all PASS |

2024 coverage: INSTANCES holds 1518 question rows for 2024 in 20 papers; 1518 of them are coded to a VERIFIED pattern (CLASSIFY read through its ERRATA). A 2024 row total typed by hand in an earlier thread message was wrong; this computed count is the right one.

## 2023 (B06, 2026-12-21)
| Unit | Rows on TODO | Decided | Sample | Agreement | Disagreements | Fixes | Checks |
|---|---|---|---|---|---|---|---|
| S6-CH01-r1013 | 53 | 53 | 8 | 8 of 8 = 100.0% | 0 | 0 | all PASS |
| S6-CH02-r1017-B06 | 76 | 76 | 8 | 8 of 8 = 100.0% | 0 | 0 | all PASS |
| S6-CH03-r1022 | 55 | 55 | 8 | 8 of 8 = 100.0% | 0 | 0 | all PASS |
| S6-CH04-r1027 | 89 | 89 | 9 | 9 of 9 = 100.0% | 0 | 0 | all PASS |
| S6-CH05-r1032 | 83 | 83 | 9 | 9 of 9 = 100.0% | 0 | 0 | all PASS |
| S6-CH06-r1036 | 75 | 75 | 8 | 8 of 8 = 100.0% | 0 | 0 | all PASS |
| S6-CH07-r1040 | 83 | 83 | 9 | 8 of 9 = 88.9% | 1 | 0 | all PASS |
| S6-CH08-r1048 | 97 | 97 | 10 | 10 of 10 = 100.0% | 0 | 0 | all PASS |
| S6-CH09-r1054 | 77 | 77 | 8 | 8 of 8 = 100.0% | 0 | 0 | all PASS |
| S6-CH10-r1058 | 81 | 81 | 9 | 9 of 9 = 100.0% | 0 | 0 | all PASS |
| **2023 (B06): 10 units** | 769 | 769 | 86 | 85 of 86 = 98.8% | 1 | 0 | 10 of 10 all PASS |

2023 coverage: INSTANCES holds 1572 question rows for 2023 in 20 papers; 1572 of them are coded to a VERIFIED pattern (CLASSIFY read through its ERRATA). Unit S6-CH02-r1017-B06 is 2023's chapter 02 unit, renamed so its files do not overwrite 2024's S6-CH02-r1017 (CHE-03 addendum B6-8).

## All units
| Unit | Rows on TODO | Decided | Sample | Agreement | Disagreements | Fixes | Checks |
|---|---|---|---|---|---|---|---|
| **All: 31 units** | 3333 | 3333 | 356 | 350 of 356 = 98.3% | 6 | 5 | 31 of 31 all PASS |

## Units that changed decisions after the chapters (through ERRATA, gate checks PASS)
| Unit | Batch | ERRATA rows |
|---|---|---|
| S6-FIX-CH08 | 4 | 3 |
| S6-REVIEW-1 | 4 | 55 |
| S6-REVIEW-2 | 4 | 109 |
| S6-FIX-CH01-2024 | 5 | 21 |
| S6-FIX-CH02-2024 | 5 | 2 |
| S6-FIX-CH03-2024 | 5 | 12 |
| S6-REVIEW-3 | 5 | 12 |
| S6-REVIEW-4 | 5 | 16 |
| S6-REVIEW-5 | 6 | 1 |
| S6-REVIEW-6 | 6 | 10 |

Final check: every line PASS.
