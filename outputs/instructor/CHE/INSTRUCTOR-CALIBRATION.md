# Instructor calibration · Chemistry (043) · vault batch B05 · board years 2024, 2025, 2026 · years closed: none · PREVIEW (not every year is closed)
_TOOL OUTPUT - regenerate with mining_instructor.py analyse; never edit by hand_

Weights chosen (backtested on 2026): frac 1, last 0.5, sqp 0, spread 2, fam 2
frac = share of eligible earlier years it was asked in; last = asked the year before; sqp = in that session's sample paper; spread = share of that year's board papers carrying it; fam = its skill family's frac.

## Chance by score group (pooled over the backtest years)

| group | patterns | came back | share of marks it held |
|---|---|---|---|
| 1 | 66 | 23% | 3% |
| 2 | 66 | 27% | 4% |
| 3 | 66 | 24% | 4% |
| 4 | 67 | 22% | 4% |
| 5 | 66 | 39% | 5% |
| 6 | 66 | 33% | 5% |
| 7 | 67 | 48% | 6% |
| 8 | 66 | 64% | 9% |
| 9 | 66 | 68% | 12% |
| 10 | 67 | 84% | 27% |

Return groups: 4 (together 4% of the backtest years' marks; the limit is 5%).

## Against the baselines (same number of patterns studied)

Predicting 2026:
| baseline | patterns | baseline covers | instructor covers |
|---|---|---|---|
| last year only | 459 | 67% | 68% |
| kit default score | 265 | 53% | 53% |
| random x100 (mean) | 265 | 31% | 53% |

Patterns - trust: the instructor beat every baseline in every backtest year.

## Skill families against the baselines (same number of families studied)

Predicting 2026:
| baseline | families | baseline covers | instructor covers |
|---|---|---|---|
| last year only | 112 | 98% | 98% |
| kit default score | 47 | 73% | 73% |
| random x100 (mean) | 47 | 40% | 73% |

Families - trust NOT claimed: at least one baseline matched or beat the instructor in a backtest year.

## How often a pattern came back, by how many earlier years it was asked in

| predicting | level | asked in | came back |
|---|---|---|---|
| 2026 | pattern | 1 of 2 years | 125/422 = 30% |
| 2026 | pattern | 2 of 2 years | 162/241 = 67% |
| 2026 | family | 1 of 2 years | 7/16 = 44% |
| 2026 | family | 2 of 2 years | 98/101 = 97% |

## Asked last year, or not

| predicting | asked in | incl. last year | not last year |
|---|---|---|---|
| 2026 | 1 yrs | 72/218 = 33% | 53/204 = 26% |
| 2026 | 2 yrs | 162/241 = 67% | - |

## The sample paper as a signal

| predicting | sample-paper patterns never on a board paper | asked that year | sample-paper patterns seen before | asked that year |
|---|---|---|---|---|
| 2026 | 0 | - | 0 | - |

## What each older year adds (share of the target's marks already seen)

| predicting | earlier years used | patterns seen | families seen |
|---|---|---|---|
| 2026 | 2025 | 67% | 98% |
| 2026 | 2024+2025 | 78% | 99% |

## Study efficiency: the top share of patterns, ranked on earlier years only

| predicting | top share | patterns | marks covered |
|---|---|---|---|
| 2026 | 20% | 133 | 39% |
| 2026 | 40% | 265 | 53% |
| 2026 | 60% | 398 | 64% |
| 2026 | 80% | 530 | 71% |
| 2026 | 100% | 663 | 78% |
