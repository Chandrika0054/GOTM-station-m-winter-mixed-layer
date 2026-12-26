# Step 10 design note: attribution of the spread between the 36 runs

Written on 25 December 2026, after the Step 9 mean effects were known and before any share
of the variance was calculated.

## Question
How much of the spread between the 36 runs belongs to the closure, the vertical grid,
the surface heat flux and their interactions?

## Method
- Three-way analysis of variance of the balanced 4 x 3 x 3 design of Step 9.
- Seven terms: closure, grid, forcing, closure x grid, closure x forcing,
  grid x forcing and closure x grid x forcing.
- Share of a term = its sum of squares / total sum of squares, in per cent.
- Follows Yip et al. (2011), doi 10.1175/2011JCLI4085.1. The levels are chosen values
  and are not treated as a random sample of a wider population.
- No significance tests: the runs are deterministic and each combination is run once,
  so the seven terms explain the whole spread and there is no error term.

## Metrics (from step9_matrix_metrics.csv, unchanged)
- Main result: February to March median.
- Also reported: deepest value, days to pass 100 m, days to pass 200 m, densest water.

## Checks of the calculation
- The seven shares add up to 100 per cent for every metric.
- Direct calculation and statsmodels agree within 0.01 percentage points.
- A test table with a known answer returns that answer.

## Robustness tests (median and deepest value)
- T1, equal levels: closure has 4 levels and the other factors 3, which favours closure
  slightly. The shares are averaged over the four possible sets of 3 closures, as in
  the subsampling of Bosshard et al. (2013), doi 10.1029/2011WR011533.
- T2, without the 20 m grid: 24 runs on the 8 m and 4 m grids.
- T3, without KPP: 27 runs.
- T4, smaller forcing range: +5 and -5 W m-2, the size of the buoy bias in Renfrew et
  al. (2021), interpolated linearly between the existing runs. No new GOTM runs.

## Rule for the conclusion
- The ranking of the three main factors is called robust for a metric only if it is the
  same in the main analysis and in T1 to T4. Otherwise the report names each test that
  changes it.
- All 36 runs stay in the main analysis. Every result above is reported.
