# S6-CH09-1 · S6 verification proof

- Seed: 2026121291 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 9
- Agreement: 9 of 9 = 100.0%
- Disagreements: 0 · first decision ruled wrong: 0
- Checks: all PASS

## Check results
```
unit S6-CH09-1
scratch: this unit's 162 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH09-1: 162 CLASSIFY rows · codes used by this unit's origin rows: 42; used once: 18
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH09-1 | CLASSIFY 162 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 83
  rows decided: 83
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 42
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 162
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026121291 · leader rows 83 · sample 9 (10% rounded up, at least 8)
  2025-5641-Q03 2025-5641-Q26-c 2025-5651-Q04 2025-5661-Q15 2025-5671-Q30-a-ii 2025C-56BS-Q29A-b-i 2026-5651-Q19-b 2026-5653-Q19-b 2026-56B-Q10
```

## Disagreements and rulings (CHE-10 §3 test)
None.
