# Instructor calibration · Chemistry (043) · vault batch B06 · board years 2023, 2024, 2025, 2026 · years closed: 2023 · PREVIEW (not every year is closed)
_TOOL OUTPUT - regenerate with mining_instructor.py analyse; never edit by hand_

Weights chosen (backtested on 2025, 2026): frac 1, last 0, sqp 0, spread 2, fam 0.5
frac = share of eligible earlier years it was asked in; last = asked the year before; sqp = in that session's sample paper; spread = share of that year's board papers carrying it; fam = its skill family's frac.

## Chance by score group (pooled over the backtest years)

| group | patterns | came back | share of marks it held |
|---|---|---|---|
| 1 | 146 | 19% | 2% |
| 2 | 147 | 19% | 2% |
| 3 | 147 | 25% | 3% |
| 4 | 147 | 25% | 4% |
| 5 | 147 | 33% | 5% |
| 6 | 146 | 38% | 6% |
| 7 | 147 | 48% | 8% |
| 8 | 147 | 51% | 9% |
| 9 | 147 | 67% | 13% |
| 10 | 147 | 87% | 27% |

Return groups: 1, 2 (together 5% of the backtest years' marks; the limit is 5%).

## Against the baselines (same number of patterns studied)

Predicting 2025:
| baseline | patterns | baseline covers | instructor covers |
|---|---|---|---|
| last year only | 445 | 61% | 67% |
| kit default score | 267 | 52% | 53% |
| random x100 (mean) | 267 | 31% | 53% |

Predicting 2026:
| baseline | patterns | baseline covers | instructor covers |
|---|---|---|---|
| last year only | 459 | 67% | 70% |
| kit default score | 320 | 59% | 60% |
| random x100 (mean) | 320 | 33% | 60% |

Patterns - trust: the instructor beat every baseline in every backtest year.

## Skill families against the baselines (same number of families studied)

Predicting 2025:
| baseline | families | baseline covers | instructor covers |
|---|---|---|---|
| last year only | 106 | 97% | 98% |
| kit default score | 46 | 71% | 71% |
| random x100 (mean) | 46 | 40% | 71% |

Predicting 2026:
| baseline | families | baseline covers | instructor covers |
|---|---|---|---|
| last year only | 112 | 98% | 99% |
| kit default score | 48 | 73% | 73% |
| random x100 (mean) | 48 | 41% | 73% |

Families - trust NOT claimed: at least one baseline matched or beat the instructor in a backtest year.

## How often a pattern came back, by how many earlier years it was asked in

| predicting | level | asked in | came back |
|---|---|---|---|
| 2025 | pattern | 1 of 2 years | 137/428 = 32% |
| 2025 | pattern | 2 of 2 years | 156/240 = 65% |
| 2025 | family | 1 of 2 years | 10/15 = 67% |
| 2025 | family | 2 of 2 years | 96/101 = 95% |
| 2026 | pattern | 1 of 3 years | 89/408 = 22% |
| 2026 | pattern | 2 of 3 years | 96/217 = 44% |
| 2026 | pattern | 3 of 3 years | 128/175 = 73% |
| 2026 | family | 1 of 3 years | 4/9 = 44% |
| 2026 | family | 2 of 3 years | 7/13 = 54% |
| 2026 | family | 3 of 3 years | 96/98 = 98% |

## Asked last year, or not

| predicting | asked in | incl. last year | not last year |
|---|---|---|---|
| 2025 | 1 yrs | 60/205 = 29% | 77/223 = 35% |
| 2025 | 2 yrs | 156/240 = 65% | - |
| 2026 | 1 yrs | 35/132 = 27% | 54/276 = 20% |
| 2026 | 2 yrs | 71/152 = 47% | 25/65 = 38% |
| 2026 | 3 yrs | 128/175 = 73% | - |

## The sample paper as a signal

| predicting | sample-paper patterns never on a board paper | asked that year | sample-paper patterns seen before | asked that year |
|---|---|---|---|---|
| 2025 | 0 | - | 0 | - |
| 2026 | 0 | - | 0 | - |

## What each older year adds (share of the target's marks already seen)

| predicting | earlier years used | patterns seen | families seen |
|---|---|---|---|
| 2025 | 2024 | 61% | 97% |
| 2025 | 2023+2024 | 77% | 100% |
| 2026 | 2025 | 67% | 98% |
| 2026 | 2024+2025 | 78% | 99% |
| 2026 | 2023+2024+2025 | 83% | 100% |

## Study efficiency: the top share of patterns, ranked on earlier years only

| predicting | top share | patterns | marks covered |
|---|---|---|---|
| 2025 | 20% | 134 | 38% |
| 2025 | 40% | 267 | 53% |
| 2025 | 60% | 401 | 65% |
| 2025 | 80% | 534 | 72% |
| 2025 | 100% | 668 | 77% |
| 2026 | 20% | 160 | 43% |
| 2026 | 40% | 320 | 60% |
| 2026 | 60% | 480 | 71% |
| 2026 | 80% | 640 | 78% |
| 2026 | 100% | 800 | 83% |
