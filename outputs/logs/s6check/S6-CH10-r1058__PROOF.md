# S6-CH10-r1058 · S6 verification proof

- Seed: 2026121300 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 9
- Agreement: 9 of 9 = 100.0%
- Disagreements: 0 · first decision ruled wrong: 0
- Checks: all PASS

## Check results
```
unit S6-CH10-r1058
scratch: this unit's 149 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH10-r1058: 149 CLASSIFY rows · codes used by this unit's origin rows: 40; used once: 22
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH10-r1058 | CLASSIFY 149 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 81
  rows decided: 81
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 40
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 149
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026121300 · leader rows 81 · sample 9 (10% rounded up, at least 8)
  2023-5621-Q32-b 2023-5632-Q06 2023-5641-Q31-i 2023-5641-Q31-ii 2023-5641-Q31B-iii-d1 2023-5643-Q11 2023-5651-Q29-c 2023-5652-Q25 2023C-56B-Q14
```

## Disagreements and rulings (CHE-10 §3 test)
None.
