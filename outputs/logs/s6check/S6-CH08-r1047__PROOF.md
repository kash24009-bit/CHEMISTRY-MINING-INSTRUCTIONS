# S6-CH08-r1047 · S6 verification proof

- Seed: 2026121280 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 10
- Agreement: 10 of 10 = 100.0%
- Disagreements: 0 · first decision ruled wrong: 0
- Checks: all PASS

## Check results
```
unit S6-CH08-r1047
scratch: this unit's 211 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH08-r1047: 211 CLASSIFY rows · codes used by this unit's origin rows: 57; used once: 35
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH08-r1047 | CLASSIFY 211 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 98
  rows decided: 98
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 57
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 211
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026121280 · leader rows 98 · sample 10 (10% rounded up, at least 8)
  2024-5631-Q32B-i-2 2024-5641-Q20A 2024-5651-Q33A-ii-2 2024-5651-Q33B-ii-1 2024-5651-Q33B-ii-2 2024-56B-Q30-b 2024C-56BS-Q33A-ii 2024C-56BS-Q33A-iv 2024C-56BS-Q33A-v 2024C-56S1-Q06
```

## Disagreements and rulings (CHE-10 §3 test)
None.
