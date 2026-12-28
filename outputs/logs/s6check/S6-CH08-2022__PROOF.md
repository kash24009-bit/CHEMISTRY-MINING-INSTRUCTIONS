# S6-CH08-2022 · S6 verification proof

- Seed: 2026123302 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 12
- Agreement: 12 of 12 = 100.0%
- Disagreements: 0 · first decision ruled wrong: 0
- Checks: all PASS

## Check results
```
unit S6-CH08-2022
scratch: this unit's 203 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH08-2022: 203 CLASSIFY rows · codes used by this unit's origin rows: 46; used once: 19
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH08-2022 | CLASSIFY 203 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 118
  rows decided: 118
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 46
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 203
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026123302 · leader rows 118 · sample 12 (10% rounded up, at least 8)
  T2-2022-5621-Q06A-ii T2-2022-5621-Q06B-iii T2-2022-5623-Q01-iii T2-2022-5623-Q04B-i T2-2022-5631-Q09A-i T2-2022-5631-Q09B-i T2-2022-5631-Q11B-i T2-2022-5632-Q01-iii T2-2022-5652-Q02-b T2-2022-56B5-Q12-ii T2-2022-56B5-Q12B-iv-II T2-2022C-5661-Q03-b
```

## Disagreements and rulings (CHE-10 §3 test)
None.
