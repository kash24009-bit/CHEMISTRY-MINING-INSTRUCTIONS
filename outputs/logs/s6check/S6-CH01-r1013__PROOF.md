# S6-CH01-r1013 · S6 verification proof

- Seed: 2026121210 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 8
- Agreement: 8 of 8 = 100.0%
- Disagreements: 0 · first decision ruled wrong: 0
- Checks: all PASS

## Check results
```
unit S6-CH01-r1013
scratch: this unit's 88 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH01-r1013: 88 CLASSIFY rows · codes used by this unit's origin rows: 37; used once: 26
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH01-r1013 | CLASSIFY 88 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 53
  rows decided: 53
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 37
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 88
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026121210 · leader rows 53 · sample 8 (10% rounded up, at least 8)
  2023-5613-Q01 2023-5621-Q15 2023-5621-Q29 2023-5631-Q10 2023-5641-Q01 2023-5651-Q33A-iii 2023-56B-Q19 2023C-56C1-Q28-a
```

## Disagreements and rulings (CHE-10 §3 test)
None.
