# S6-CH08-r1048 · S6 verification proof

- Seed: 2026121280 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 10
- Agreement: 10 of 10 = 100.0%
- Disagreements: 0 · first decision ruled wrong: 0
- Checks: all PASS

## Check results
```
unit S6-CH08-r1048
scratch: this unit's 185 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH08-r1048: 185 CLASSIFY rows · codes used by this unit's origin rows: 52; used once: 30
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH08-r1048 | CLASSIFY 185 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 97
  rows decided: 97
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 52
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 185
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026121280 · leader rows 97 · sample 10 (10% rounded up, at least 8)
  2023-5631-Q34B-i-1 2023-5633-Q05 2023-5642-Q07 2023-5651-Q17 2023-5651-Q34A-i 2023-5652-Q17 2023C-56B-Q12 2023C-56B-Q24-b 2023C-56B-Q35A-i-1 2023C-56B-Q35B-i-1
```

## Disagreements and rulings (CHE-10 §3 test)
None.
