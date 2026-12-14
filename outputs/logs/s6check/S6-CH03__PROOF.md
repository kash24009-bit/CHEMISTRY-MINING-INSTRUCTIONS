# S6-CH03 · S6 verification proof

- Seed: 2026121230 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 15
- Agreement: 15 of 15 = 100.0%
- Disagreements: 0 · first decision ruled wrong: 0
- Checks: all PASS

## Check results
```
unit S6-CH03
scratch: this unit's 259 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH03: 259 CLASSIFY rows · codes used by this unit's origin rows: 62; used once: 27
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH03 | CLASSIFY 259 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 143
  rows decided: 143
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 62
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 259
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026121230 · leader rows 143 · sample 15 (10% rounded up, at least 8)
  2025-5641-Q33A-ii-I 2025-5663-Q14 2025-5671-Q18-d2 2025C-56BS-Q30A-b-i 2025C-56S1-Q21-b 2026-5612-Q04 2026-5613-Q11 2026-5622-Q18-b-i 2026-5641-Q27-c 2026C-5671-Q18-ii 2026C-5671-Q31A-ii-I 2026C-5671-Q31B-i 2026C-5672-Q18-i 2026C-56B7-Q18 SQP2627-043-Q11
```

## Disagreements and rulings (CHE-10 §3 test)
None.
