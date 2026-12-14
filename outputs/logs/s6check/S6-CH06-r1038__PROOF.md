# S6-CH06-r1038 · S6 verification proof

- Seed: 2026121260 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 8
- Agreement: 8 of 8 = 100.0%
- Disagreements: 0 · first decision ruled wrong: 0
- Checks: all PASS

## Check results
```
unit S6-CH06-r1038
scratch: this unit's 119 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH06-r1038: 119 CLASSIFY rows · codes used by this unit's origin rows: 37; used once: 14
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH06-r1038 | CLASSIFY 119 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 80
  rows decided: 80
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 37
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 119
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026121260 · leader rows 80 · sample 8 (10% rounded up, at least 8)
  2024-5611-Q20B-ii 2024-5611-Q25-b 2024-5622-Q04 2024-5623-Q04 2024-5631-Q20-a 2024-5652-Q28-b 2024C-56S2-Q24-b 2024C-56S3-Q21-b
```

## Disagreements and rulings (CHE-10 §3 test)
None.
