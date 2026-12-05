# Winter mixed-layer deepening at Ocean Weather Station M

An independent single-column modelling study of winter mixed-layer deepening at Ocean Weather Station M in the Norwegian Sea, using the General Ocean Turbulence Model (GOTM). The study compares four turbulence closures against observations, with verification, validation and error estimation. It applies established single-column modelling methods to a new combination of site, closures and experimental factors.

**Status:** in progress. Steps 1 to 3 were completed on 20 November 2026, Steps 4 and 5 on 26 November 2026, Step 6 on 29 November 2026, and Step 7 on 5 December 2026. Results are added below as each stage is completed.

## Scientific question

How well does a one-dimensional ocean turbulence model reproduce winter mixed-layer deepening at Station M, and how much does the answer depend on the choice of turbulence closure?

## Motivation

Winter mixing in the Nordic Seas links air-sea heat loss to the formation of dense water, which feeds the deep circulation of the North Atlantic. Weather and climate models represent this vertical mixing through parameterisations, and different closures can give different mixed-layer depths under the same surface forcing. Station M offers a long observational record at a single location, which makes it a suitable site for testing these closures against measurements.

## Related work

- **Closure comparisons in single-column models.** Burchard and Bolding (2001) compared four second-moment closures for the oceanic mixed layer. Fernandez et al. (2006) tested the k-ε closure and KPP in a one-dimensional GOTM configuration in the Mediterranean Sea. Li et al. (2019) compared eleven mixing schemes in a common single-column framework, and Li et al. (2021) integrated CVMix into GOTM to enable systematic comparison of mixing schemes, the capability used in this study.
- **Ocean Weather Station Papa as a test site.** Papa is a standard GOTM test case and has been used in many model studies, for example by Acreman and Jeffery (2007) to validate and tune one-dimensional mixed-layer models. Step 3 reproduces the GOTM Papa case as a verification step.
- **One-dimensional models against North Atlantic observations.** Damerell et al. (2020) compared five mixed-layer models forced by ERA-Interim with a year of glider observations in the northeast Atlantic. All five produced winter mixed layers that were too deep, which the authors partly attributed to the absence of submesoscale restratification in one-dimensional models.
- **The mixed layer at Station M.** Nilsen and Falck (2006) analysed the Station M record and found mixed-layer depths of about 20 m in summer and about 300 m in winter.

To my knowledge, no published study has combined observations from Ocean Weather Station M with an intercomparison of these four closures, a formal grid convergence assessment and a variance-based attribution of the spread between runs. A systematic literature review will precede the final report (Step 10).

## Study design

| Item | Choice |
|---|---|
| Site | Ocean Weather Station M, 66°N, 2°E, Norwegian Sea |
| Model | GOTM v6.0.8, built with CVMix |
| Turbulence closures | k-ε, k-ω, Mellor-Yamada 2.5, KPP |
| Surface forcing | ERA5 hourly heat and momentum fluxes, prescribed (freshwater flux not yet included) |
| Observations | OceanSITES Station M temperature and salinity profiles (1948 to 2009) |
| Period | One baseline winter, 12 September 2002 to 31 May 2003, chosen from the observations |
| Model set-up | 1,000 m water column, 250 layers of 4 m, 1 h time step; initial temperature and salinity from the observed profile of 12 September 2002; salinity relaxation switched off |
| Mixed-layer depth criterion | Density increase of 0.03 kg m⁻³ from the 10 m value |
| Density | TEOS-10 (`gsw` package), applied identically to model output and observations |

## Methodology and sources

The methodology combines established practice in single-column ocean modelling with the verification procedures of computational fluid dynamics. Each component is adopted from the published literature, as summarised below.

