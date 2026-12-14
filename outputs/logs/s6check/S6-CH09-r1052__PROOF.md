# S6-CH09-r1052 · S6 verification proof

- Seed: 2026121290 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 8
- Agreement: 8 of 8 = 100.0%
- Disagreements: 0 · first decision ruled wrong: 0
- Checks: all PASS

## Check results
```
unit S6-CH09-r1052
scratch: this unit's 121 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH09-r1052: 121 CLASSIFY rows · codes used by this unit's origin rows: 46; used once: 33
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH09-r1052 | CLASSIFY 121 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 64
  rows decided: 64
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 46
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 121
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026121290 · leader rows 64 · sample 8 (10% rounded up, at least 8)
  2024-5611-Q32-g 2024-5623-Q13 2024-5643-Q08 2024-5652-Q06 2024C-56BS-Q01 2024C-56BS-Q28-a 2024C-56BS-Q28-c 2024C-56S3-Q16
```

## Disagreements and rulings (CHE-10 §3 test)
None.
