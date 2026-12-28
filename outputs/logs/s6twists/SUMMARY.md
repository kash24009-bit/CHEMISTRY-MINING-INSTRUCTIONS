# Twist map, 2022 to 2026: how it was checked

Every number here is computed from the files in this folder (2026-12-28, batch 7).

| Chapter | Patterns in 2+ board years | Shapes | Questions placed | Labelled blind | Agree | Disagree, ruled | First label changed |
|---|---|---|---|---|---|---|---|
| 01 | 44 | 81 | 214 | 9 | 8 | 1 | 0 |
| 02 | 62 | 114 | 333 | 12 | 11 | 1 | 0 |
| 03 | 49 | 101 | 285 | 11 | 10 | 1 | 0 |
| 04 | 70 | 132 | 475 | 14 | 14 | 0 | 0 |
| 05 | 43 | 91 | 430 | 10 | 9 | 1 | 0 |
| 06 | 49 | 103 | 276 | 11 | 11 | 0 | 0 |
| 07 | 45 | 99 | 257 | 10 | 8 | 2 | 1 |
| 08 | 65 | 141 | 509 | 15 | 12 | 3 | 0 |
| 09 | 59 | 118 | 322 | 12 | 5 | 7 | 1 |
| 10 | 44 | 105 | 406 | 11 | 9 | 2 | 1 |

Blind sample: 115 shapes, 97 agree, 18 disagree, every one ruled in CH<nn>__DISAGREE.csv; 3 first labels were changed.
Chapter 09 had the most disagreements. Four of its seven were one question, which direction of a reaction is the usual one; the rule is now written: the direction the pattern's scoring line runs is straight, the other is reversed. The same rule was then read across chapters 06 to 09.
3 more labels were changed for the same shape to carry the same label in every chapter (LABELS-CHANGED.csv).
CH<nn>__FIRST.csv holds the first labels as they stood when the sample was drawn, CH<nn>__SHAPES.csv the final ones. The words of some given and asked cells were shortened afterwards; no label or question moved.
Check: `python3 outputs/tools/che_twists.py verify`.
