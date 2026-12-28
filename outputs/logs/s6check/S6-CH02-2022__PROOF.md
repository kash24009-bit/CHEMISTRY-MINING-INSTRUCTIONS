# S6-CH02-2022 · S6 verification proof

- Seed: 2026123242 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 8
- Agreement: 8 of 8 = 100.0%
- Disagreements: 0 · first decision ruled wrong: 0
- Checks: all PASS

## Check results
```
unit S6-CH02-2022
scratch: this unit's 75 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH02-2022: 75 CLASSIFY rows · codes used by this unit's origin rows: 28; used once: 17
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH02-2022 | CLASSIFY 75 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 47
  rows decided: 47
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 28
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 75
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026123242 · leader rows 47 · sample 8 (10% rounded up, at least 8)
  T2-2022-5611-Q11-b T2-2022-5613-Q02-i T2-2022-5613-Q02-ii T2-2022-5622-Q02-d1 T2-2022-5631-Q05B T2-2022-5633-Q03 T2-2022-5651-Q12-a T2-2022-5651-Q12A-d-i
```

## Disagreements and rulings (CHE-10 §3 test)
None.
