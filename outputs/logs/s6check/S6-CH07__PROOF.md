# S6-CH07 · S6 verification proof

- Seed: 2026121270 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 15
- Agreement: 15 of 15 = 100.0%
- Disagreements: 0 · first decision ruled wrong: 0
- Checks: all PASS

## Check results
```
unit S6-CH07
scratch: this unit's 271 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH07: 271 CLASSIFY rows · codes used by this unit's origin rows: 64; used once: 24
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH07 | CLASSIFY 271 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 144
  rows decided: 144
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 64
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 271
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026121270 · leader rows 144 · sample 15 (10% rounded up, at least 8)
  2025-5611-Q30-a-i 2025-5621-Q09 2025-5651-Q20 2025-5653-Q26-a-i 2025-5661-Q29A-b-i 2025-5671-Q08 2025-56B-Q22-a 2026-5611-Q08 2026-5612-Q08 2026-5632-Q04 2026-5633-Q03 2026-5633-Q13 2026-5641-Q13 2026C-56B7-Q29B-b-ii-I SQP2627-043-Q29A-III
```

## Disagreements and rulings (CHE-10 §3 test)
None.
