# S6-CH06-r1036 · S6 verification proof

- Seed: 2026121260 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 8
- Agreement: 8 of 8 = 100.0%
- Disagreements: 0 · first decision ruled wrong: 0
- Checks: all PASS

## Check results
```
unit S6-CH06-r1036
scratch: this unit's 153 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH06-r1036: 153 CLASSIFY rows · codes used by this unit's origin rows: 42; used once: 22
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH06-r1036 | CLASSIFY 153 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 75
  rows decided: 75
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 42
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 153
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026121260 · leader rows 75 · sample 8 (10% rounded up, at least 8)
  2023-5611-Q27-a 2023-5611-Q27-b 2023-5611-Q27-c 2023-5621-Q27-c 2023-5622-Q06 2023-5623-Q18 2023-56B-Q29-c 2023C-56C1-Q30B-iii
```

## Disagreements and rulings (CHE-10 §3 test)
None.
