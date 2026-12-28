# Winter mixed-layer deepening at Ocean Weather Station M

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25701351.svg)](https://doi.org/10.5281/zenodo.25701351)

An independent single-column modelling study of winter mixed-layer deepening at Ocean Weather Station M in the Norwegian Sea, using the General Ocean Turbulence Model (GOTM). The study compares four turbulence closures against observations, with verification, validation and error estimation. It applies established single-column modelling methods to a new combination of site, closures and experimental factors.

**Methodology and sources:** This study was inspired by Reffray et al. (2015), who tested several turbulence closures on different vertical grids and time steps in a one-dimensional ocean model at Station Papa. Their work motivated the central question of this study: how strongly these choices affect winter mixing at Station M in the Norwegian Sea. Following their approach, this study combines every closure with every vertical grid and tests the closures against the entrainment law of Kato and Phillips (1969). I added the KPP closure and varied the surface heat flux in the main experiment, with levels based on the ERA5 errors reported by Renfrew et al. (2021). The study also builds on the closure comparisons of Burchard and Bolding (2001) and Li et al. (2019), the grid-error procedure of Celik et al. (2008), and the variance approach of Yip et al. (2011). 
I compiled and configured the model, ran all the simulations and personally checked the results against observations and reference cases.

**Status:** complete (version 1.0.4). Steps 1 to 3 were completed on 20 November 2026, Steps 4 and 5 on 26 November 2026, Step 6 on 29 November 2026, Step 7 on 5 December 2026, Steps 8 and 9 on 24 December 2026, and Step 10 on 26 December 2026.

**Report:** [Winter mixed-layer deepening at Ocean Weather Station M](report/GOTM_Station_M_Report.pdf) (PDF, 8 pages)

## Main findings

- **Deepening season:** all four closures reproduce the observed deepening from September to February 2002/03 with a bias of 9 to 17 m and an RMSE of 40 to 43 m.
- **Spring:** the k-ε reference run restratifies about six weeks later than observed. Under continued surface cooling, a single column lacks the lateral processes that probably cause the observed shoaling.
- **Source of the spread:** in 36 runs, the largest contribution depends on the assumed error of the surface heat flux. With ±15 W m⁻², the heat flux explains 61% of the spread in the February to March median depth, the closure 25% and the vertical grid 6%. With ±5 W m⁻², the closure explains 56%.

![Shares of the spread between the runs, and robustness tests](figures/figure3_variance_shares.png)

## Scientific question

How well does a one-dimensional ocean turbulence model reproduce winter mixed-layer deepening at Station M, and how much of the spread between model runs comes from the turbulence closure, the vertical grid and the surface heat flux?

## Motivation

Winter mixing in the Nordic Seas links air-sea heat loss to the formation of dense water, which feeds the deep circulation of the North Atlantic. Weather and climate models represent this vertical mixing through parameterisations, and different closures can give different mixed-layer depths under the same surface forcing. Station M offers a long observational record at a single location, which makes it a suitable site for testing these closures against measurements.

## Related work

- **Closure comparisons in single-column models.** Burchard and Bolding (2001) compared four second-moment closures for the oceanic mixed layer. Fernandez et al. (2006) tested the k-ε closure and KPP in a one-dimensional GOTM configuration in the Mediterranean Sea. Li et al. (2019) compared eleven mixing schemes in a common single-column framework, and Li et al. (2021) integrated CVMix into GOTM to enable systematic comparison of mixing schemes, the capability used in this study.
- **Ocean Weather Station Papa as a test site.** Papa is a standard GOTM test case and has been used in many model studies, for example by Acreman and Jeffery (2007) to validate and tune one-dimensional mixed-layer models. Step 3 reproduces the GOTM Papa case as a verification step.
- **One-dimensional models against North Atlantic observations.** Damerell et al. (2020) compared five mixed-layer models forced by ERA-Interim with a year of glider observations in the northeast Atlantic. All five produced winter mixed layers that were too deep, which the authors partly attributed to the absence of submesoscale restratification in one-dimensional models.
- **One-dimensional models in the Nordic Seas.** Johannessen and Gade (1984) simulated the deepening of the mixed layer at Station M during March 1967, and Karaca and Müller (1989) included the station among six weather ships simulated with a bulk mixed-layer model. Moore et al. (2015) and Brakstad et al. (2019) used one-dimensional models to study convection in the Greenland and Iceland Seas, and Mork et al. (2024) applied one in the Norwegian Basin. Each of these studies relied on a single mixing scheme.
- **The mixed layer at Station M.** Nilsen and Falck (2006) analysed the Station M record and found mixed-layer depths of about 20 m in summer and about 300 m in winter.

A structured literature search on 25 December 2026 returned 616 records from OpenAlex and Google Scholar, and 14 studies were kept as the closest to this one. The protocol is in [`docs/step10_literature_protocol.md`](docs/step10_literature_protocol.md) and the comparison in [`docs/step10_comparison_table.md`](docs/step10_comparison_table.md). To my knowledge, no published study has combined observations from Ocean Weather Station M with an intercomparison of these four closures, a formal grid convergence assessment and a variance-based attribution of the spread between runs.

## Study design

| Item | Choice |
|---|---|
| Site | Ocean Weather Station M, 66°N, 2°E, Norwegian Sea |
| Model | GOTM v6.0.8, built with CVMix |
| Turbulence closures | k-ε, k-ω, Mellor-Yamada 2.5, KPP |
| Surface forcing | ERA5 hourly heat and momentum fluxes, prescribed (freshwater flux not included) |
| Observations | OceanSITES Station M temperature and salinity profiles (1948 to 2009) |
| Period | One baseline winter, 12 September 2002 to 31 May 2003, chosen from the observations |
| Model set-up | 1,000 m water column, 250 layers of 4 m, 1 h time step; initial temperature and salinity from the observed profile of 12 September 2002; salinity relaxation switched off |
| Mixed-layer depth criterion | Density increase of 0.03 kg m⁻³ from the 10 m value |
| Experiment matrix (Step 9) | 4 closures × 3 vertical grids (20, 8 and 4 m) × 3 heat-forcing levels (ERA5 unchanged, +15 and −15 W m⁻²) = 36 runs |
| Density | TEOS-10 (`gsw` package), applied identically to model output and observations |

## Methodology and sources

The methodology combines established practice in single-column ocean modelling with the verification procedures of computational fluid dynamics. Each component is adopted from the published literature, as summarised below.

| Component | Method adopted | Source |
|---|---|---|
| Numerical model | GOTM single-column model with its library of second-order turbulence closures | Umlauf and Burchard (2005) |
| K-profile closure | KPP, implemented through CVMix | Large et al. (1994); Li et al. (2021) |
| Closure intercomparison | Closures compared under identical forcing, grid and initial conditions | Burchard and Bolding (2001); Li et al. (2019) |
| Model verification | Reproduction of the GOTM reference case at Ocean Weather Station Papa | GOTM test cases; Acreman and Jeffery (2007) |
| Closure verification (Step 8) | Stress-driven entrainment benchmark against the empirical deepening law, with the mixed-layer depth taken at the maximum buoyancy frequency | Kato and Phillips (1969); Price (1979); Van Roekel et al. (2018) |
| Surface forcing | Hourly ERA5 heat and momentum fluxes, prescribed directly | Hersbach et al. (2020) |
| Validation data | Station M temperature and salinity profiles | Nilsen and Falck (2006) |
| Mixed-layer depth | Density threshold of 0.03 kg m⁻³ relative to the 10 m value, with TEOS-10 potential density | de Boyer Montégut et al. (2004); IOC, SCOR and IAPSO (2010) |
| Grid convergence and error estimation (Step 7) | Systematic grid refinement, Richardson extrapolation and the grid convergence index | Celik et al. (2008) |
| Heat-forcing levels (Step 9) | Constant offsets of ±15 W m⁻², sized from published ERA5 heat-flux errors against ship and buoy measurements in the Iceland and Greenland Seas | Renfrew et al. (2021) |
| Attribution of the spread between runs (Step 10) | Three-way analysis of variance across closure, vertical resolution and forcing, with a subsampling test for unequal numbers of levels | Yip et al. (2011); Bosshard et al. (2013) |

## Plan and progress

Study design and background preparation from July 2026; modelling and analysis from November 2026.

1. Set up this repository (done, 20 November 2026)
2. Build GOTM v6.0.8 with CVMix (done, 20 November 2026)
3. Run the GOTM test cases and compare the four closures at Ocean Weather Station Papa (done, 20 November 2026)
4. Download the Station M observations (done, 26 November 2026)
5. Calculate the observed winter mixed-layer depth and choose the baseline winter (done, 26 November 2026)
6. Run GOTM at Station M with ERA5 forcing (Figure 1: model against observations) (done, 29 November 2026)
7. Grid convergence test (Figure 2) (done, 5 December 2026)
8. Verify the k-ω, Mellor-Yamada 2.5 and KPP configurations (done, 24 December 2026)
9. Run the experiments: four closures, three vertical resolutions and three heat-forcing levels (done, 24 December 2026)
10. Attribute the spread between runs with an analysis of variance (Figure 3), complete the literature search and write the report (done, 26 December 2026)

## Results

### Step 3: four closures at Ocean Weather Station Papa (1961 to 1962)
- All four closures ran successfully under identical forcing. The mixed-layer depth uses the 0.03 kg m⁻³ criterion with the potential density calculated by GOTM.
- k-ε and KPP agree closely for most of the year: about 80 m in late winter and 10 to 25 m in summer.
- Mellor-Yamada 2.5 is noisier and shallower in winter (mostly 40 to 60 m).
- k-ω stays near 10 m from June to October. Step 8 traces this to the Galperin length-scale limit.

![Mixed-layer depth for four closures at Station Papa](figures/my_papa_closures.png)

### Step 5: observed winter mixed layer at Station M
- **Data:** OceanSITES Station M CTD record, 1948 to 2009, using only measurements where both temperature and salinity are flagged as good (105,018 of 114,951 records).
- **Method:** TEOS-10 potential density (gsw); the mixed-layer depth is where density first exceeds its 10 m value by 0.03 kg m⁻³, interpolated between sampling levels.
- **Baseline winter:** September 2002 to May 2003, chosen for its vertical resolution (10 sampling levels in the top 500 m) and regular sampling (no gap longer than 22 days between usable profiles).
- **Result:** the typical mixed layer deepens from about 20 m in September to about 240 to 270 m in mid-February. It shoals abruptly to about 80 m at the end of February, deepens again to about 150 m in March, and restratifies to 10 to 20 m by late May. The deepest single profile reached 345 m on 14 February 2003. This range is consistent with the seasonal cycle reported for the station by Nilsen and Falck (2006).
- This winter is the baseline for all model runs from Step 6 onwards.

![Observed mixed-layer depth at Station M](figures/observed_mld_winters.png)

### Step 6: first Station M run with the k-ε closure
- **Set-up:** k-ε closure (dissipation equation for the length scale, Cheng stability functions), run from 12 September 2002 12:00 to 31 May 2003 12:00. ERA5 hourly non-solar heat flux, net shortwave radiation and wind stress are prescribed directly; the surface albedo is set to zero because ERA5 shortwave is already net. The initial profile is the observed profile of 12 September 2002, with temperature converted to potential temperature.
- **Method:** the model mixed-layer depth is calculated daily with the same TEOS-10 criterion as the observations. It is compared with the 15-day centred running median of the observed mixed-layer depth, at the times of the observed profiles (model interpolated in time).
- **Result (model minus observations):**

| Period | Profiles | Bias | RMSE |
|---|---|---|---|
| Whole run | 143 | +67 m | 116 m |
| 12 September to 28 February | 93 | +11 m | 42 m |
| 1 March to 31 May | 50 | +170 m | 188 m |

- **Autumn and winter:** the deepening from about 20 m in September to more than 250 m in February is reproduced well.
- **Spring:** the model mixed layer stays deep too long. The observed running median remains shallower than 100 m from 3 April, and the modelled mixed layer from 18 May, about six weeks later. The model reaches its deepest value, 285 m, on 14 April 2003, while the observed mixed layer is already restratifying.
- **Interpretation:** the ERA5 surface heat flux still cools the ocean in March (net −90 W m⁻²) and April (−33 W m⁻²), and turns to warming only in May (+60 W m⁻²). Under continued surface cooling a single-column model cannot restratify. The earlier observed restratification therefore points to processes the model does not contain, such as lateral advection of lighter water, eddy-driven restratification and possibly freshwater input. This interpretation is consistent with Damerell et al. (2020), who partly attributed excessively deep winter mixed layers in five one-dimensional models to missing submesoscale restratification.

![Model and observed mixed-layer depth at Station M, winter 2002 to 2003](figures/figure1_station_m_keps.png)

### Step 7: grid and time-step convergence
- **Set-up:** the Step 6 k-ε run was repeated with 50, 125, 250 and 500 layers (20, 8, 4 and 2 m over 1,000 m) and, on the 4 m grid, with the time step halved from 3,600 s to 1,800 s, changing nothing else. The 20 m grid matches the layer spacing of a global ocean model at the depth of the winter mixed layer. The rerun of the 4 m reference reproduced the Step 6 mixed-layer depth exactly on all 262 days.
- **Method:** the mixed-layer depth of each run is calculated with the Step 6 criterion. For each run the script records the February to March median, the deepest value and the first days on which the mixed layer passes 100 m and 200 m. The discretisation error is estimated from the 8, 4 and 2 m grids by Richardson extrapolation and the grid convergence index (Celik et al., 2008). The acceptance criterion was set before running: the 4 m grid and the 3,600 s time step are kept if, against the 2 m grid and the 1,800 s run, both depths change by less than 5 per cent and both dates by no more than 3 days.
- **Result:**

| Run | February to March median | Deepest value | Passes 100 m | Passes 200 m |
|---|---|---|---|---|
| 20 m, 3,600 s | 263.2 m | 287.0 m | 29 Nov 2002 | 11 Jan 2003 |
| 8 m, 3,600 s | 263.5 m | 286.2 m | 28 Nov 2002 | 11 Jan 2003 |
| 4 m, 3,600 s (reference) | 262.2 m | 285.3 m | 28 Nov 2002 | 11 Jan 2003 |
| 2 m, 3,600 s | 262.0 m | 285.0 m | 29 Nov 2002 | 11 Jan 2003 |
| 4 m, 1,800 s | 262.2 m | 285.1 m | 28 Nov 2002 | 11 Jan 2003 |

- **Error estimation:** convergence is monotone for both measures. The grid convergence index is 0.01 per cent for the February to March median and 0.06 per cent for the deepest value (extrapolated values 262.0 m and 284.8 m), negligible against the 42 m autumn and winter RMSE of Step 6.
- **Acceptance criterion:** all eight checks pass. Against the 2 m grid, the 4 m grid changes the two depths by 0.05 and 0.10 per cent and the two dates by at most one day; halving the time step changes them by at most 0.04 per cent and zero days.
- **Resolution sensitivity:** the 20 m grid stays within 0.5 per cent of the 2 m grid for the February to March median and 0.7 per cent for the deepest value. It differs mainly in October and early November, by up to about 15 m, when the mixed layer of 30 to 70 m spans only two or three layers. Two brief spring restratification events (about 20 to 22 April and around 13 May) occur in every run, before the lasting restratification of mid-May.
- **Decision:** Steps 8 and 9 use 4 m layers and a 3,600 s time step as the reference resolution. The Step 9 experiment matrix uses grids of 20, 8 and 4 m. Grid convergence was verified for k-ε; if any closure's February to March median or deepest value differs by more than 5 per cent between the 8 m and 4 m grids in Step 9, that closure is rerun at 2 m.

![Grid and time-step convergence of the Station M k-ε run](figures/figure2_grid_convergence.png)

### Step 8: verification of the closure configurations
- **Purpose:** each closure must behave correctly in simpler cases before its Station M results are compared in Step 9. Three tests were used: an idealised entrainment benchmark, Ocean Weather Station Papa, and the Station M winter.
- **Set-up:** all runs use the Station M turbulence settings, and only the closure settings change. The k-ε configuration of Step 6 is the reference; its rerun reproduced the Step 7 mixed-layer depths exactly.

**Test 1: entrainment benchmark.** A constant wind stress (friction velocity 0.01 m s⁻¹) deepens a mixed layer into linearly stratified water (N² = 10⁻⁴ s⁻²) for 24 hours. A run passes if its final depth lies within 10 per cent of the empirical law of Kato and Phillips (1969), 30.9 m, and the maximum N² exceeds its initial value (ratio r above 1). The 10 per cent tolerance was set first. The condition on r was added after preliminary tests, because a run without any density interface could meet the depth tolerance by chance.

| Configuration | Depth at 24 h | Error | Ratio r | Verdict |
|---|---|---|---|---|
| k-ε | 30.5 m | −1.2% | 2.86 | pass |
| KPP | 29.5 m | −4.4% | 7.16 | pass |
| k-ω, Galperin limit on (0.53) | 30.0 m | −2.8% | 3.25 | pass |
| k-ω, Galperin limit off | 30.0 m | −2.8% | 2.86 | pass |
| Mellor-Yamada 2.5, original floors | 30.0 m | −2.8% | 0.00 | fail |
| Mellor-Yamada 2.5, `eps_min` 10⁻⁸ | 30.5 m | −1.2% | 3.48 | pass |
| Mellor-Yamada 2.5, `eps_min` 10⁻⁹ | 30.5 m | −1.2% | 2.66 | pass |

![Entrainment benchmark for each closure configuration](figures/step8_benchmark_entrainment.png)

**Test 2: Ocean Weather Station Papa.** The modelled sea surface temperature (SST) is compared with the observed SST of the GOTM Papa case (observed August 1961 mean: 13.8 °C).

| Configuration | SST RMSE | August SST | Median mixed layer, June to September | Median mixed layer, February to March |
|---|---|---|---|---|
| k-ε | 0.68 °C | 14.1 °C | 18.0 m | 57.6 m |
| KPP | 1.01 °C | 12.4 °C | 24.2 m | 77.3 m |
| k-ω, Galperin limit 0.53 | 8.40 °C | 32.3 °C | 10.2 m | 36.8 m |
| k-ω, Galperin limit 0.27 | 2.88 °C | 19.6 °C | 10.6 m | 47.4 m |
| k-ω, Galperin limit off | 1.23 °C | 12.4 °C | 12.2 m | 52.5 m |
| Mellor-Yamada 2.5, original floors | 4.24 °C | 6.0 °C | 28.7 m | 37.8 m |
| Mellor-Yamada 2.5, `eps_min` 10⁻⁸ | 6.06 °C | 25.9 °C | 10.2 m | 51.1 m |
| Mellor-Yamada 2.5, `eps_min` 10⁻⁹ | 1.64 °C | 16.4 °C | 11.0 m | 48.8 m |

![Sea surface temperature at Station Papa for each closure configuration](figures/step8_papa_closures.png)

**Test 3: Station M, winter 2002 to 2003.** Bias and RMSE are calculated as in Step 6 (12 September to 28 February, 93 profiles). No pass criterion was set for this test, so it shows consistency between the closures.

| Configuration | Bias | RMSE | February to March median | Deepest value |
|---|---|---|---|---|
| k-ε | +11.4 m | 41.6 m | 262.2 m | 285.3 m |
| KPP | +17.2 m | 43.1 m | 267.2 m | 300.4 m |
| KPP, background mixing off | +27.2 m | 46.4 m | 273.8 m | 312.3 m |
| k-ω, Galperin limit on (0.53) | +5.2 m | 41.7 m | 255.5 m | 280.4 m |
| k-ω, Galperin limit off | +9.0 m | 40.2 m | 256.7 m | 281.7 m |
| Mellor-Yamada 2.5, original floors | +354.7 m | 439.5 m | mixed to the bottom | 977.6 m |
| Mellor-Yamada 2.5, `eps_min` 10⁻⁹ | +16.9 m | 41.6 m | 268.3 m | 299.9 m |

![Mixed-layer depth at Station M for each closure configuration](figures/step8_station_m_closures.png)

**Findings**
- **k-ω:** the length-scale limit of Galperin et al. (1988) traps summer heat at the surface at Papa. Switching it off reduces the SST RMSE from 8.40 to 1.23 °C.
- **Mellor-Yamada 2.5:** GOTM sets a lower bound on the length scale from the floors of turbulent kinetic energy and dissipation. With the original floors (`k_min` 10⁻⁶, `eps_min` 10⁻¹²) this bound is 146 m, which causes strong false mixing in quiet water. Raising `eps_min` to 10⁻⁹ removes the problem. This value was found by trial, and the closure is sensitive to it: 10⁻⁸ passes the benchmark and fails to reproduce the SST at Papa.
- **KPP background mixing:** switching it off deepens the February to March median by 2.5 per cent and the deepest value by 4.0 per cent, above the 1 per cent threshold set before the run. KPP keeps its standard background mixing, and this effect counts as part of the closure factor in Steps 9 and 10.
- **Decision:** four configurations enter Step 9: k-ε unchanged; KPP with background and shear mixing on and interior convection off; k-ω with the Galperin limit off; and Mellor-Yamada 2.5 with `eps_min` 10⁻⁹. Their February to March medians at Station M lie within 12 m of each other.

### Step 9: the 36-run experiment matrix
- **Purpose:** to measure how the winter mixed layer responds to the closure, the vertical grid and the surface heat flux when each is varied systematically and everything else is held fixed.
- **Design:** the four closures of Step 8 are run on grids of 20, 8 and 4 m with three heat-forcing levels: weak (+15 W m⁻², less cooling), ref (ERA5 unchanged) and strong (−15 W m⁻², more cooling). The levels, metrics and rules were recorded in [`docs/step9_design.md`](docs/step9_design.md) before the first run. A dated addendum, written before any 2 m run, adds the acceptance limit for the 2 m test.
- **Size of the forcing change:** Renfrew et al. (2021) report ERA5 biases in sensible plus latent heat flux of −14.5 W m⁻² against ship measurements over water and +5.2 W m⁻² against a buoy (sums calculated here; positive is heat leaving the ocean). An offset of 15 W m⁻² covers both. It equals 8.7 per cent of the mean net heat loss at Station M from 12 September to 28 February (172 W m⁻²). The authors link the larger ship bias to nearby sea ice, so 15 W m⁻² is an upper estimate for ice-free Station M.
- **Checks:** all 36 runs finished normally and received the planned heat flux. The four 4 m reference runs reproduce the Step 8 mixed-layer depths exactly.

**February to March median mixed-layer depth (m)**

| Closure | Grid | weak | ref | strong |
|---|---|---|---|---|
| k-ε | 20 m | 247.0 | 263.2 | 280.8 |
| k-ε | 8 m | 247.4 | 263.5 | 279.1 |
| k-ε | 4 m | 246.4 | 262.2 | 277.3 |
| KPP | 20 m | 283.1 | 299.2 | 301.3 |
| KPP | 8 m | 263.6 | 279.4 | 294.8 |
| KPP | 4 m | 250.8 | 267.2 | 283.0 |
| k-ω | 20 m | 243.3 | 260.9 | 277.5 |
| k-ω | 8 m | 242.1 | 257.9 | 273.5 |
| k-ω | 4 m | 241.2 | 256.7 | 271.8 |
| Mellor-Yamada 2.5 | 20 m | 256.2 | 273.4 | 288.4 |
| Mellor-Yamada 2.5 | 8 m | 250.9 | 269.3 | 286.1 |
| Mellor-Yamada 2.5 | 4 m | 249.9 | 268.3 | 284.9 |

All five metrics of every run are in [`results/step9_matrix_metrics.csv`](results/step9_matrix_metrics.csv).

![February to March median and deepest mixed layer of the 36 runs](figures/step9_matrix.png)

**Findings**
- **Heat forcing:** stronger cooling deepens the median in all 12 combinations of closure and grid, by 15 to 19 m for each 15 W m⁻² in every case except one (KPP on the 20 m grid, from ref to strong). The densest water formed in the mixed layer becomes denser by about 0.03 kg m⁻³ for each step on average.
- **Vertical grid:** k-ε, k-ω and Mellor-Yamada 2.5 change little with the grid: their medians on the 20 m and 4 m grids differ by at most 6.3 m. KPP is grid-sensitive: with ERA5 forcing its median is 299.2 m on the 20 m grid and 267.2 m on the 4 m grid. Van Roekel et al. (2018) describe the same deepening of KPP on coarse grids.
- **KPP at 2 m:** KPP was the only closure to differ by more than 5 per cent between the 8 m and 4 m grids (largest difference 6.85 per cent), so it was rerun at 2 m. The 4 m and 2 m grids differ by at most 1.78 per cent, within the 5 per cent limit fixed before the rerun, and the 4 m grid is accepted for KPP.
- **KPP on the 20 m grid:** the mixed layer deepens in steps of about one layer, a staircase behaviour that Van Roekel et al. (2018) also report for coarse grids. The ref and strong runs wait on the same step near 300 m for several weeks, so their medians differ by only 2.1 m. The mean differs by 10.6 m, against 15 to 16 m on the finer grids.
- **Mean effects:** averaged over the other two factors, the median spans 31 m across the forcing levels, 22 m across the closures and 10 m across the grids. For the deepest value the spans are 41, 42 and 15 m. Step 10 turns these effects and their interactions into shares of the variance.

![KPP on four grids and at three forcing levels](figures/step9_kpp_grid_check.png)

### Step 10: attribution of the spread between the 36 runs
- **Purpose:** to divide the spread between the 36 runs of Step 9 into shares for the closure, the vertical grid, the surface heat flux and their interactions.
- **Method:** a three-way analysis of variance after Yip et al. (2011). Each share is the sum of squares of a term divided by the total. The runs are deterministic and unreplicated, so no significance tests are made. The terms, metrics, robustness tests and the rule for the conclusion were fixed in [`docs/step10_design.md`](docs/step10_design.md) before any share was calculated. The mean effects of Step 9 were already known.
- **Result (share of the spread, per cent):**

| Metric | Heat flux | Closure | Grid | Closure × grid | Other interactions |
|---|---|---|---|---|---|
| February to March median | 60.9 | 25.2 | 5.7 | 6.8 | 1.4 |
| Deepest value | 41.0 | 39.1 | 5.7 | 13.9 | 0.3 |
| Days to pass 100 m | 27.9 | 57.2 | 1.3 | 8.5 | 5.1 |
| Days to pass 200 m | 50.9 | 20.8 | 6.6 | 19.9 | 1.8 |
| Densest water | 83.8 | 13.8 | 0.3 | 1.4 | 0.6 |

Figure 3, at the top of this page, shows these shares and the robustness tests.

**Findings**
- **Median depth:** the heat flux contributes most, followed by the closure and the grid.
- **Deepest value:** the heat flux (41.0%) and the closure (39.1%) are practically equal and are treated as a tie.
- **Role of KPP:** the interaction between closure and grid comes mainly from KPP, which deepens strongly on the 20 m grid. Li et al. (2021) also found KPP far more sensitive to the vertical grid than k-ε at Station Papa.
- **Robustness:** the order of heat flux, closure and grid stays the same with equal numbers of levels (T1), without the 20 m grid (T2) and without KPP (T3). It changes when the heat-flux range is reduced to ±5 W m⁻² (T4): the closure then explains 55.5% of the spread in the median and 63.2% in the deepest value. Under the rule of the design note, the ranking is not robust.
- **Equal shares:** the heat flux and the closure contribute equally near ±9.9 W m⁻² for the median and ±14.7 W m⁻² for the deepest value. These two values were calculated after the robustness tests and are not part of the design note. T4 and these values interpolate linearly between existing runs.

## Known limitations

- A single-column model has no lateral advection, so heat and salt carried by currents are missing. In Step 6 this shows most clearly in spring, when the model restratifies about six weeks later than observed (last day deeper than 100 m).
- The surface forcing comes from a reanalysis and carries its own uncertainty. Step 9 varies only the heat flux; errors in wind stress and shortwave radiation are not tested.
- The heat-forcing range of Step 9 is based on measurements from nearby seas and is an upper estimate for Station M. The size of each factor's effect depends on the range chosen for it.
- The freshwater flux (precipitation minus evaporation) is not included.
- GOTM uses the UNESCO equation of state internally; TEOS-10 is used only to calculate the mixed-layer depth.
- Results at one site and for one winter may not hold elsewhere.
- Grid and time-step convergence (Step 7) was verified for the k-ε closure. The vertical grids of the other closures were checked in Step 9 (KPP also at 2 m); their time step was not tested separately.
- The February to March median measures the response of the model and is not a validated depth. The observed mixed layer already shoals at the end of February 2003, so the 25 observed profiles of February and March have a median of 202 m, against 261 m for the k-ε reference run at the same times. From 1 to 21 February the same run is 1 m deeper than the observed running median on average (RMSE 15 m).
- In all 36 runs of Step 9 the deepest mixed layer and the densest water occur in April or May, when the model restratifies later than observed. These two metrics also describe the model only.
- Five profiles of the baseline winter are mixed down to their deepest sampling level (200 m) and give no mixed-layer depth. They are left out, so the observed winter depths are slightly underestimated.
- KPP on the 20 m grid is not grid-converged. It stays in the experiment matrix, so it contributes to the measured effect of the grid and to its interaction with the closure.
- The Mellor-Yamada 2.5 dissipation floor was chosen by trial (Step 8), so its results depend on this setting.
- The KPP interior convection scheme is switched off because of a defect in GOTM v6.0.8.
- Light absorption follows Jerlov water type I, the clearest ocean water, which may affect the spring warming.
- The variance shares describe these four closures, three grids and three heat-flux levels. They measure the spread between runs and give no information about the error against observations.
- The literature search was screened by one person with the help of an AI assistant. Of the full-text candidates, 78 were counted without being read in full, so relevant studies may have been missed.

## Repository structure

```
README.md                    this file
SETUP.md                     build instructions, folders and data
LICENSE                      MIT licence
CITATION.cff                 how to cite this study
report/
  GOTM_Station_M_Report.pdf  final report
figures/
  my_papa_closures.png       Step 3: four closures at Station Papa
  observed_mld_winters.png   Step 5: observed mixed layer in four winters
  figure1_station_m_keps.png    Step 6: Figure 1, model against observations
  figure2_grid_convergence.png  Step 7: Figure 2, grid and time-step convergence
  step8_benchmark_entrainment.png  Step 8: entrainment benchmark
  step8_papa_closures.png    Step 8: SST at Station Papa
  step8_station_m_closures.png  Step 8: mixed-layer depth at Station M
  step9_matrix.png           Step 9: median and deepest value of the 36 runs
  step9_kpp_grid_check.png   Step 9: KPP on four grids and at three forcing levels
  figure3_variance_shares.png   Step 10: Figure 3, shares of the spread and robustness tests
config/
  gotm.yaml                  GOTM configuration for the Station M k-ε run
docs/
  step9_design.md            Step 9 design note: factors, metrics and rules, written before the runs
  step10_design.md           Step 10 design note: terms, robustness tests and rule, written before the shares
  step10_literature_protocol.md  search strings, screening rules and dated changes
  step10_comparison_table.md the 14 closest studies
scripts/
  inspect_station_m.py       summarises the Station M files (records, profiles, depths, quality flags)
  winter_coverage.py         counts usable profiles in each winter to choose the baseline winter
  observed_mld.py            observed mixed-layer depth and the winter comparison figure
  era5_download.py           downloads ERA5 hourly fluxes at 66°N, 2°E, one month at a time
  unpack_era5.py             unpacks the ERA5 zip archives and merges each month into one file
  era5_to_gotm.py            converts ERA5 output into GOTM forcing files
  make_initial_profiles.py   writes the initial temperature and salinity profiles from one observed profile
  set_station_m_config.py    creates the Station M configuration from the GOTM Papa test case
  model_mld.py               daily model mixed-layer depth, same criterion as the observations
  figure_1.py                bias and RMSE, monthly heat fluxes and Figure 1
  set_run_config.py          creates run folders that differ from the reference only in layers and time step
  figure_2.py                convergence metrics, error estimation, acceptance criterion and Figure 2
  make_benchmark_config.py   builds the entrainment benchmark with the Station M turbulence settings
  set_closure_config.py      creates a run folder for one closure, with optional extra settings
  benchmark_mld.py           hourly benchmark mixed-layer depth, validity ratio and empirical depth
  benchmark_check.py         benchmark pass criterion and figure
  papa_closures.py           SST and mixed-layer metrics at Station Papa, and figure
  station_m_closures.py      bias, RMSE and winter metrics of the closures at Station M, and figure
  forcing_levels.py          compares the heat-flux offset with the ERA5 heat loss at Station M
  check_offset.py            checks that the offset changes the heat flux of a run and nothing else
  make_matrix.py             builds and checks the 36 run folders of Step 9
  check_matrix.py            checks the output of the 36 runs (times, layers, missing values, heat flux)
  matrix_metrics.py          winter metrics of every Step 9 run in one table
  matrix_checks.py           physical check and 2 m rule of the design note
  kpp_grid_check.py          KPP at 4 m against 2 m, step-like deepening at 20 m, and figure
  matrix_figure.py           mean effect of each factor and the Step 9 figure
  run_closures.py            Step 3: runs a GOTM case with each of the four closures
  plot_closures.py           Step 3: plots the mixed-layer depth of each closure run
  mld.py                     Step 3: mixed-layer depth from GOTM's own density, used by plot_closures.py
  anova_shares.py            variance shares, with a known-answer test and a second calculation
  robustness.py              robustness tests T1 to T4
  figure_3.py                Figure 3
  report_numbers.py          collects the numbers of the report from the result files
  literature_search.py       runs the OpenAlex searches
  merge_records.py           merges the OpenAlex and Google Scholar records
  filter_records.py          removes clearly unrelated records with a word filter
  restore_records.py         returns records that the word filter removed by mistake
  screen_titles.py           records the title decisions
  check_abstracts.py         records the check of 20 exclusions made from abstracts
results/
  step7_grid_metrics.csv     Step 7 metrics for each run
  step8_benchmark_metrics.csv  Step 8 benchmark results
  step8_papa_metrics.csv     Step 8 metrics at Station Papa
  step8_station_m_metrics.csv  Step 8 metrics at Station M
  step9_matrix_metrics.csv   Step 9 metrics of the 36 runs
  step9_kpp_2m_metrics.csv   Step 9 metrics of the three KPP runs at 2 m
  step10_variance_shares.csv shares of the spread for the five metrics
  step10_robustness.csv      shares in the main analysis and in tests T1 to T4
  step10_report_numbers.csv  numbers used in the report, with their source files
  step10_search_log.csv      searches, dates and numbers of records
  step10_search_counts.csv   numbers of records at each screening stage
  step10_title_decisions.csv, step10_abstract_decisions.csv, step10_no_abstract_decisions.csv,
  step10_fulltext_decisions.csv, step10_counted_only.csv   screening decisions
data/raw/                    observations and forcing (not tracked; see SETUP.md)
```

## How to reproduce

1. Build GOTM and install the Python packages as described in [`SETUP.md`](SETUP.md). To repeat Step 3, run `scripts/run_closures.py` and then `scripts/plot_closures.py` on the `ows_papa` test case.
2. Download the Station M observations into `data/raw/`, then calculate the observed mixed-layer depth with `scripts/observed_mld.py`.
3. Download the ERA5 forcing with `scripts/era5_download.py`. This needs a Copernicus Climate Data Store account and a personal `~/.cdsapirc` file, which must never be committed to a repository.
4. Unpack the ERA5 archives with `scripts/unpack_era5.py` and convert them into GOTM forcing files with `scripts/era5_to_gotm.py`.
5. Write the initial profiles with `scripts/make_initial_profiles.py` and create the configuration with `scripts/set_station_m_config.py`.
6. Run `gotm` in the model folder.
7. Calculate the model mixed-layer depth with `scripts/model_mld.py` and produce Figure 1 with `scripts/figure_1.py`.
8. Create the Step 7 run folders with `scripts/set_run_config.py`, run `gotm` in each, calculate their mixed-layer depth with `scripts/model_mld.py`, and produce Figure 2 with `scripts/figure_2.py`.
9. For Step 8, write full configurations with `gotm --write_yaml <file> --detail full`, build the benchmark with `scripts/make_benchmark_config.py`, create each closure run with `scripts/set_closure_config.py` and run `gotm` in each folder. Then use `scripts/benchmark_mld.py` and `scripts/benchmark_check.py` for the benchmark, `scripts/papa_closures.py` for Station Papa, and `scripts/model_mld.py` and `scripts/station_m_closures.py` for Station M. The benchmark and Papa cases come from the GOTM test cases (`entrainment` and `ows_papa`).
10. For Step 9, build the run folders with `scripts/make_matrix.py`, run `gotm` in each and check the output with `scripts/check_matrix.py`. Apply `scripts/model_mld.py` to every run, then use `scripts/matrix_metrics.py`, `scripts/matrix_checks.py`, `scripts/kpp_grid_check.py` (after the three KPP runs at 2 m) and `scripts/matrix_figure.py`. The usage line at the top of each script lists its inputs.
11. For Step 10, calculate the shares with `scripts/anova_shares.py`, run `scripts/robustness.py`, draw Figure 3 with `scripts/figure_3.py` and collect the numbers of the report with `scripts/report_numbers.py`. The first three need only the published file `results/step9_matrix_metrics.csv`. The literature search starts with `scripts/literature_search.py`; its results change as the databases grow, so the decisions are stored in `results/`.

Raw data files are not stored in this repository. They are downloaded from their original providers.

## Use of AI assistance

Claude (Anthropic) was used to assist with brainstorming, literature review support, drafting documentation, and code generation. I verified all outputs, including citations, claims, and code, and take full responsibility for the integrity and accuracy of the work.

## Licence and citation

This repository is open source under the [MIT licence](LICENSE), which covers my scripts, documents, figures and report. The licence does not cover material from other providers: the Station M observations and the ERA5 data keep the terms given below, and `config/gotm.yaml` is adapted from the `ows_papa` test case of the GOTM project.

To cite this study, please use the details in [`CITATION.cff`](CITATION.cff), or the button "Cite this repository" on GitHub. The study is archived on Zenodo: https://doi.org/10.5281/zenodo.25701351

## Data and software

- GOTM: https://gotm.net and https://github.com/gotm-model/code
- Station M observations: OceanSITES, file `OS_STATION-M-1_194810_D_CTD.nc`, https://www.ncei.noaa.gov/data/oceans/ndbc/oceansites/DATA/STATION-M/ (institution: Bjerknes Centre for Climate Research; principal investigator: Svein Østerhus). These data were collected and made freely available by the OceanSITES project and the national programs that contribute to it.
- ERA5: Copernicus Climate Change Service (2023). ERA5 hourly data on single levels from 1940 to present. Copernicus Climate Change Service (C3S) Climate Data Store (CDS). https://doi.org/10.24381/cds.adbb2d47 (accessed November 2026). Described by Hersbach, H. et al. (2020). The ERA5 global reanalysis. *Quarterly Journal of the Royal Meteorological Society*, 146, 1999–2049.
- The results contain modified Copernicus Climate Change Service information 2026. Neither the European Commission nor ECMWF is responsible for any use that may be made of the Copernicus information or data it contains.
- TEOS-10: IOC, SCOR and IAPSO (2010). *The international thermodynamic equation of seawater 2010*. https://www.teos-10.org

## References

- Acreman, D. M. and Jeffery, C. D. (2007). The use of Argo for validation and tuning of mixed layer models. *Ocean Modelling*, 19, 53–69. https://doi.org/10.1016/j.ocemod.2007.06.005
- Bosshard, T., Carambia, M., Goergen, K. et al. (2013). Quantifying uncertainty sources in an ensemble of hydrological climate-impact projections. *Water Resources Research*, 49, 1523–1536. https://doi.org/10.1029/2011WR011533
- Brakstad, A., Våge, K., Håvik, L. and Moore, G. W. K. (2019). Water mass transformation in the Greenland Sea during the period 1986–2016. *Journal of Physical Oceanography*, 49, 121–140. https://doi.org/10.1175/JPO-D-17-0273.1
- Burchard, H. and Bolding, K. (2001). Comparative analysis of four second-moment turbulence closure models for the oceanic mixed layer. *Journal of Physical Oceanography*, 31, 1943–1968. https://doi.org/10.1175/1520-0485(2001)031%3C1943:CAOFSM%3E2.0.CO;2
- Celik, I. B., Ghia, U., Roache, P. J. and Freitas, C. J. (2008). Procedure for estimation and reporting of uncertainty due to discretization in CFD applications. *Journal of Fluids Engineering*, 130, 078001. https://doi.org/10.1115/1.2960953
- Damerell, G. M., Heywood, K. J., Calvert, D., Grant, A. L. M., Bell, M. J. and Belcher, S. E. (2020). A comparison of five surface mixed layer models with a year of observations in the North Atlantic. *Progress in Oceanography*, 187, 102316. https://doi.org/10.1016/j.pocean.2020.102316
- de Boyer Montégut, C., Madec, G., Fischer, A. S., Lazar, A. and Iudicone, D. (2004). Mixed layer depth over the global ocean: an examination of profile data and a profile-based climatology. *Journal of Geophysical Research*, 109, C12003. https://doi.org/10.1029/2004JC002378
- Fernandez, V., Umlauf, L., Dobricic, S., Burchard, H. and Pinardi, N. (2006). Validation and intercomparison of two vertical-mixing schemes in the Mediterranean Sea. *Ocean Science Discussions*, 3, 1945–1976 (discussion paper).
- Galperin, B., Kantha, L. H., Hassid, S. and Rosati, A. (1988). A quasi-equilibrium turbulent energy model for geophysical flows. *Journal of the Atmospheric Sciences*, 45, 55–62.
- Johannessen, J. A. and Gade, H. G. (1984). A case study of the variations in the upper ocean at Ocean Weather Ship Mike (66°N, 2°E) in the Norwegian Sea. *Geophysica Norvegica*, 32(5), 165–175. https://geofysikk.org/NGF/GeoPub/NGF_GP_Vol32_no5.pdf
- Karaca, M. and Müller, D. (1989). Simulation of sea surface temperatures with the surface heat fluxes from an atmospheric circulation model. *Tellus A*, 41, 32–47. https://doi.org/10.3402/tellusa.v41i1.11819
- Kato, H. and Phillips, O. M. (1969). On the penetration of a turbulent layer into stratified fluid. *Journal of Fluid Mechanics*, 37, 643–655.
- Large, W. G., McWilliams, J. C. and Doney, S. C. (1994). Oceanic vertical mixing: a review and a model with a nonlocal boundary layer parameterization. *Reviews of Geophysics*, 32, 363–403.
- Li, Q., Reichl, B. G., Fox-Kemper, B., Adcroft, A. J., Belcher, S. E., Danabasoglu, G. et al. (2019). Comparing ocean surface boundary vertical mixing schemes including Langmuir turbulence. *Journal of Advances in Modeling Earth Systems*, 11, 3545–3592. https://doi.org/10.1029/2019MS001810
- Li, Q., Bruggeman, J., Burchard, H., Klingbeil, K., Umlauf, L. and Bolding, K. (2021). Integrating CVMix into GOTM (v6.0): a consistent framework for testing, comparing, and applying ocean mixing schemes. *Geoscientific Model Development*, 14, 4261–4282. https://doi.org/10.5194/gmd-14-4261-2021
- Mellor, G. L. and Yamada, T. (1982). Development of a turbulence closure model for geophysical fluid problems. *Reviews of Geophysics and Space Physics*, 20, 851–875.
- Moore, G. W. K., Våge, K., Pickart, R. S. and Renfrew, I. A. (2015). Decreasing intensity of open-ocean convection in the Greenland and Iceland seas. *Nature Climate Change*, 5, 877–882. https://doi.org/10.1038/nclimate2688
- Mork, K. A., Gundersen, K., Børsheim, K. Y. et al. (2024). Primary production and respiration in the Norwegian Sea estimated from biogeochemical Argo floats. *Journal of Geophysical Research: Oceans*, 129, e2023JC020568. https://doi.org/10.1029/2023JC020568
- Nilsen, J. E. Ø. and Falck, E. (2006). Variations of mixed layer properties in the Norwegian Sea for the period 1948–1999. *Progress in Oceanography*, 70, 58–90. https://doi.org/10.1016/j.pocean.2006.03.014
- Price, J. F. (1979). On the scaling of stress-driven entrainment experiments. *Journal of Fluid Mechanics*, 90, 509–529. https://doi.org/10.1017/S0022112079002366
- Reffray, G., Bourdallé-Badie, R. and Calone, C. (2015). Modelling turbulent vertical mixing sensitivity using a 1-D version of NEMO. *Geoscientific Model Development*, 8, 69–86. https://doi.org/10.5194/gmd-8-69-2015
- Renfrew, I. A., Barrell, C., Elvidge, A. D., Brooke, J. K., Duscha, C., King, J. C. et al. (2021). An evaluation of surface meteorology and fluxes over the Iceland and Greenland Seas in ERA5 reanalysis: the impact of sea ice distribution. *Quarterly Journal of the Royal Meteorological Society*, 147, 691–712. https://doi.org/10.1002/qj.3941
- Umlauf, L. and Burchard, H. (2005). Second-order turbulence closure models for geophysical boundary layers. *Continental Shelf Research*, 25, 795–827.
- Umlauf, L., Burchard, H. and Hutter, K. (2003). Extending the k–ω turbulence model towards oceanic applications. *Ocean Modelling*, 5, 195–218.
- Van Roekel, L., Adcroft, A. J., Danabasoglu, G., Griffies, S. M., Kauffman, B., Large, W. et al. (2018). The KPP boundary layer scheme for the ocean: revisiting its formulation and benchmarking one-dimensional simulations relative to LES. *Journal of Advances in Modeling Earth Systems*, 10, 2647–2685. https://doi.org/10.1029/2018MS001336
- Yip, S., Ferro, C. A. T., Stephenson, D. B. and Hawkins, E. (2011). A simple, coherent framework for partitioning uncertainty in climate predictions. *Journal of Climate*, 24, 4634–4643. https://doi.org/10.1175/2011JCLI4085.1

## Author

Baby Chandrika Shanmugam
