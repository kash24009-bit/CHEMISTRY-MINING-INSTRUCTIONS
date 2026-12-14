# S6-CH04-r1029 · S6 verification proof

- Seed: 2026121240 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 9
- Agreement: 9 of 9 = 100.0%
- Disagreements: 0 · first decision ruled wrong: 0
- Checks: all PASS

## Check results
```
unit S6-CH04-r1029
scratch: this unit's 182 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH04-r1029: 182 CLASSIFY rows · codes used by this unit's origin rows: 50; used once: 32
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH04-r1029 | CLASSIFY 182 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 85
  rows decided: 85
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 50
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 182
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026121240 · leader rows 85 · sample 9 (10% rounded up, at least 8)
  2024-5621-Q30A-c-ii 2024-5621-Q30B-c-i 2024-5641-Q31-e 2024-5651-Q31-a 2024-5651-Q31-b 2024-5651-Q31-g 2024-56B-Q32A-iii 2024-56B-Q32B-i-3 2024C-56S1-Q31-d
```

## Disagreements and rulings (CHE-10 §3 test)
None.

## Left for the S6 review
- 2024-5651-Q31-g stays CH-04-048, the code both readers gave it; the blind reader's confidence was L because the scheme's reason line covers transition metals in general (ionic against covalent character rising with oxidation state).
