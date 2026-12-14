# S6-CH09-2 · S6 verification proof

- Seed: 2026121292 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 9
- Agreement: 9 of 9 = 100.0%
- Disagreements: 0 · first decision ruled wrong: 0
- Checks: all PASS

## Check results
```
unit S6-CH09-2
scratch: this unit's 135 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH09-2: 135 CLASSIFY rows · codes used by this unit's origin rows: 34; used once: 12
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH09-2 | CLASSIFY 135 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 82
  rows decided: 82
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 34
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 135
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026121292 · leader rows 82 · sample 9 (10% rounded up, at least 8)
  2025-5651-Q32A-iv-II 2025-5673-Q10 2025C-56BS-Q05 2026-5611-Q11 2026-5611-Q29A-b 2026-5642-Q23-b 2026-5643-Q07 2026-5643-Q22-b 2026C-56B7-Q28-a
```

## Disagreements and rulings (CHE-10 §3 test)
None.
