# Year check · 2022 · batch B07
*Written by che_gate.py 2026-12-04 on 2026-12-28T10:27:31Z from the vault and the check files; every number is computed.*

## Tier 1 · every row, by script
- findings: shuffle 54, text-layer 84

## Tier 2 · blind re-reading
- question rows re-read: 246 (direction 22, sample 56, sample-G4 75, shuffle 54, text-layer 84); scheme parts re-read: 64
- values compared: 1201; mismatches: 106
- decisions: extractor_right 106
- real errors found and fixed: 0
- FIX errata of this check: 0

## Rows checked per paper
Computed by script from YC-2022__SKELETON.csv, __SKELETON-S5.csv, __DIFF.csv, __ADJUDICATE.csv (copies in outputs/logs/yearcheck-2022/) and l1/INSTANCES.csv. "No text layer" marks the ten papers of G4 (her plan): their sample was raised to 40 % of the new rows, at least 6; the VI paper 56/B/5 to 25 %; 8 scheme parts for each VI paper.

| paper | text layer | rows in vault | new rows | question rows re-read blind | of them new rows | scheme parts re-read blind | mismatches | real errors |
|---|---|---|---|---|---|---|---|---|
| T2-2022-5611 | none | 45 | 45 | 18 | 18 | 4 | 8 | 0 |
| T2-2022-5612 | none | 44 | 13 | 9 | 6 | 2 | 3 | 0 |
| T2-2022-5613 | none | 43 | 12 | 9 | 6 | 2 | 4 | 0 |
| T2-2022-5621 | yes | 44 | 44 | 15 | 15 | 4 | 7 | 0 |
| T2-2022-5622 | yes | 43 | 12 | 11 | 3 | 2 | 5 | 0 |
| T2-2022-5623 | yes | 43 | 12 | 14 | 6 | 2 | 7 | 0 |
| T2-2022-5631 | none | 43 | 43 | 18 | 18 | 4 | 3 | 0 |
| T2-2022-5632 | none | 43 | 11 | 7 | 6 | 2 | 3 | 0 |
| T2-2022-5633 | none | 42 | 10 | 7 | 6 | 2 | 2 | 0 |
| T2-2022-5641 | yes | 44 | 44 | 12 | 12 | 4 | 6 | 0 |
| T2-2022-5642 | yes | 44 | 10 | 10 | 3 | 2 | 7 | 0 |
| T2-2022-5643 | yes | 46 | 15 | 13 | 6 | 2 | 11 | 0 |
| T2-2022-5651 | none | 44 | 44 | 18 | 18 | 4 | 5 | 0 |
| T2-2022-5652 | none | 44 | 12 | 13 | 6 | 2 | 5 | 0 |
| T2-2022-5653 | none | 42 | 9 | 13 | 6 | 2 | 5 | 0 |
| T2-2022-56B5 | yes | 43 | 43 | 11 | 11 | 8 | 2 | 0 |
| T2-2022C-5661 | yes | 42 | 42 | 11 | 11 | 4 | 6 | 0 |
| T2-2022C-5662 | yes | 43 | 10 | 10 | 3 | 2 | 7 | 0 |
| T2-2022C-5663 | yes | 42 | 10 | 10 | 4 | 2 | 7 | 0 |
| T2-2022C-56B6 | none | 42 | 42 | 17 | 17 | 8 | 3 | 0 |
| total | | 866 | 483 | 246 | 181 | 64 | 106 | 0 |

The ten papers with no text layer together: 129 question rows re-read, 107 of their 241 new rows.

What the 106 mismatches were: 86 are the vault's own figure pointers inside a stem (F-T2-2022-5621-01 reads as the numbers -2022, 5621 and 1), 20 are formula subscripts, coefficients, locants, a unit mark or marks printed once for several demands. Every one was settled on a 400 dpi crop; the 22 figure-direction rows agreed outright.
