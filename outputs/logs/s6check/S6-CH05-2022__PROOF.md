# S6-CH05-2022 · S6 verification proof

- Seed: 2026123272 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 8
- Agreement: 8 of 8 = 100.0%
- Disagreements: 0 · first decision ruled wrong: 0
- Checks: all PASS

## Check results
```
unit S6-CH05-2022
scratch: this unit's 77 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH05-2022: 77 CLASSIFY rows · codes used by this unit's origin rows: 14; used once: 6
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH05-2022 | CLASSIFY 77 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 51
  rows decided: 51
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 14
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 77
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026123272 · leader rows 51 · sample 8 (10% rounded up, at least 8)
  T2-2022-5611-Q05B-iii T2-2022-5621-Q04A-iii T2-2022-5641-Q05B-ii T2-2022-5642-Q05B-ii T2-2022-5651-Q05A-iii T2-2022-5652-Q05B-i-ii T2-2022-5653-Q05-c T2-2022C-5661-Q09-b
```

## Disagreements and rulings (CHE-10 §3 test)
None.
