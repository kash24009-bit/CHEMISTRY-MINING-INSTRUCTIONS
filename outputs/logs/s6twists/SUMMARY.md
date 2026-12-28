# Twist map, 2022 to 2026: how it was checked

Every number here is computed from the files in this folder (2026-12-28, batch 7).

| Chapter | Patterns in 2+ board years | Shapes | Questions placed | First blind sample: agree | Disagreements, all ruled | Shapes whose label changed, all rounds |
|---|---|---|---|---|---|---|
| 01 | 44 | 81 | 214 | 8 of 9 | 1 | 0 |
| 02 | 62 | 114 | 333 | 11 of 12 | 1 | 0 |
| 03 | 49 | 101 | 285 | 10 of 11 | 1 | 0 |
| 04 | 70 | 132 | 475 | 14 of 14 | 0 | 0 |
| 05 | 43 | 91 | 430 | 9 of 10 | 1 | 0 |
| 06 | 49 | 103 | 276 | 11 of 11 | 0 | 5 |
| 07 | 45 | 99 | 257 | 8 of 10 | 2 | 5 |
| 08 | 65 | 141 | 509 | 12 of 15 | 3 | 5 |
| 09 | 59 | 118 | 322 | 5 of 12 | 7 | 9 |
| 10 | 44 | 105 | 406 | 9 of 11 | 2 | 4 |

**First blind sample:** 97 of 115 shapes agree; all 18 disagreements ruled in CH<nn>__DISAGREE.csv. Chapter 09 was the weak one, 5 of 12: four of its seven disagreements were one question, which direction of a reaction is the usual one.

**Correction to the first version of this page.** It said that the direction rule had been read across chapters 06 to 09. That was a search by keywords over the shape names, not a reading of every shape, and it changed no direction label. The reading below replaced it.

**Second reading, under the written rule (DIRECTION-RULE.md):** a fresh reader read all 118 shapes of chapter 09 against their questions (REREAD-CH09.csv) and applied the rule to every pattern of chapters 06, 07, 08 and 10 with a reversed shape or more than one shape (REREAD-OTHERS.csv). It proposed 6 changes in chapter 09 and 11 in the others; all were accepted, and three more followed from the rulings on them. Every pattern of chapters 01 to 05 with a reversed shape was then held against the rule: no change.

**Fresh blind sample of chapter 09,** drawn from shapes not sampled before, by another reader who had the written rule: 11 of 12 agree. The one disagreement is ruled (CH09-2__DISAGREE.csv) and changed two labels, that shape and the same turn in a second pattern.

**Labels changed in all:** 28 (LABELS-CHANGED.csv, each with its reason and who found it): blind sample 3; consistency across chapters 3; second reading under DIRECTION-RULE.md 17; ruling after the second reading 3; the same turn 1; second blind sample 1.

CH<nn>__FIRST.csv holds the labels as they stood when a sample was drawn, CH<nn>__SHAPES.csv the final ones. The words of some given and asked cells were shortened afterwards; no question moved.
Check: `python3 outputs/tools/che_twists.py verify`.
