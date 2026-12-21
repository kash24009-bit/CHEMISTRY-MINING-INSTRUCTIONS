# S6-CH05-r1033 · S6 verification proof

- Seed: 2026121250 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 9
- Agreement: 9 of 9 = 100.0%
- Disagreements: 0 · first decision ruled wrong: 0
- Checks: all PASS

## Check results
```
unit S6-CH05-r1033
scratch: this unit's 164 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH05-r1033: 164 CLASSIFY rows · codes used by this unit's origin rows: 42; used once: 25
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH05-r1033 | CLASSIFY 164 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 88
  rows decided: 88
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 42
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 164
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026121250 · leader rows 88 · sample 9 (10% rounded up, at least 8)
  2024-5631-Q33-a 2024-5631-Q33-c 2024-5631-Q33-g-i 2024-5641-Q29-a 2024-5641-Q29A-c-ii 2024-56B-Q18A-ii 2024-56B-Q25-a 2024C-56S1-Q02 2024C-56S1-Q03
```

## Disagreements and rulings (CHE-10 §3 test)
None.
