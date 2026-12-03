# MOM5_example_data

A small subset of ACCESS-OM2 0.1° ocean model output (which uses MOM5), used to test and demonstrate
`parcels.convert.mom5_to_sgrid()`.

## Files

| File | Contents | Dimensions |
|---|---|---|
| `mom5_u.nc` | Zonal velocity `u` (m/sec), on the corners of the tracer cells | `time` = 5, `st_ocean` = 35, `yu_ocean` = 40, `xu_ocean` = 40 |
| `mom5_v.nc` | Meridional velocity `v` (m/sec), on the corners of the tracer cells | `time` = 5, `st_ocean` = 35, `yu_ocean` = 40, `xu_ocean` = 40 |
| `mom5_wt.nc` | Vertical velocity `wt` (m/sec, positive upward), on the bottoms of the tracer cells | `time` = 5, `sw_ocean` = 35, `yt_ocean` = 40, `xt_ocean` = 40 |
| `mom5_temp.nc` | Conservative temperature `temp` (K), at the centres of the tracer cells | `time` = 5, `st_ocean` = 35, `yt_ocean` = 40, `xt_ocean` = 40 |

## Source

- Model: ACCESS-OM2-01, the 0.1° global ocean–sea ice model of the Consortium for Ocean–Sea Ice Modelling in
  Australia (COSIMA), which uses MOM5 on an Arakawa B-grid.
- Experiment: `01deg_jra55v13_ryf9091`, repeat-year forcing (JRA55-do v1.3, May 1990–April 1991), daily means.
- Distributed through the COSIMA Model Output Collection on NCI (project `cj50`):
  `/g/data/cj50/access-om2/raw-output/access-om2-01/01deg_jra55v13_ryf9091/output196/ocean/`
- License: [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/).

## Subset

- Time: the first 5 daily means of model year 1950 (`NOLEAP` calendar).
- Space: an open-ocean box of 40 × 40 cells in the Southern Ocean (100°W–96.1°W, 62.0°S–60.1°S for the corners),
  model indices `xu_ocean`/`xt_ocean` 1799–1838 and `yu_ocean`/`yt_ocean` 448–487 (0-based; these files only contain
  the southernmost 900 rows of the grid).
- Depth: the top 35 levels, down to `sw_ocean` = 328 m.
- The box contains no land cells.
- The same indices are used along the corner (`xu_ocean`, `yu_ocean`) and tracer (`xt_ocean`, `yt_ocean`) dimensions,
  so tracer cell `i` lies between corners `i-1` and `i`, as in the full grid.

Created with NCO:

```bash
D=/g/data/cj50/access-om2/raw-output/access-om2-01/01deg_jra55v13_ryf9091/output196/ocean
I0=1799; J0=448; N=40; K=35
for var in u v; do
  ncks -O -4 -L 4 -C -v $var,time,st_ocean,yu_ocean,xu_ocean -d time,0,4 -d st_ocean,0,$((K-1)) \
       -d yu_ocean,$J0,$((J0+N-1)) -d xu_ocean,$I0,$((I0+N-1)) $D/ocean_daily_3d_${var}_01.nc mom5_$var.nc
done
ncks -O -4 -L 4 -C -v wt,time,sw_ocean,yt_ocean,xt_ocean -d time,0,4 -d sw_ocean,0,$((K-1)) \
     -d yt_ocean,$J0,$((J0+N-1)) -d xt_ocean,$I0,$((I0+N-1)) $D/ocean_daily_3d_wt_01.nc mom5_wt.nc
ncks -O -4 -L 4 -C -v temp,time,st_ocean,yt_ocean,xt_ocean -d time,0,4 -d st_ocean,0,$((K-1)) \
     -d yt_ocean,$J0,$((J0+N-1)) -d xt_ocean,$I0,$((I0+N-1)) $D/ocean_daily_3d_temp_01.nc mom5_temp.nc
# the corner coordinates (geolon_c, geolat_c) and the time bounds aren't included
for f in mom5_*.nc; do ncatted -O -a coordinates,,d,, -a bounds,time,d,, -a edges,,d,, $f; done
```

## Citation

If you use these data, please cite the model description paper:

> Kiss, A. E., et al. (2020). ACCESS-OM2 v1.0: a global ocean–sea ice model at three resolutions.
> *Geoscientific Model Development*, 13, 401–442. https://doi.org/10.5194/gmd-13-401-2020

and the repeat-year forcing:

> Stewart, K. D., et al. (2020). JRA55-do-based repeat year forcing datasets for driving ocean–sea-ice models.
> *Ocean Modelling*, 147, 101557. https://doi.org/10.1016/j.ocemod.2019.101557

and acknowledge COSIMA and the NCI National Computational Infrastructure, where the model was run and the output
is stored.

Subset prepared by Navid C. Constantinou (University of Melbourne).
