# S6-CH04-2022 · S6 verification proof

- Seed: 2026123262 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 9
- Agreement: 9 of 9 = 100.0%
- Disagreements: 0 · first decision ruled wrong: 0
- Checks: all PASS

## Check results
```
unit S6-CH04-2022
scratch: this unit's 133 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH04-2022: 133 CLASSIFY rows · codes used by this unit's origin rows: 31; used once: 14
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH04-2022 | CLASSIFY 133 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 84
  rows decided: 84
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 31
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 133
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026123262 · leader rows 84 · sample 9 (10% rounded up, at least 8)
  T2-2022-5611-Q08B-d3 T2-2022-5612-Q08-b T2-2022-5612-Q11A-ii T2-2022-5613-Q10-i T2-2022-5633-Q04-iii T2-2022-5641-Q06-i T2-2022-56B5-Q11-iii-II T2-2022C-5661-Q05A-iii T2-2022C-56B6-Q07-d3
```

## Disagreements and rulings (CHE-10 §3 test)
None.
