# S6-CH08 · S6 verification proof

- Seed: 2026121280 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 22
- Agreement: 21 of 22 = 95.5%
- Disagreements: 1 · first decision ruled wrong: 1
- Checks: all PASS

## Check results
```
unit S6-CH08
scratch: this unit's 479 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH08: 479 CLASSIFY rows · codes used by this unit's origin rows: 76; used once: 27
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH08 | CLASSIFY 479 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 219
  rows decided: 219
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 76
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 479
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026121280 · leader rows 219 · sample 22 (10% rounded up, at least 8)
  2025-5611-Q09 2025-5611-Q33B 2025-5621-Q31B-d 2025-5641-Q27 2025-5652-Q27 2025-5653-Q27-b 2025-56B-Q32A-b-i 2025C-56BS-Q33A-ii-I 2026-5611-Q26-c 2026-5611-Q31A-i-I 2026-5611-Q31B-iv 2026-5613-Q12 2026-5621-Q27-c 2026-5621-Q31B-a-iii 2026-5641-Q32B-i-I 2026-5641-Q32B-ii-I 2026-5651-Q01 2026-5651-Q27-a 2026-5651-Q27-b 2026-5653-Q27-c 2026-56B-Q31A-i 2026C-5673-Q22A-iii
```

## Disagreements and rulings (CHE-10 §3 test)
- 2025C-56BS-Q33A-ii-I: first CH-08-009, blind CH-08-078 -> ruling CH-08-078 (first decision wrong). The scheme's one mark line is the iodoform test (heating with NaOH and I2, yellow CHI3 from the CH3CO compound), the same line as CH-08-078's first instance 2026-5631-Q32A-ii up to compounds, while CH-08-009's skeleton is a Tollens' or Fehling's line and no alternative test is printed for this row, so only CH-08-078 passes the §3.1 test. Evidence: (ii) (I) C6H5-COCH3 on heating with NaOH & I2 will give yellow ppt. of CHI3, whereas C6H5-CHO will not.

## Fix applied
- Unit S6-FIX-CH08 (gate commit 1186a77), through `che_s6.py expand --any`: ER-B04-001 and ER-B04-002 move 2025C-56BS-Q33A-ii-I from CH-08-009 to CH-08-078 (the ruling above). ER-B04-003 moves 2026-56B-Q31B-ii-I the same way on the same evidence, raised by the adjudicator: its only printed line is "On heating with NaOH & I2, propanone form precipitate of CHI3, whereas propanal does not." and no other test is printed.
- Left for the S6 review (flag file): 2025-5653-Q21-b and 2025C-56S1-Q33B-ii-II, still CH-08-009, print the iodoform line with "any other suitable chemical test" accepted.
