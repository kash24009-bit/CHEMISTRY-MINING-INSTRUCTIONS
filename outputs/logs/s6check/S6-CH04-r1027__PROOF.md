# S6-CH04-r1027 · S6 verification proof

- Seed: 2026121240 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 9
- Agreement: 9 of 9 = 100.0%
- Disagreements: 0 · first decision ruled wrong: 0
- Checks: all PASS

## Check results
```
unit S6-CH04-r1027
scratch: this unit's 163 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH04-r1027: 163 CLASSIFY rows · codes used by this unit's origin rows: 52; used once: 34
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH04-r1027 | CLASSIFY 163 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 89
  rows decided: 89
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 52
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 163
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026121240 · leader rows 89 · sample 9 (10% rounded up, at least 8)
  2023-5621-Q33B-II 2023-5621-Q33B-III 2023-5641-Q34A-ii-1 2023-5641-Q34B-iv 2023-5642-Q04 2023-5652-Q35-b 2023-5653-Q35-b 2023C-56C1-Q35-b 2023C-56C3-Q22-a
```

## Disagreements and rulings (CHE-10 §3 test)
None.
