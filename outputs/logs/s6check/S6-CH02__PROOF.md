# S6-CH02 · S6 verification proof

- Seed: 2026121220 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 19
- Agreement: 19 of 19 = 100.0%
- Disagreements: 0 · first decision ruled wrong: 0
- Checks: all PASS

## Check results
```
unit S6-CH02
scratch: this unit's 367 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH02: 367 CLASSIFY rows · codes used by this unit's origin rows: 81; used once: 36
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH02 | CLASSIFY 367 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 184
  rows decided: 184
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 81
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 367
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026121220 · leader rows 184 · sample 19 (10% rounded up, at least 8)
  2025-5611-Q31A-b-i 2025-5623-Q23-a 2025-5661-Q31A-ii-d1 2025-5661-Q31B-iii 2025-5671-Q23A 2025-56B-Q12 2025C-56BS-Q32B-ii-d1 2026-5611-Q23B 2026-5621-Q23 2026-5641-Q09 2026-5651-Q22 2026-5651-Q30-c 2026-5651-Q30B-b-ii 2026C-5671-Q10 2026C-5673-Q27-b 2026C-56B7-Q23-a 2026C-56B7-Q33A-ii SQP2627-043-Q33A-I-a SQP2627-043-Q33A-III
```

## Disagreements and rulings (CHE-10 §3 test)
None.