| Component | Method adopted | Source |
|---|---|---|
| Numerical model | GOTM single-column model with its library of second-order turbulence closures | Umlauf and Burchard (2005) |
| K-profile closure | KPP, implemented through CVMix | Large et al. (1994); Li et al. (2021) |
| Closure intercomparison | Closures compared under identical forcing, grid and initial conditions | Burchard and Bolding (2001); Li et al. (2019) |
| Model verification | Reproduction of the GOTM reference case at Ocean Weather Station Papa | GOTM test cases; Acreman and Jeffery (2007) |
| Surface forcing | Hourly ERA5 heat and momentum fluxes, prescribed directly | Hersbach et al. (2020) |
| Validation data | Station M temperature and salinity profiles | Nilsen and Falck (2006) |
| Mixed-layer depth | Density threshold of 0.03 kg m⁻³ relative to the 10 m value, with TEOS-10 potential density | de Boyer Montégut et al. (2004); IOC, SCOR and IAPSO (2010) |
| Grid convergence and error estimation (Step 7) | Systematic grid refinement, Richardson extrapolation and the grid convergence index | Celik et al. (2008) |
| Attribution of the spread between runs (Step 9) | Analysis of variance across closure, vertical resolution and forcing | Yip et al. (2011) |

## Plan and progress

Study design and background preparation from August 2026; modelling and analysis from November 2026.

1. Set up this repository (done, 20 November 2026)
2. Build GOTM v6.0.8 with CVMix (done, 20 November 2026)
3. Run the GOTM test cases and compare the four closures at Ocean Weather Station Papa (done, 20 November 2026)
4. Download the Station M observations (done, 26 November 2026)
5. Calculate the observed winter mixed-layer depth and choose the baseline winter (done, 26 November 2026)
6. Run GOTM at Station M with ERA5 forcing (Figure 1: model against observations) (done, 29 November 2026)
7. Grid convergence test (Figure 2) (done, 5 December 2026)
8. Verify the KPP and k-ω configurations
9. Run the experiments: four closures, three vertical resolutions and three forcing strengths, with an analysis of variance to attribute the spread
10. Write the report

## Results so far

### Step 3: four closures at Ocean Weather Station Papa (1961 to 1962)
- All four closures ran successfully under identical forcing.
- k-ε and KPP agree closely for most of the year: about 80 m in late winter and 10 to 25 m in summer.
- Mellor-Yamada 2.5 is noisier and shallower in winter (mostly 40 to 60 m).
- k-ω stays near 10 m from June to October; this will be checked in Step 8 before its results are used.

![Mixed-layer depth for four closures at Station Papa](my_papa_closures.png)

### Step 5: observed winter mixed layer at Station M
- **Data:** OceanSITES Station M CTD record, 1948 to 2009, using only measurements where both temperature and salinity are flagged as good (105,018 of 114,951 records).
- **Method:** TEOS-10 potential density (gsw); the mixed-layer depth is where density first exceeds its 10 m value by 0.03 kg m⁻³, interpolated between sampling levels.
- **Baseline winter:** September 2002 to May 2003, chosen for its vertical resolution (10 sampling levels in the top 500 m) and regular sampling (no gap longer than 21 days).
- **Result:** the typical mixed layer deepens from about 20 m in September to about 240 to 270 m in mid-February, then restratifies to 10 to 20 m by late May. The deepest single profile reached 345 m on 14 February 2003. This range is consistent with the seasonal cycle reported for the station by Nilsen and Falck (2006).
- This winter is the baseline for all model runs from Step 6 onwards.

![Observed mixed-layer depth at Station M](observed_mld_winters.png)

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
- **Spring:** the model mixed layer stays deep for about four weeks too long. It reaches its deepest value, 285 m, on 14 April 2003, while the observed mixed layer is already restratifying.
- **Interpretation:** the ERA5 surface heat flux still cools the ocean in March (net −90 W m⁻²) and April (−33 W m⁻²), and turns to warming only in May (+60 W m⁻²). Under continued surface cooling a single-column model cannot restratify. The earlier observed restratification therefore points to processes the model does not contain, such as lateral advection of lighter water, eddy-driven restratification and possibly freshwater input. This interpretation is consistent with Damerell et al. (2020), who partly attributed excessively deep winter mixed layers in five one-dimensional models to missing submesoscale restratification.

