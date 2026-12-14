# S6-CH05 · S6 verification proof

- Seed: 2026121250 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 23
- Agreement: 23 of 23 = 100.0%
- Disagreements: 0 · first decision ruled wrong: 0
- Checks: all PASS

## Check results
```
unit S6-CH05
scratch: this unit's 400 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH05: 400 CLASSIFY rows · codes used by this unit's origin rows: 52; used once: 14
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH05 | CLASSIFY 400 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 228
  rows decided: 228
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 52
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 400
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026121250 · leader rows 228 · sample 23 (10% rounded up, at least 8)
  2025-5612-Q32A-a 2025-5613-Q32B-a-iii 2025-5623-Q25-a-ii 2025-5641-Q32A-ii-I 2025-5641-Q32B-i-III 2025-5651-Q30A-c-i 2025-5661-Q19A-i 2025-5661-Q25B-iii 2025-5671-Q19A-d1 2025-56B-Q25B-iii 2025C-56BS-Q24A-d1 2026-5621-Q05 2026-5621-Q20-b 2026-5622-Q25-b 2026-5631-Q25B-iii 2026-5632-Q05 2026-5641-Q03 2026-5642-Q18-a 2026-5652-Q25-b 2026-5652-Q25-c 2026-5652-Q26-b 2026-56B-Q06 2026-56B-Q07
```

## Disagreements and rulings (CHE-10 §3 test)
None.
