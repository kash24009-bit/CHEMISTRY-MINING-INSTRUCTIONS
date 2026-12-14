# S6-CH01 · S6 verification proof

- Seed: 2026121210 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 14
- Agreement: 14 of 14 = 100.0%
- Disagreements: 0 · first decision ruled wrong: 0
- Checks: all PASS

## Check results
```
unit S6-CH01
scratch: this unit's 259 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH01: 259 CLASSIFY rows · codes used by this unit's origin rows: 57; used once: 20
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH01 | CLASSIFY 259 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 131
  rows decided: 131
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 57
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 259
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026121210 · leader rows 131 · sample 14 (10% rounded up, at least 8)
  2025-5611-Q01 2025-5651-Q22A-ii 2025-5671-Q02 2025-5672-Q17-d2 2025-56B-Q33B-b-i 2026-5611-Q17 2026-5623-Q22 2026-5631-Q24 2026-5641-Q18A-ii 2026-5641-Q26 2026-56B-Q17-d1 2026C-5671-Q20 SQP2627-043-Q05 SQP2627-043-Q28-II
```

## Disagreements and rulings (CHE-10 §3 test)
None.
