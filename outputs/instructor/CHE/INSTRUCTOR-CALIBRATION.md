# Instructor calibration · Chemistry (043) · vault batch B07 · board years 2022, 2023, 2024, 2025, 2026 · years closed: 2023 · PREVIEW (not every year is closed)
_TOOL OUTPUT - regenerate with mining_instructor.py analyse; never edit by hand_

Weights chosen (backtested on 2024, 2025, 2026): frac 1, last 0.5, sqp 0, spread 2, fam 0
frac = share of eligible earlier years it was asked in; last = asked the year before; sqp = in that session's sample paper; spread = share of that year's board papers carrying it; fam = its skill family's frac.

## Chance by score group (pooled over the backtest years)

| group | patterns | came back | share of marks it held |
|---|---|---|---|
| 1 | 218 | 20% | 2% |
| 2 | 219 | 20% | 3% |
| 3 | 219 | 29% | 4% |
| 4 | 219 | 29% | 4% |
| 5 | 219 | 30% | 5% |
| 6 | 218 | 33% | 5% |
| 7 | 219 | 39% | 8% |
| 8 | 219 | 53% | 10% |
| 9 | 219 | 58% | 12% |
| 10 | 219 | 82% | 25% |

Return groups: 2 (together 3% of the backtest years' marks; the limit is 5%).

## Against the baselines (same number of patterns studied)

Predicting 2024:
| baseline | patterns | baseline covers | instructor covers |
|---|---|---|---|
| last year only | 467 | 67% | 67% |
| kit default score | 230 | 39% | 44% |
| random x100 (mean) | 230 | 29% | 44% |

Predicting 2025:
| baseline | patterns | baseline covers | instructor covers |
|---|---|---|---|
| last year only | 443 | 61% | 66% |
| kit default score | 297 | 53% | 55% |
| random x100 (mean) | 297 | 31% | 55% |

Predicting 2026:
| baseline | patterns | baseline covers | instructor covers |
|---|---|---|---|
| last year only | 465 | 66% | 67% |
| kit default score | 348 | 59% | 60% |
| random x100 (mean) | 348 | 34% | 60% |

Patterns - trust: the instructor beat every baseline in every backtest year.

## Skill families against the baselines (same number of families studied)

Predicting 2024:
| baseline | families | baseline covers | instructor covers |
|---|---|---|---|
| last year only | 111 | 99% | 99% |
| kit default score | 47 | 63% | 70% |
| random x100 (mean) | 47 | 40% | 70% |

Predicting 2025:
| baseline | families | baseline covers | instructor covers |
|---|---|---|---|
| last year only | 106 | 97% | 96% |
| kit default score | 49 | 66% | 74% |
| random x100 (mean) | 49 | 40% | 74% |

Predicting 2026:
| baseline | families | baseline covers | instructor covers |
|---|---|---|---|
| last year only | 112 | 98% | 98% |
| kit default score | 50 | 64% | 75% |
| random x100 (mean) | 50 | 40% | 75% |

Families - trust NOT claimed: at least one baseline matched or beat the instructor in a backtest year.

## How often a pattern came back, by how many earlier years it was asked in

| predicting | level | asked in | came back |
|---|---|---|---|
| 2024 | pattern | 1 of 2 years | 182/478 = 38% |
| 2024 | pattern | 2 of 2 years | 57/96 = 59% |
| 2024 | family | 1 of 2 years | 52/69 = 75% |
| 2024 | family | 2 of 2 years | 49/49 = 100% |
| 2025 | pattern | 1 of 3 years | 109/440 = 25% |
| 2025 | pattern | 2 of 3 years | 138/236 = 58% |
| 2025 | pattern | 3 of 3 years | 54/67 = 81% |
| 2025 | family | 1 of 3 years | 9/20 = 45% |
| 2025 | family | 2 of 3 years | 50/53 = 94% |
| 2025 | family | 3 of 3 years | 47/49 = 96% |
| 2026 | pattern | 1 of 4 years | 89/444 = 20% |
| 2026 | pattern | 2 of 4 years | 81/207 = 39% |
| 2026 | pattern | 3 of 4 years | 104/160 = 65% |
| 2026 | pattern | 4 of 4 years | 45/60 = 75% |
| 2026 | family | 1 of 4 years | 4/15 = 27% |
| 2026 | family | 2 of 4 years | 6/10 = 60% |
| 2026 | family | 3 of 4 years | 51/54 = 94% |
| 2026 | family | 4 of 4 years | 46/47 = 98% |

## Asked last year, or not

| predicting | asked in | incl. last year | not last year |
|---|---|---|---|
| 2024 | 1 yrs | 152/371 = 41% | 30/107 = 28% |
| 2024 | 2 yrs | 57/96 = 59% | - |
| 2025 | 1 yrs | 41/169 = 24% | 68/271 = 25% |
| 2025 | 2 yrs | 120/207 = 58% | 18/29 = 62% |
| 2025 | 3 yrs | 54/67 = 81% | - |
| 2026 | 1 yrs | 33/128 = 26% | 56/316 = 18% |
| 2026 | 2 yrs | 53/124 = 43% | 28/83 = 34% |
| 2026 | 3 yrs | 101/153 = 66% | 3/7 = 43% |
| 2026 | 4 yrs | 45/60 = 75% | - |

## The sample paper as a signal

| predicting | sample-paper patterns never on a board paper | asked that year | sample-paper patterns seen before | asked that year |
|---|---|---|---|---|
| 2024 | 0 | - | 0 | - |
| 2025 | 0 | - | 0 | - |
| 2026 | 0 | - | 0 | - |

## What each older year adds (share of the target's marks already seen)

| predicting | earlier years used | patterns seen | families seen |
|---|---|---|---|
| 2024 | 2023 | 67% | 99% |
| 2024 | 2022+2023 | 72% | 100% |
| 2025 | 2024 | 61% | 97% |
| 2025 | 2023+2024 | 77% | 100% |
| 2025 | 2022+2023+2024 | 78% | 100% |
| 2026 | 2025 | 66% | 98% |
| 2026 | 2024+2025 | 78% | 99% |
| 2026 | 2023+2024+2025 | 83% | 100% |
| 2026 | 2022+2023+2024+2025 | 84% | 100% |

## Study efficiency: the top share of patterns, ranked on earlier years only

| predicting | top share | patterns | marks covered |
|---|---|---|---|
| 2024 | 20% | 115 | 30% |
| 2024 | 40% | 230 | 44% |
| 2024 | 60% | 344 | 61% |
| 2024 | 80% | 459 | 67% |
| 2024 | 100% | 574 | 72% |
| 2025 | 20% | 149 | 37% |
| 2025 | 40% | 297 | 55% |
| 2025 | 60% | 446 | 66% |
| 2025 | 80% | 594 | 75% |
| 2025 | 100% | 743 | 78% |
| 2026 | 20% | 174 | 46% |
| 2026 | 40% | 348 | 60% |
| 2026 | 60% | 523 | 70% |
| 2026 | 80% | 697 | 78% |
| 2026 | 100% | 871 | 84% |
