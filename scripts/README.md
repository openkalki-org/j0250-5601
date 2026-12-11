# Scripts

Two short scripts reproduce the main measurements from the files in this record. Both run on a laptop.

    pip install -r requirements.txt

| Script | What it does | Input | Output | Time |
|---|---|---|---|---|
| `forced_photometry.py` | Fits the lens galaxy L (Sersic), the neighbour G5 (Sersic) and four point sources at fixed positions in VIS, then Y, J and H; repeats for 8 analysis variants | `../data/fits/*.fits` | `forced_photometry_results.json` (same content as `../data/forced_photometry_variants.json`) | 5-10 min |
| `lens_fit.py` | Fits an SIE + external shear + SIS (at G5) lens model to the four image positions and VIS magnitudes | `../data/photometry_positions.csv` | `lens_fit_result.json` (same content as `../data/lens_model_bestfit.json`) | 5-10 min |

`forced_photometry.py` prints the fiducial magnitudes with statistical and systematic errors; these reproduce
`../data/photometry_positions.csv` to 0.001 mag. The image offsets used by both scripts are the ones in that
table (measured from the centre of L in the VIS image).

Licence: Apache License 2.0 (see `../LICENSE`).
