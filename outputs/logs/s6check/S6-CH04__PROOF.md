# S6-CH04 · S6 verification proof

- Seed: 2026121240 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 22
- Agreement: 22 of 22 = 100.0%
- Disagreements: 0 · first decision ruled wrong: 0
- Checks: all PASS

## Check results
```
unit S6-CH04
scratch: this unit's 435 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH04: 435 CLASSIFY rows · codes used by this unit's origin rows: 73; used once: 21
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH04 | CLASSIFY 435 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 214
  rows decided: 214
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 73
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 435
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026121240 · leader rows 214 · sample 22 (10% rounded up, at least 8)
  2025-5622-Q24-c 2025-5651-Q33B-ii-II 2025-5661-Q32A-i-I 2025-5661-Q32B-ii 2025-5671-Q15 2025-56B-Q31B-iii 2025C-56BS-Q12 2025C-56BS-Q31B-i-I 2025C-56BS-Q31B-iii-II 2025C-56S1-Q31A-i 2026-5611-Q15 2026-5611-Q32A-ii 2026-5611-Q32B-iii 2026-5611-Q32B-iv 2026-5621-Q19-a 2026-5621-Q24-a-ii 2026-5651-Q14 2026-5651-Q32B-iv 2026C-56B7-Q06 2026C-56B7-Q31B-i-III 2026C-56B7-Q31B-ii SQP2627-043-Q22-I
```

## Disagreements and rulings (CHE-10 §3 test)
None.
