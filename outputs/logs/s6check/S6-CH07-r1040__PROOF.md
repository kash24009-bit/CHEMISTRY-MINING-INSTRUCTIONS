# S6-CH07-r1040 · S6 verification proof

- Seed: 2026121270 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 9
- Agreement: 8 of 9 = 88.9%
- Disagreements: 1 · first decision ruled wrong: 0
- Checks: all PASS

## Check results
```
unit S6-CH07-r1040
scratch: this unit's 143 CLASSIFY rows taken back out, part files restored
B1 che_s6.py check: PASS
  CHECK PASS S6-CH07-r1040: 143 CLASSIFY rows · codes used by this unit's origin rows: 44; used once: 26
B1 che_gate.py check: PASS
  CHECK PASS | S6-CH07-r1040 | CLASSIFY 143 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 83
  rows decided: 83
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes used (decisions and CLASSIFY): 44
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 143
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
B3 seed 2026121270 · leader rows 83 · sample 9 (10% rounded up, at least 8)
  2023-5611-Q28-b 2023-5621-Q09 2023-5621-Q26A-ii 2023-5631-Q26-a 2023-5651-Q23-a 2023C-56B-Q31A-iii-1 2023C-56C1-Q01 2023C-56C2-Q26-a 2023C-56C3-Q26-b
```

## Disagreements and rulings (CHE-10 §3 test)
- 2023C-56C2-Q26-a: first CH-07-010, blind CH-07-074 -> ruling CH-07-010 (first decision right). The row is oxidation of a secondary alcohol by an oxidising agent (CrO3), the chain CH-07-010 holds: which oxidant takes which alcohol to which carbonyl product, one mark for the line with the reagent over the arrow; its own vault precedents carry the same line as an equation: 2024-56B-Q28-a (Propan-2-ol to Propanone, scheme CH3-CH(OH)-CH3 -[CrO3]-> CH3COCH3, 1 mark) and 2023-5612-Q28-d (Ethanol to Ethanal, -[PCC]->), both CH-07-010. CH-07-074 is catalytic dehydrogenation over Cu at 573 K (its scheme line names Cu at 573 K, and its 3-degree case gives an alkene, 2023-5621-Q26B-iii), a different reaction and idea; nothing in this row's question or scheme mentions Cu or 573 K, so by the 3.1 test a student who mastered CH-07-010 scores full marks here with no new idea, and the 074 skeleton does not apply. Evidence: Question crop /home/claude/render/S6ADJ/2023C-56C2-Q26-a/q/p13.png (56/C/2 page 13, 300 dpi): '26. Write the chemical equation for the following : 1+1+1 (a) Oxidation of secondary alcohol to ketone by chromic anhydride (CrO3).' Scheme crop /home/claude/render/S6ADJ/2023C-56C2-Q26-a/ms/p5.png (56/C/2 scheme page 5, 300 dpi): '26. (a) R-CH(OH)-R' -[CrO3]-> R-C(=O)-R'' with 1 in the marks column; no Cu, no 573 K, no other line.
