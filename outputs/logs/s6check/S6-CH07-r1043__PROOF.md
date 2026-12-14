# S6-CH07-r1043 · S6 verification proof

- Seed: 2026121270 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 8
- Agreement: 8 of 8 = 100.0%
- Disagreements: 0 · first decision ruled wrong: 0
- Checks: all PASS

## Check results
```
unit S6-CH07-r1043
scratch: this unit's 119 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH07-r1043: 119 CLASSIFY rows · codes used by this unit's origin rows: 36; used once: 22
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH07-r1043 | CLASSIFY 119 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 71
  rows decided: 71
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 36
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 119
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026121270 · leader rows 71 · sample 8 (10% rounded up, at least 8)
  2024-5611-Q26-b-i 2024-5621-Q24-c 2024-5622-Q07 2024-5623-Q07 2024-5631-Q26-b 2024-5641-Q11 2024-5651-Q23-c 2024-5652-Q07
```

## Disagreements and rulings (CHE-10 §3 test)
None.
