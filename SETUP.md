# Set-up instructions

These instructions build GOTM v6.0.8 with CVMix and prepare the folders and data used in this study. They were used on Ubuntu, running under the Windows Subsystem for Linux (WSL) on Windows 11.

## 1. Software

| Component | Version used in the study |
|---|---|
| GOTM | v6.0.8, with CVMix and without FABM |
| GOTM test cases | v6.0 |
| GNU Fortran | 15.2.0 |
| CMake | 4.2.3 |
| NetCDF | 4.9.3 |
| Python packages | xarray, NumPy, netCDF4, Matplotlib, pandas, statsmodels, gsw, PyYAML, cdsapi |

Install the build tools and the Python packages:

```bash
sudo apt update
sudo apt install -y git gfortran cmake libnetcdff-dev netcdf-bin python3-pip unzip
pip install --break-system-packages xarray netCDF4 matplotlib pandas statsmodels gsw pyyaml cdsapi
```

The option `--break-system-packages` is needed on recent Ubuntu versions when no virtual environment is used.

## 2. Build GOTM

```bash
mkdir -p ~/gotm && cd ~/gotm
git clone --recursive https://github.com/gotm-model/code.git
cd code && git checkout v6.0.8 && git submodule update --init --recursive
mkdir -p ~/gotm/build && cd ~/gotm/build
cmake ~/gotm/code -DGOTM_USE_FABM=OFF -DGOTM_USE_CVMIX=ON -DCMAKE_INSTALL_PREFIX=$HOME/gotm/local -DCMAKE_POLICY_VERSION_MINIMUM=3.5
make -j4 install
```

Make the `gotm` program available and check the build:

```bash
echo 'export PATH=$HOME/gotm/local/bin:$HOME/.local/bin:$PATH' >> ~/.bashrc
source ~/.bashrc
gotm -v
```

The output should show `v6.0.8` and `CVMix: included`.

## 3. Download the GOTM test cases

```bash
cd ~/gotm
git clone https://github.com/gotm-model/cases.git
cd cases && git checkout v6.0
cd ows_papa && gotm
```

The study uses two test cases: `ows_papa` (the template for the Station M configuration) and `entrainment` (the benchmark of Step 8).

## 4. Folders

The scripts expect this layout:

```
~/gotm/
  code/  build/  local/      GOTM source code, build files and installed program
  cases/                     GOTM test cases
  station_m/
    scripts/                 the scripts of this repository
    data/raw/                Station M observations
    data/processed/          tables calculated by the scripts
    data/era5/               ERA5 downloads
    data/era5_merged/        one merged ERA5 file for each month
    data/forcing/            GOTM forcing files made from ERA5
    model/                   Station M configuration and reference run
    figures/                 figures
```

```bash
cd ~/gotm/station_m
mkdir -p data/raw data/processed data/era5 data/era5_merged data/forcing model figures
```

## 5. Data

Raw data are not stored in this repository.

**Station M observations (OceanSITES):**

```bash
cd ~/gotm/station_m/data/raw
wget -r -np -nd -A "*.nc" https://www.ncei.noaa.gov/data/oceans/ndbc/oceansites/DATA/STATION-M/
```

The study uses `OS_STATION-M-1_194810_D_CTD.nc`.

**ERA5 surface fluxes (Copernicus Climate Data Store):**

1. Create a free account at https://cds.climate.copernicus.eu and accept the licence of the dataset "ERA5 hourly data on single levels from 1940 to present".
2. Save the personal access details in the file `~/.cdsapirc` and protect it with `chmod 600 ~/.cdsapirc`.
3. Download the nine months of the baseline winter:

```bash
cd ~/gotm/station_m/data/era5
python3 ../../scripts/era5_download.py 2002
```

**Personal keys:** the files `~/.cdsapirc` and `~/.openalex_key` (used only by `scripts/literature_search.py`) hold personal keys. They must never be committed to a repository.

## 6. Run the study

The section "How to reproduce" in `README.md` lists the order of the scripts. The usage line at the top of each script gives its inputs.
