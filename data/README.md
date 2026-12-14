# Data files

## `fits/J0250-5601_{VIS,Y,J,H}.fits`

Cutouts of 12 x 12 arcsec (120 x 120 pixels, 0.1 arcsec per pixel) from the Euclid DR1 MER background-subtracted
mosaics of tile 102014327, one file per band (VIS I_E, NISP Y_E, J_E, H_E). They were cut directly from the
public mosaics with astropy's `Cutout2D`, centred on the DR1 catalogue position of the lens galaxy L
(RA 42.645406, Dec -56.024977), without resampling. Each file has a celestial WCS (ICRS, TAN projection) and
the extensions listed below.

| Extension | Content |
|---|---|
| `SCI` | background-subtracted image, in the mosaic's native units |
| `RMS` | noise map (same units) |
| `FLAG` | MER flag map |
| `PSF` | MER catalogue PSF stamp nearest L (0.003 arcsec away), normalised to unit sum, 0.1 arcsec pixels |

AB magnitude = `MAGZERO - 2.5 log10(sum of pixel values)`, with `MAGZERO` in the primary header (24.5 for VIS,
and 29.8, 30.1 and 30.0 for Y, J and H). The primary header also gives the source mosaic file name. Licence
CC BY-NC 3.0 IGO; credit "ESA/Euclid/Euclid Consortium/NASA".

## `photometry_positions.csv`

There is one row per component, for the lens galaxy L, the four candidate images NW, E, SE and SW, and the
neighbouring galaxy G5.

| Column | Meaning |
|---|---|
| `dE_arcsec`, `dN_arcsec` | offset from the light centre of L (East and North, arcsec) |
| `RA_deg`, `Dec_deg` | ICRS position, from L's DR1 catalogue position plus the offset |
| `I_E`, `Y_E`, `J_E`, `H_E` | forced-photometry AB magnitudes (fiducial variant) |
| `*_err_stat` | statistical error (formal error inflated by the scatter of fits at empty positions) |
| `*_err_sys` | systematic error: standard deviation over 8 analysis variants (fit box, Sersic index of L and G5) |

Magnitudes are not corrected for Galactic extinction. NW varies by up to 0.8 mag over years, so its magnitude
refers to the Euclid epoch. G5 is extended and its magnitudes depend strongly on the model (systematic errors
0.33-0.43 mag). L is a red galaxy with a Euclid photometric redshift of 1.08 (70% interval 1.05-1.12) and
I_E of 21.9-22.3 depending on the profile fitted (22.07 in the fiducial scene fit, 21.9-22.3 across the
variants), and 22.46 in the DR1 MER catalogue. The table gives its fiducial scene-fit magnitudes, with the spread
between profiles (0.20 mag) as the systematic error; all variants are in `forced_photometry_variants.json`.

## `forced_photometry_variants.json`

This is the full output of `scripts/forced_photometry.py`, giving fluxes, errors and magnitudes for every
component, band and variant, and the fitted shapes of L and G5.

## `lens_model.md`, `lens_model_solution.json`, `lens_model_bestfit.json`

`lens_model.md` describes the lens models. `lens_model_solution.json` is the limit-constrained solution used in the
accompanying paper (solution A), and `lens_model_bestfit.json` is the output of `scripts/lens_fit.py` (solution B).

## `tests.csv`

This file lists every test applied to the candidate, with the rule fixed before the test, the result and the
likelihood ratio. It is generated from the same source as the table in the top-level README.

## `novelty.md`, `spectrum_recipe.md`

These files give the checks that the system is not already known and the observation that would most likely
decide the case.
