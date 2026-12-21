# S6-CH03-r1022 · S6 verification proof

- Seed: 2026121230 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 8
- Agreement: 8 of 8 = 100.0%
- Disagreements: 0 · first decision ruled wrong: 0
- Checks: all PASS

## Check results
```
unit S6-CH03-r1022
scratch: this unit's 100 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH03-r1022: 100 CLASSIFY rows · codes used by this unit's origin rows: 35; used once: 20
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH03-r1022 | CLASSIFY 100 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 55
  rows decided: 55
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 35
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 100
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026121230 · leader rows 55 · sample 8 (10% rounded up, at least 8)
  2023-5611-Q31A-iii-2 2023-5631-Q29 2023-5643-Q02 2023-5651-Q13 2023-5651-Q26-a 2023-5651-Q26-b 2023-56B-Q27 2023C-56C1-Q19
```

## Disagreements and rulings (CHE-10 §3 test)
None.
