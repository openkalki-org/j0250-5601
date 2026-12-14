# Lens models of J0250-5601

Coordinates are offsets in arcsec from the light centre of the galaxy L (x = East, y = North). Position angles
are measured East of North. The data are the four image positions in `photometry_positions.csv` (uncertainty
0.010 arcsec each) and the VIS magnitudes (uncertainty 0.3 mag, which allows for microlensing and
variability). The cosmology is flat Lambda-CDM with H0 = 70 km/s/Mpc and Omega_m = 0.3, and the lens redshift
is 1.08 (photometric).

Only one family of simple models reproduces the four positions: a singular isothermal ellipsoid (SIE) for L,
an external shear, and a singular isothermal sphere (SIS) at the neighbour G5. Smooth models without G5 fail.
Two solutions of this family are given below, and neither is fully satisfactory. That strain is part of why
the system remains a candidate. Solution A is the one used in the accompanying paper (its Table 1 and lens-model
figure); its full parameters are in `lens_model_solution.json`.

## A. Solution found with the pre-set plausibility limits imposed

Plausibility limits were set before the lens modelling. They require a mass centre within 0.05 arcsec of the
light, an axis ratio of at least 0.5, a small shear, a positional chi-squared below its 99% threshold, flux
mismatches of at most 0.3 mag (one image up to 0.75 mag), and no unseen predicted image brighter than
I_E = 25.5. Solution A comes from an independent re-implementation of the modelling, written from a
specification, with these limits imposed during the search.

| Parameter | Value |
|---|---|
| Einstein radius of L, theta_E | 1.39 arcsec (posterior sampling of this model family with lenstronomy and PyAutoLens gives 1.38-1.40) |
| Axis ratio q, position angle | 0.62, 29 deg |
| Mass centre offset from the light of L | 0.049 arcsec |
| External shear, position angle | 0.01, 132 deg |
| Einstein radius of G5 (SIS) | 0.32 arcsec (about 0.37 is expected from its luminosity relative to L) |
| Positional chi-squared | 6.58 (99% limit 6.63; rms 0.013 arcsec) |
| Total chi-squared (positions + fluxes) | 14.2 for 1 degree of freedom |
| Parity and magnification (NW, E, SE, SW) | minimum +5.2, saddle -2.3, minimum +3.9, saddle -1.9 |
| Magnitude mismatch, observed minus model I_E (NW, E, SE, SW) | -0.71, +0.15, +0.30, +0.26 |
| Unseen fifth image | predicted at I_E = 25.6, 0.16 arcsec from the centre of G5 |
| Time delays after NW at source redshift 2 (SE, E, SW) | about 27, 56 and 163 days |
| Mass inside theta_E (source redshift 2) | 1.2 x 10^12 solar masses, 8.7 (7.7-9.7) times the stellar mass of L inside theta_E (Chabrier IMF) |

The magnitude mismatches use the I_E magnitudes the modelling was run with (22.72, 24.44, 24.04, 24.75 for
NW, E, SE and SW, from an earlier scene fit). These differ from the forced photometry in
`photometry_positions.csv` by at most 0.07 mag (E).

This solution meets every limit, but only at the edge of four of them at once: the centre offset, the
positional chi-squared, the SE flux mismatch and the fifth image. The limits were imposed during the search,
and NW, the image allowed the larger mismatch, is 0.71 mag brighter than predicted. Posterior sampling gives
almost no draws that meet all the limits together (1 of 2,000 in PyAutoLens, none in the re-implementation).
The predicted fifth image is a further problem. An I_E = 25.5 point source injected near G5 is recovered at
3-5 sigma in 6 of 8 orientations, and none is seen (I_E > 27.2 within 0.35 arcsec of G5), so the data
disfavour this image at about 3 sigma. The modelling verdict also changed between three cut-outs of the same
images (plausible, borderline and implausible).

To be the lens on its own as a singular isothermal sphere at z = 1.08, L would need a velocity dispersion of
385 km/s for source redshift 2, 330 km/s for source redshift 2.9, or 557 km/s at NW's photometric redshift of
1.38. A galaxy of L's stellar mass is expected to have about 240-290 km/s. The ratio of lensing mass to stellar
mass inside theta_E is about 6-11 over source redshifts 2-2.9 and lens redshifts 0.85-1.08, compared with
1.5-3 inside half the effective radius for galaxy-scale lenses. If L is the lens, the remaining mass would have
to come from a surrounding group or from mass along the line of sight, and current galaxy counts can neither
confirm nor exclude that. The model predicts a source redshift of about 1.9-2.2, or above about 2.9.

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
L, found the same picture. Every acceptable model needs an Einstein radius of about 1.4 arcsec, and the two-plane
models still need 6.7-9.5 times the stellar mass of L inside it. In that wider search, near-exact fits without the
limits need a shear of about 0.29, an axis ratio of about 0.43 and four further unseen images (I_E = 22.7-24.4,
with the modelling magnitudes); the script's solution B, run on this record's photometry, is of the same kind.

## Reproducing B

```bash
cd scripts
python3 lens_fit.py            # writes scripts/lens_fit_result.json
```

The search uses random starts plus starts seeded around the solution family of B. Results can differ slightly
between platforms, but the best chi-squared should be about 0.2-0.3 with the parameters listed.