![Model and observed mixed-layer depth at Station M, winter 2002 to 2003](figure1_station_m_keps.png)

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
- **Resolution sensitivity:** the 20 m grid stays within 0.5 per cent of the 2 m grid for both winter measures. It differs mainly in October and early November, by up to about 15 m, when the mixed layer of 30 to 70 m spans only two or three layers. Two brief spring restratification events (about 20 to 24 April and 14 to 18 May) occur in every run, with onsets differing by about a day.
- **Decision:** Steps 8 and 9 use 4 m layers and a 3,600 s time step as the reference resolution. The Step 9 experiment matrix uses grids of 20, 8 and 4 m. Grid convergence was verified for k-ε; if any closure's February to March median or deepest value differs by more than 5 per cent between the 8 m and 4 m grids in Step 9, that closure is rerun at 2 m.

![Grid and time-step convergence of the Station M k-ε run](figure2_grid_convergence.png)

## Known limitations

- A single-column model has no lateral advection, so heat and salt carried by currents are missing. In Step 6 this shows most clearly in spring, when the model restratifies about four weeks later than observed.
- The surface forcing comes from a reanalysis and carries its own uncertainty.
- The freshwater flux (precipitation minus evaporation) is not yet included.
- GOTM uses the UNESCO equation of state internally; TEOS-10 is used only to calculate the mixed-layer depth.
- Results at one site and for one winter may not hold elsewhere.
- Grid and time-step convergence (Step 7) was verified for the k-ε closure; the other closures are checked through the Step 9 grids.

## Repository structure

```
README.md                    this file
SETUP.md                     build instructions and configuration notes (planned)
my_papa_closures.png         Step 3 figure
observed_mld_winters.png     Step 5 figure
figure1_station_m_keps.png   Step 6 figure (Figure 1)
figure2_grid_convergence.png Step 7 figure (Figure 2)
config/
  gotm.yaml                  GOTM configuration for the Station M k-ε run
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
  run_closures.py            runs a GOTM case with each of the four closures (planned)
  plot_closures.py           plots mixed-layer depth for each closure (planned)
results/
  step7_grid_metrics.csv     Step 7 metrics for each run
data/raw/                    observations and forcing (not tracked; see SETUP.md)
```

## How to reproduce

1. Build GOTM and install the Python packages as described in `SETUP.md` (in preparation).
2. Download the Station M observations into `data/raw/`, then calculate the observed mixed-layer depth with `scripts/observed_mld.py`.
3. Download the ERA5 forcing with `scripts/era5_download.py`. This needs a Copernicus Climate Data Store account and a personal `~/.cdsapirc` file, which must never be committed to a repository.
4. Unpack the ERA5 archives with `scripts/unpack_era5.py` and convert them into GOTM forcing files with `scripts/era5_to_gotm.py`.
5. Write the initial profiles with `scripts/make_initial_profiles.py` and create the configuration with `scripts/set_station_m_config.py`.
6. Run `gotm` in the model folder.
7. Calculate the model mixed-layer depth with `scripts/model_mld.py` and produce Figure 1 with `scripts/figure_1.py`.
8. Create the Step 7 run folders with `scripts/set_run_config.py`, run `gotm` in each, calculate their mixed-layer depth with `scripts/model_mld.py`, and produce Figure 2 with `scripts/figure_2.py`.

Raw data files are not stored in this repository. They are downloaded from their original providers.

## Use of AI assistance

An AI assistant (Claude, Anthropic) was used for brainstorming during the development of the study and for drafting code scripts. I run, test, adapt and document all code and results in this repository myself, and each script records any changes I make to it.

## Data and software

- GOTM: https://gotm.net and https://github.com/gotm-model/code
- Station M observations: OceanSITES, https://www.ncei.noaa.gov/data/oceans/ndbc/oceansites/DATA/STATION-M/
- ERA5: Hersbach, H. et al. (2020). The ERA5 global reanalysis. *Quarterly Journal of the Royal Meteorological Society*, 146, 1999–2049.
- TEOS-10: IOC, SCOR and IAPSO (2010). *The international thermodynamic equation of seawater 2010*. https://www.teos-10.org

