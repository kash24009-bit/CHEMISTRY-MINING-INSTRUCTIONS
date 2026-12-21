# S6-CH09-r1054 · S6 verification proof

- Seed: 2026121290 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 8
- Agreement: 8 of 8 = 100.0%
- Disagreements: 0 · first decision ruled wrong: 0
- Checks: all PASS

## Check results
```
unit S6-CH09-r1054
scratch: this unit's 149 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH09-r1054: 149 CLASSIFY rows · codes used by this unit's origin rows: 49; used once: 30
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH09-r1054 | CLASSIFY 149 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 77
  rows decided: 77
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 49
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 149
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026121290 · leader rows 77 · sample 8 (10% rounded up, at least 8)
  2023-5611-Q15 2023-5613-Q24-a 2023-5621-Q34A-II-i 2023-5621-Q34A-II-ii 2023-5621-Q34B-II 2023-5632-Q04 2023-5641-Q32-ii 2023C-56C3-Q29-b
```

## Disagreements and rulings (CHE-10 §3 test)
None.
