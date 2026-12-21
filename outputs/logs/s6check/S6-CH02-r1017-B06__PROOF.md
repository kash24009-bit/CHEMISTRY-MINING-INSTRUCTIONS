# S6-CH02-r1017-B06 · S6 verification proof

- Seed: 2026121220 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 8
- Agreement: 8 of 8 = 100.0%
- Disagreements: 0 · first decision ruled wrong: 0
- Checks: all PASS

## Check results
```
unit S6-CH02-r1017-B06
scratch: this unit's 152 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH02-r1017-B06: 152 CLASSIFY rows · codes used by this unit's origin rows: 47; used once: 32
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH02-r1017-B06 | CLASSIFY 152 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 76
  rows decided: 76
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 47
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 152
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026121220 · leader rows 76 · sample 8 (10% rounded up, at least 8)
  2023-5611-Q20B 2023-5641-Q21-a 2023-5641-Q33B-i 2023-5643-Q17 2023-5651-Q32B-c-d2 2023-5653-Q06 2023C-56C1-Q23-b 2023C-56C1-Q33A-ii
```

## Disagreements and rulings (CHE-10 §3 test)
None.

- Name note: the vault unit committed at B06 is S6-CH02-r1017 (gate log B06, commit 40fc5fc), the same name as the 2024 unit of B05; its verification files carry the suffix -B06 so the 2024 files S6-CH02-r1017__* stay as they were (restored from main 0ea7ff1). The checks above were re-run from the B06 unit's archived part files.
