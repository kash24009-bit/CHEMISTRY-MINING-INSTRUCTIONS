# Chemistry (043) · S6 verification · B04 (2025, 2026), B05 (2024), B06 (2023) and B07 (2022, the five-year audit, the twist map)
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

## 2022 (B07, 2026-12-28)
| Unit | Rows on TODO | Decided | Sample | Agreement | Disagreements | Fixes | Checks |
|---|---|---|---|---|---|---|---|
| S6-CH02-2022 | 47 | 47 | 8 | 8 of 8 = 100.0% | 0 | 0 | all PASS |
| S6-CH03-2022 | 32 | 32 | 8 | 8 of 8 = 100.0% | 0 | 0 | all PASS |
| S6-CH04-2022 | 84 | 84 | 9 | 9 of 9 = 100.0% | 0 | 0 | all PASS |
| S6-CH05-2022 | 51 | 51 | 8 | 8 of 8 = 100.0% | 0 | 0 | all PASS |
| S6-CH08-2022 | 118 | 118 | 12 | 12 of 12 = 100.0% | 0 | 0 | all PASS |
| S6-CH09-2022 | 61 | 61 | 8 | 8 of 8 = 100.0% | 0 | 0 | all PASS |
| S6-CH12-2022 | 38 | 38 | 8 | 8 of 8 = 100.0% | 0 | 0 | all PASS |
| **2022 (B07): 7 units** | 431 | 431 | 61 | 61 of 61 = 100.0% | 0 | 0 | 7 of 7 all PASS |

2022 coverage: INSTANCES holds 866 question rows for 2022 (Term 2 only) in 20 papers; 866 of them are coded to a VERIFIED pattern. Rows of a repeated question took the code of the first asking (unit S6-FOLLOW-2022); every close pair with a 2022 row was ruled.

## The five-year audit (B07, step C2)
11 chapters, 1436 rulings with their reasons (outputs/logs/s6audit/CH<nn>__RULINGS.csv, summary in SUMMARY.md there); 203 questions asked in two or more papers, 190 with one set of codes, 13 with a written ruling.

## The twist map (B07, step C3)
530 patterns asked in two or more board years, 1085 shapes (outputs/reports/CHE-TWISTS.csv); 127 shapes labelled again blind, 19 disagreements, all ruled (outputs/logs/s6twists/SUMMARY.md; chapter 09 was read again in full under a written rule and sampled twice).

## All units
| Unit | Rows on TODO | Decided | Sample | Agreement | Disagreements | Fixes | Checks |
|---|---|---|---|---|---|---|---|
| **All: 38 units** | 3764 | 3764 | 417 | 411 of 417 = 98.6% | 6 | 5 | 38 of 38 all PASS |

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
| S6-CH04-2022G | 7 | 6 |
| S6-CH05-2022P | 7 | 3 |
| S6-CH08-2022P | 7 | 7 |
| S6-CH01-AUD | 7 | 4 |
| S6-CH02-AUD | 7 | 11 |
| S6-CH03-AUD | 7 | 2 |
| S6-CH04-AUD | 7 | 20 |
| S6-CH05-AUD | 7 | 2 |
| S6-CH07-AUD | 7 | 4 |
| S6-CH08-AUD | 7 | 15 |
| S6-CH09-AUD | 7 | 8 |
| S6-CH10-AUD | 7 | 3 |

Final check: every line PASS.
