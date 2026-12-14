# S6-CH06 · S6 verification proof

- Seed: 2026121260 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 16
- Agreement: 16 of 16 = 100.0%
- Disagreements: 0 · first decision ruled wrong: 0
- Checks: all PASS

## Check results
```
unit S6-CH06
scratch: this unit's 282 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH06: 282 CLASSIFY rows · codes used by this unit's origin rows: 61; used once: 23
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH06 | CLASSIFY 282 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 159
  rows decided: 159
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 61
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 282
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026121260 · leader rows 159 · sample 16 (10% rounded up, at least 8)
  2025-5621-Q07 2025-5621-Q21-a 2025-5621-Q26-a-ii 2025-5652-Q25-a 2025-5661-Q20-a 2025-5662-Q21-b 2025-5671-Q07 2025C-56BS-Q16 2026-5631-Q17-b 2026-5633-Q28-c 2026-5641-Q21-b 2026-56B-Q20-b 2026C-56B7-Q10 2026C-56B7-Q26-b SQP2627-043-Q27A-II SQP2627-043-Q27B-II
```

## Disagreements and rulings (CHE-10 §3 test)
None.
