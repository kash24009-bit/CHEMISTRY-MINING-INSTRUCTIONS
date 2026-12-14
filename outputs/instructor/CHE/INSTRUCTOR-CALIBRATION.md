# Instructor calibration · Chemistry (043) · vault batch B05 · board years 2024, 2025, 2026 · years closed: none · PREVIEW (not every year is closed)
_TOOL OUTPUT - regenerate with mining_instructor.py analyse; never edit by hand_

Weights chosen (backtested on 2026): frac 0.5, last 0.5, sqp 0, spread 2, fam 1
frac = share of eligible earlier years it was asked in; last = asked the year before; sqp = in that session's sample paper; spread = share of that year's board papers carrying it; fam = its skill family's frac.

## Chance by score group (pooled over the backtest years)

| group | patterns | came back | share of marks it held |
|---|---|---|---|
| 1 | 65 | 23% | 3% |
| 2 | 66 | 24% | 4% |
| 3 | 65 | 25% | 4% |
| 4 | 66 | 18% | 4% |
| 5 | 66 | 38% | 5% |
| 6 | 65 | 32% | 5% |
| 7 | 66 | 41% | 6% |
| 8 | 65 | 65% | 10% |
| 9 | 66 | 67% | 13% |
| 10 | 66 | 82% | 28% |

Return groups: 4 (together 4% of the backtest years' marks; the limit is 5%).

## Against the baselines (same number of patterns studied)

Predicting 2026:
| baseline | patterns | baseline covers | instructor covers |
|---|---|---|---|
| last year only | 437 | 69% | 69% |
| kit default score | 262 | 55% | 55% |
| random x100 (mean) | 262 | 32% | 55% |

Patterns - trust: the instructor beat every baseline in every backtest year.

## Skill families against the baselines (same number of families studied)

Predicting 2026:
| baseline | families | baseline covers | instructor covers |
|---|---|---|---|
| last year only | 112 | 98% | 98% |
| kit default score | 47 | 71% | 71% |
| random x100 (mean) | 47 | 40% | 71% |

Families - trust NOT claimed: at least one baseline matched or beat the instructor in a backtest year.

## How often a pattern came back, by how many earlier years it was asked in

| predicting | level | asked in | came back |
|---|---|---|---|
| 2026 | pattern | 1 of 2 years | 121/431 = 28% |
| 2026 | pattern | 2 of 2 years | 151/225 = 67% |
| 2026 | family | 1 of 2 years | 7/16 = 44% |
| 2026 | family | 2 of 2 years | 97/101 = 96% |

## Asked last year, or not

| predicting | asked in | incl. last year | not last year |
|---|---|---|---|
| 2026 | 1 yrs | 70/212 = 33% | 51/219 = 23% |
| 2026 | 2 yrs | 151/225 = 67% | - |

## The sample paper as a signal

| predicting | sample-paper patterns never on a board paper | asked that year | sample-paper patterns seen before | asked that year |
|---|---|---|---|---|
| 2026 | 0 | - | 0 | - |

## What each older year adds (share of the target's marks already seen)

| predicting | earlier years used | patterns seen | families seen |
|---|---|---|---|
| 2026 | 2025 | 69% | 98% |
| 2026 | 2024+2025 | 80% | 99% |

## Study efficiency: the top share of patterns, ranked on earlier years only

| predicting | top share | patterns | marks covered |
|---|---|---|---|
| 2026 | 20% | 131 | 41% |
| 2026 | 40% | 262 | 55% |
| 2026 | 60% | 394 | 66% |
| 2026 | 80% | 525 | 73% |
| 2026 | 100% | 656 | 80% |
