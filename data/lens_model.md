# Lens models of J0250-5601

Coordinates are offsets in arcsec from the light centre of the galaxy L (x = East, y = North). Position angles
are measured East of North. The data are the four image positions in `photometry_positions.csv` (uncertainty
0.010 arcsec each) and the VIS magnitudes (uncertainty 0.3 mag, which allows for microlensing and
variability). The cosmology is flat Lambda-CDM with H0 = 70 km/s/Mpc and Omega_m = 0.3, and the lens redshift
is 1.08 (photometric).

Only one family of simple models reproduces the four positions: a singular isothermal ellipsoid (SIE) for L,
an external shear, and a singular isothermal sphere (SIS) at the neighbour G5. Smooth models without G5 fail.
Two solutions of this family are given below, and neither is fully satisfactory. That strain is part of why
the system remains a candidate.

## A. Solution within the pre-set plausibility limits (at their edges)

Plausibility limits were set before the lens modelling. They require a mass centre within 0.05 arcsec of the
light, an axis ratio of at least 0.5, a small shear, flux mismatches of at most 0.3 mag (one image up to
0.75 mag), and no unseen predicted image brighter than I_E = 25.5.

| Parameter | Value |
|---|---|
| Einstein radius of L, theta_E | 1.38 arcsec (1.38-1.40 across two separate codes) |
| Axis ratio q | 0.67 |
| Mass centre offset from the light of L | 0.050 arcsec (0.049 in a separate re-implementation) |
| External shear | 0.03 |
| Einstein radius of G5 (SIS) | 0.32 arcsec |
| Image positions | reproduced to better than 0.01 arcsec |
| Magnitude mismatch, observed minus model (NW, E, SE, SW) | -0.75, +0.02, +0.30, +0.29 |
| Unseen fifth image | predicted at I_E = 25.5-25.6 |
| Mass inside theta_E (source redshift 2) | 1.2 x 10^12 solar masses, 8.7 times the stellar mass of L (Chabrier IMF) |

This solution meets every limit, but only at the edge of four of them at once. NW is about twice as bright as
predicted. The mass inside the Einstein radius is 8.7 times the stellar mass of L at source redshift 2 (18 at
NW's photometric redshift of 1.38), compared with 1.5-3 for galaxy-scale lenses. The lens reading therefore
needs L to sit at the centre of a group of roughly 3 x 10^13 solar masses. The model predicts a source redshift
of about 1.9-2.2, or above about 2.9.

## B. Best-fitting solution found by `scripts/lens_fit.py`

`lens_model_bestfit.json` is the output of `scripts/lens_fit.py` run on the files in this record (default
settings, seed 1). It is the lowest chi-squared solution of the same model family, found without the
plausibility limits.

| Parameter | Value |
|---|---|
| chi-squared (positions + fluxes; 12 data, 11 free parameters) | 0.23 (0.06 + 0.17) |
| theta_E of L | 1.430 arcsec |
| Axis ratio q, position angle | 0.46, 130 deg |
| Mass centre offset from the light of L | 0.087 arcsec |
| External shear, position angle | 0.27, 127 deg |
| theta_E of G5 | 0.110 arcsec |
| Mass inside theta_E (source redshift 1.9 / 2.0 / 2.9) | 1.38 / 1.30 / 0.96 x 10^12 solar masses |

This solution fits the data almost exactly but is not physically acceptable, as the `caveat` key in the JSON
file says. It needs a very large shear and a very flattened mass, and it predicts four further images with I_E = 22.6-23.8, which are not seen. A wider
search of the same family, and of two-plane models with G5 at a different redshift or as a truncated subhalo of
L, found the same picture: every acceptable model needs an Einstein radius of about 1.4 arcsec, which is 6 to
10 times the stellar mass of L inside it for source redshifts 1.9-2.9 (6.7-9.5 for the best-fitting of these models).

## Reproducing B

```bash
cd scripts
python3 lens_fit.py            # writes scripts/lens_fit_result.json
```

The search uses random starts plus starts seeded around the solution family above. Results can differ slightly
between platforms, but the best chi-squared should be about 0.2-0.3 with the parameters listed.
