# Step 9 design note: 36-run experiment matrix, Station M, winter 2002/03

Written on 24 December 2026, before any Step 9 run.

## Factors
- Closure: k-epsilon (unchanged); KPP (background and shear mixing on, interior
  convection off); k-omega (Galperin limit off); Mellor-Yamada 2.5 (eps_min 1.0E-09).
- Vertical grid: 20, 8 and 4 m (50, 125 and 250 layers).
- Heat forcing: weak (+15 W m-2), ref (ERA5 unchanged), strong (-15 W m-2), added to
  the non-solar heat flux at every hour. Positive is into the ocean.
- Everything else is fixed: initial profile, wind stress, shortwave, 3,600 s, dates.

## Basis of the forcing levels
- Renfrew et al. (2021), doi 10.1002/qj.3941, ERA5 minus observations, sensible plus
  latent heat flux (positive is heat leaving the ocean):
  ship over water -11.8 - 2.7 = -14.5 W m-2 (Table 3);
  buoy -1.7 + 6.9 = +5.2 W m-2 (Table 2).
- 15 W m-2 covers the larger of the two. The authors link the ship sensible heat bias
  to nearby sea ice, so 15 W m-2 is an upper estimate for ice-free Station M.
- It is 8.7 per cent of the mean net heat loss from 12 September to 28 February
  (171.8 W m-2) and 12.6 per cent of the whole-run mean (118.7 W m-2).

## Metrics (daily mixed-layer depth from model_mld.py, unchanged)
1. February to March median (main result).
2. Deepest value.
3. First day deeper than 100 m.
4. First day deeper than 200 m.
5. Highest daily potential density at 10 m (densest water formed in the mixed layer).

## Rules
- Reproducibility: the four 4 m ref runs must match the Step 8 tables exactly.
- Physical check: for each closure and grid, the February to March median should deepen
  from weak to ref to strong. An exception is investigated and reported, never removed.
- 2 m rule: if metric 1 or 2 differs by more than 5 per cent between the 8 m and 4 m
  grids at any forcing level, that closure is rerun at 2 m.
- All 36 runs enter the analysis of variance. It is a variance decomposition without
  significance tests, because the runs are deterministic and unreplicated.

## Addendum, 24 December 2026 (after the 36 runs, before any 2 m run)
- The 5 per cent of the 2 m rule is relative to the finer grid, as in Step 7. The rule
  as first written did not say so. The choice does not change which closures are rerun.
- The rule selects KPP. It is rerun at 2 m (500 layers) at all three forcing levels.
- Acceptance: the 4 m grid is adequate for KPP if metrics 1 and 2 differ by at most
  5 per cent between 4 m and 2 m at every forcing level. Otherwise the report states
  that KPP is not grid-converged at 4 m.
- The 2 m runs test convergence only. The analysis of variance keeps the 36 runs.
