# Script to download one timeslice of ERA5 data.
# Since that file is ~250MB in size, we store a low-resolution version.

from pathlib import Path
from tempfile import TemporaryDirectory

import xarray as xr
from ecmwf.datastores import Client

# Requires a CDS API key configured in your environment.
client = Client()

collection_id = "reanalysis-era5-pressure-levels"
request = {
    "product_type": ["reanalysis"],
    "variable": [
        "u_component_of_wind",
        "v_component_of_wind",
        "vertical_velocity",
    ],
    "year": ["2025"],
    "month": ["01"],
    "day": ["01"],
    "time": ["00:00"],
    "pressure_level": [
        "1000", "975", "950", "925", "900", "875", "850",
        "825", "800", "775", "750", "700", "650", "600",
        "550", "500", "450", "400", "350", "300", "250",
        "225", "200", "175", "150", "125", "100", "70",
        "50", "30", "20", "10", "7", "5", "3", "2", "1",
    ],
    "data_format": "netcdf",
    "download_format": "unarchived",
}

with TemporaryDirectory() as temp_dir:
    target = Path(temp_dir) / "era5_data.nc"

    client.retrieve(collection_id, request, target=str(target))

    with xr.open_dataset(target) as ds:
        ds = ds.isel(
            longitude=slice(None, None, 4),
            latitude=slice(None, None, 4),
            pressure_level=slice(None, None, 4),
        )
        ds.to_netcdf("CDS_ERA5_lowres_data.nc")