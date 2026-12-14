# S6-CH01-r1010 · S6 verification proof

- Seed: 2026121210 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 8
- Agreement: 7 of 8 = 87.5%
- Disagreements: 1 · first decision ruled wrong: 1
- Checks: all PASS

## Check results
```
unit S6-CH01-r1010
scratch: this unit's 126 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH01-r1010: 126 CLASSIFY rows · codes used by this unit's origin rows: 39; used once: 26
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH01-r1010 | CLASSIFY 126 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 63
  rows decided: 63
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 39
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 126
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026121210 · leader rows 63 · sample 8 (10% rounded up, at least 8)
  2024-5612-Q16 2024-5613-Q15 2024-5621-Q09 2024-5623-Q08 2024-5631-Q17A-d2 2024-5641-Q32A-i 2024-5651-Q32B-i 2024C-56BS-Q16
```

## Disagreements and rulings (CHE-10 §3 test)
- 2024-5651-Q32B-i: first CH-01-007, blind CH-01-010 -> ruling CH-01-010 (first decision wrong). Inverse chain: Delta T_b is taken from the two boiling points, then Delta T_b = K_b w_B 1000/(M_B W_A) is solved for a solute quantity; line for line the CH-01-010 skeleton (2026-5621-Q22), isolating w_B instead of M_B is the same rearrangement with no new idea (§3.1, §3.2 rules 2-3). CH-01-007 (2026-5623-Q22) runs forward from known masses to Delta T and then the solution's freezing point; that last marked line is absent here and Delta T is an input, not the unknown (§3.3 different unknown that changes the chain). Evidence: Delta T_b =100-99.68 deg C = 0.32 deg C; ... 0.32 = 0.52 x w_B x 1000 / 342 x 500; w_B= 0.32 x 342 /0.52 x 2 = 105.23 g

## Fix applied
- Unit S6-FIX-CH01-2024 (gate commit d0c825c), through `che_s6.py expand --any`: ER-B05-227 to ER-B05-247 move 2024-5651-Q32B-i (the ruling above), with the same chain 2024-5651-Q32A-i and 2025C-56S1-Q32B-ii, raised by the adjudicator, and their shuffles, from CH-01-007 to CH-01-010.
- Left for the S6 review: CH-01-010's name says "molar mass"; the adjudicator suggests widening it to the mass of solute too (a REGISTRY edit, no new code).
