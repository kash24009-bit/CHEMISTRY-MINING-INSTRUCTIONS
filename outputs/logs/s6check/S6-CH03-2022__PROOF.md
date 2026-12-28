# S6-CH03-2022 · S6 verification proof

- Seed: 2026123252 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 8
- Agreement: 8 of 8 = 100.0%
- Disagreements: 0 · first decision ruled wrong: 0
- Checks: all PASS

## Check results
```
unit S6-CH03-2022
scratch: this unit's 74 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH03-2022: 74 CLASSIFY rows · codes used by this unit's origin rows: 16; used once: 11
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH03-2022 | CLASSIFY 74 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 32
  rows decided: 32
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 16
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 74
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026123252 · leader rows 32 · sample 8 (10% rounded up, at least 8)
  T2-2022-5611-Q01-d2 T2-2022-5612-Q01-b-ii T2-2022-5613-Q03-d1 T2-2022-5641-Q12-i T2-2022-5641-Q12-iii T2-2022-5651-Q01-b T2-2022-5651-Q04-a T2-2022-56B5-Q09
```

## Disagreements and rulings (CHE-10 §3 test)
None.
