# S6-CH05-r1032 · S6 verification proof

- Seed: 2026121250 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 9
- Agreement: 9 of 9 = 100.0%
- Disagreements: 0 · first decision ruled wrong: 0
- Checks: all PASS

## Check results
```
unit S6-CH05-r1032
scratch: this unit's 144 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH05-r1032: 144 CLASSIFY rows · codes used by this unit's origin rows: 39; used once: 25
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH05-r1032 | CLASSIFY 144 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 83
  rows decided: 83
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 39
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 144
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026121250 · leader rows 83 · sample 9 (10% rounded up, at least 8)
  2023-5631-Q32-ii 2023-5631-Q32A-iii-2 2023-5633-Q13 2023-5641-Q28-c 2023-5642-Q14 2023C-56B-Q22B-d2 2023C-56B-Q28A-iii 2023C-56C1-Q27-a 2023C-56C1-Q27-b
```

## Disagreements and rulings (CHE-10 §3 test)
None.
