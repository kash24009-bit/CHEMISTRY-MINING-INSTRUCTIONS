# S6-CH10 · S6 verification proof

- Seed: 2026121300 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 21
- Agreement: 21 of 21 = 100.0%
- Disagreements: 0 · first decision ruled wrong: 0
- Checks: all PASS

## Check results
```
unit S6-CH10
scratch: this unit's 331 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH10: 331 CLASSIFY rows · codes used by this unit's origin rows: 38; used once: 5
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH10 | CLASSIFY 331 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 202
  rows decided: 202
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 38
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 331
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026121300 · leader rows 202 · sample 21 (10% rounded up, at least 8)
  2025-5621-Q28-c 2025-5651-Q28-a 2025-5663-Q12 2025-56B-Q21-d1 2025C-56BS-Q25-b 2025C-56S1-Q17-a 2025C-56S2-Q21-a 2026-5611-Q25-b 2026-5613-Q26-c 2026-5621-Q12 2026-5623-Q28A-b 2026-5631-Q29-a-d1 2026-5631-Q29A-b-i 2026-5641-Q30-b 2026-5651-Q13 2026-5651-Q20-b 2026-5652-Q20-b 2026-5653-Q21-b 2026-56B-Q21B-i 2026C-5671-Q28-b SQP2627-043-Q30-I
```

## Disagreements and rulings (CHE-10 §3 test)
None.
