# S6-CH03-r1023 · S6 verification proof

- Seed: 2026121230 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 8
- Agreement: 6 of 8 = 75.0%
- Disagreements: 2 · first decision ruled wrong: 2
- Checks: all PASS

## Check results
```
unit S6-CH03-r1023
scratch: this unit's 100 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH03-r1023: 100 CLASSIFY rows · codes used by this unit's origin rows: 41; used once: 28
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH03-r1023 | CLASSIFY 100 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 65
  rows decided: 65
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 41
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 100
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026121230 · leader rows 65 · sample 8 (10% rounded up, at least 8)
  2024-5613-Q19-b 2024-5631-Q18-a 2024-5643-Q17-b 2024-56B-Q24-a 2024-56B-Q29-a 2024-56B-Q29B-c 2024C-56BS-Q31B-i 2024C-56S3-Q27-c
```

## Disagreements and rulings (CHE-10 §3 test)
- 2024-5631-Q18-a: first CH-03-020, blind CH-03-003 -> ruling CH-03-003 (first decision wrong). unknown is the order, found by writing the rate law with an unknown power for two conditions and taking their ratio: the ratio-of-experiments line of 003 (which already holds the 1-mark orders-only part 2024-5611-Q23-a); 020 asks the reverse unknown, the factor by which the rate changes when the order is given Evidence: (a)Rate = k[X]^p; 27 Rate = k[3X]^p; therefore 27 = 3^p; (3)^3 = 3^p; p = 3 Third order (1)
- 2024C-56S3-Q27-c: first CH-03-009, blind NONE -> ruling CH-03-077 (first decision wrong). asks two numbers, molecularity and order, each with its own half mark; 009 asks a definition, condition or example; 047 gives the order only, so molecularity is an extra marked sub-result (3.2 rule 4); 019 needs a mechanism; no VERIFIED code passes, new code CH-03-077; same printed lines as origin row 2024C-56S1-Q28-b, re-decided with it Evidence: (c) Molecularity = 2 and order = 1 (printed 0.5 + 0.5 in one cell)

## Fix applied
- Unit S6-FIX-CH03-2024 (gate commit 75187f8), through `che_s6.py registry` and `expand --any`: ER-B05-250 to ER-B05-261. 2024-5631-Q18-a moves from CH-03-020 to CH-03-003 (ruling 1); new code CH-03-077 (molecularity and order of a reaction with water in excess), issued at S6 from 2024C-56S3-Q27-c, takes that row (ruling 2) and 2024C-56S1-Q28-b, which prints the same lines, raised by the adjudicator; shuffles follow.
- Left for the S6 review: 2024-5611-Q23-c (rate from known k and orders) stays under CH-03-020; the adjudicator asks that its code be looked at.