## References

- Acreman, D. M. and Jeffery, C. D. (2007). The use of Argo for validation and tuning of mixed layer models. *Ocean Modelling*, 19, 53–69. https://doi.org/10.1016/j.ocemod.2007.06.005
- Burchard, H. and Bolding, K. (2001). Comparative analysis of four second-moment turbulence closure models for the oceanic mixed layer. *Journal of Physical Oceanography*, 31, 1943–1968. https://doi.org/10.1175/1520-0485(2001)031%3C1943:CAOFSM%3E2.0.CO;2
- Celik, I. B., Ghia, U., Roache, P. J. and Freitas, C. J. (2008). Procedure for estimation and reporting of uncertainty due to discretization in CFD applications. *Journal of Fluids Engineering*, 130, 078001. https://doi.org/10.1115/1.2960953
- Damerell, G. M., Heywood, K. J., Calvert, D., Grant, A. L. M., Bell, M. J. and Belcher, S. E. (2020). A comparison of five surface mixed layer models with a year of observations in the North Atlantic. *Progress in Oceanography*, 187, 102316. https://doi.org/10.1016/j.pocean.2020.102316
- de Boyer Montégut, C., Madec, G., Fischer, A. S., Lazar, A. and Iudicone, D. (2004). Mixed layer depth over the global ocean: an examination of profile data and a profile-based climatology. *Journal of Geophysical Research*, 109, C12003. https://doi.org/10.1029/2004JC002378
- Fernandez, V., Umlauf, L., Dobricic, S., Burchard, H. and Pinardi, N. (2006). Validation and intercomparison of two vertical-mixing schemes in the Mediterranean Sea. *Ocean Science Discussions*, 3, 1945–1976 (discussion paper).
- Large, W. G., McWilliams, J. C. and Doney, S. C. (1994). Oceanic vertical mixing: a review and a model with a nonlocal boundary layer parameterization. *Reviews of Geophysics*, 32, 363–403.
- Li, Q., Reichl, B. G., Fox-Kemper, B., Adcroft, A. J., Belcher, S. E., Danabasoglu, G. et al. (2019). Comparing ocean surface boundary vertical mixing schemes including Langmuir turbulence. *Journal of Advances in Modeling Earth Systems*, 11, 3545–3592. https://doi.org/10.1029/2019MS001810
- Li, Q., Bruggeman, J., Burchard, H., Klingbeil, K., Umlauf, L. and Bolding, K. (2021). Integrating CVMix into GOTM (v6.0): a consistent framework for testing, comparing, and applying ocean mixing schemes. *Geoscientific Model Development*, 14, 4261–4282. https://doi.org/10.5194/gmd-14-4261-2021
- Mellor, G. L. and Yamada, T. (1982). Development of a turbulence closure model for geophysical fluid problems. *Reviews of Geophysics and Space Physics*, 20, 851–875.
- Nilsen, J. E. Ø. and Falck, E. (2006). Variations of mixed layer properties in the Norwegian Sea for the period 1948–1999. *Progress in Oceanography*, 70, 58–90. https://doi.org/10.1016/j.pocean.2006.03.014
- Umlauf, L. and Burchard, H. (2005). Second-order turbulence closure models for geophysical boundary layers. *Continental Shelf Research*, 25, 795–827.
- Umlauf, L., Burchard, H. and Hutter, K. (2003). Extending the k–ω turbulence model towards oceanic applications. *Ocean Modelling*, 5, 195–218.
- Yip, S., Ferro, C. A. T., Stephenson, D. B. and Hawkins, E. (2011). A simple, coherent framework for partitioning uncertainty in climate predictions. *Journal of Climate*, 24, 4634–4643. https://doi.org/10.1175/2011JCLI4085.1

## Author

Baby Chandrika Shanmugam
