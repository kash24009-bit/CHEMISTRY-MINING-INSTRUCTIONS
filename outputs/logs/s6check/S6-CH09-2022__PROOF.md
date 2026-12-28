# S6-CH09-2022 · S6 verification proof

- Seed: 2026123312 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 8
- Agreement: 8 of 8 = 100.0%
- Disagreements: 0 · first decision ruled wrong: 0
- Checks: all PASS

## Check results
```
unit S6-CH09-2022
scratch: this unit's 139 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH09-2022: 139 CLASSIFY rows · codes used by this unit's origin rows: 36; used once: 22
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH09-2022 | CLASSIFY 139 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 61
  rows decided: 61
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 36
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 139
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026123312 · leader rows 61 · sample 8 (10% rounded up, at least 8)
  T2-2022-5611-Q07A-iii T2-2022-5611-Q07B-i T2-2022-5631-Q10-ii T2-2022-5651-Q09A-i T2-2022-56B5-Q01-i T2-2022-56B5-Q01-ii T2-2022C-5661-Q11-a T2-2022C-56B6-Q01-i
```

## Disagreements and rulings (CHE-10 §3 test)
None.
