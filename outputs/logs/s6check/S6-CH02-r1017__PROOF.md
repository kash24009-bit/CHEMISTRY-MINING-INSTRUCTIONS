# S6-CH02-r1017 · S6 verification proof

- Seed: 2026121220 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 8
- Agreement: 7 of 8 = 87.5%
- Disagreements: 1 · first decision ruled wrong: 1
- Checks: all PASS

## Check results
```
unit S6-CH02-r1017
scratch: this unit's 145 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH02-r1017: 145 CLASSIFY rows · codes used by this unit's origin rows: 46; used once: 28
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH02-r1017 | CLASSIFY 145 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 73
  rows decided: 73
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 46
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 145
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026121220 · leader rows 73 · sample 8 (10% rounded up, at least 8)
  2024-5611-Q29-a 2024-5633-Q11 2024-5641-Q30-b 2024-5651-Q07 2024-5652-Q10 2024-56B-Q33A-i-1 2024-56B-Q33A-ii 2024C-56S1-Q32A-i-d2
```

## Disagreements and rulings (CHE-10 §3 test)
- 2024-56B-Q33A-i-1: first CH-02-018, blind NONE -> ruling CH-02-097 (first decision wrong). Fails 3.1/3.2 item 2: 018 asks the direction of current flow (cathode to anode); this asks the sign of an electrode, a different unknown needing the fact that the anode is negative. No VERIFIED code passes (001 notation, 002 feasibility, 020 MCQ group, 088 carriers); new code CH-02-097 issued Evidence: (i) Anode (Zn) (the scheme labels the paper's (1) as (i)); 018 first instance: (b) (i) Current will flow from Silver to Zinc /cathode to anode

## Fix applied
- Unit S6-FIX-CH02-2024 (gate commit a5ed82e), through `che_s6.py registry` and `expand --any`: new code CH-02-097 (name the negatively charged electrode as the anode), issued at S6 from 2024-56B-Q33A-i-1; ER-B05-248 and ER-B05-249 move that row from CH-02-018 to CH-02-097 (the ruling above). The other rows under CH-02-018 ask the direction of current and stay.
