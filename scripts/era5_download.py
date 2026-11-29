"""Download ERA5 hourly surface fluxes at Station M (66N, 2E) for one winter.

Needs a free Copernicus Climate Data Store account, the ERA5 single-levels licence
accepted on the dataset page, and a ~/.cdsapirc file with your key.
pip install cdsapi
Usage: python era5_download.py 2008      (downloads 1 Sep 2008 to 31 May 2009)
"""
import sys
import cdsapi

y = int(sys.argv[1])
months = [(y, m) for m in range(9, 13)] + [(y + 1, m) for m in range(1, 6)]
c = cdsapi.Client()
for yy, mm in months:
    c.retrieve(
        "reanalysis-era5-single-levels",
        {
            "product_type": ["reanalysis"],
            "variable": [
                "surface_sensible_heat_flux", "surface_latent_heat_flux",
                "surface_net_thermal_radiation", "surface_net_solar_radiation",
                "eastward_turbulent_surface_stress", "northward_turbulent_surface_stress",
                "sea_surface_temperature",
            ],
            "year": [str(yy)], "month": [f"{mm:02d}"],
            "day": [f"{d:02d}" for d in range(1, 32)],
            "time": [f"{h:02d}:00" for h in range(24)],
            "area": [66.25, 1.75, 65.75, 2.25],   # N, W, S, E around 66N 2E
            "data_format": "netcdf",
        },
        f"era5_stationM_{yy}{mm:02d}.nc",
    )
