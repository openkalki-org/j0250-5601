# REPRODUCE: rerunning the J0250-5601 measurements

## 1. What runs from this record
The two scripts in `scripts/` are ordinary, standalone Python programs. They need no agent software and no network access, and they run only on the files bundled here.

```bash
pip install -r scripts/requirements.txt      # numpy, scipy, astropy, lenstronomy
cd scripts
python3 forced_photometry.py   # four-band photometry of NW, E, SE, SW (and G5): about 7-9 min on one core
python3 lens_fit.py            # lens-model fit to the image positions: about 1 min
```

These scripts were run on 11 Dec 2026 in a fresh Python 3.10 virtual environment, with an empty environment, outside the agent platform, using numpy 2.2.6, scipy 1.15.3, astropy 6.1.7 and lenstronomy 1.14.3. Every magnitude in `forced_photometry_results.json` was identical to `data/forced_photometry_variants.json`.

`lens_fit.py` writes `lens_fit_result.json`. Compare it with `data/lens_model_bestfit.json` and `data/lens_model.md`. The limit-constrained solution used in the accompanying paper is given separately in `data/lens_model_solution.json` (solution A in `data/lens_model.md`).

## 2. The tests (T1 to T21)
For each test, `data/tests.csv` gives the rule fixed in advance, the outcome and the likelihood ratio. `METHOD.md` describes how the tests were run. This version contains the lens solution used in the accompanying paper (`data/lens_model_solution.json`). The test-rule records (pre-registrations) and the deviation logs are not included; they and the per-test code are available from the author on request (openkalki@proton.me) and will be added to a later version of this record.

## 3. Public data sources (nothing large is bundled)
| Source | Used by | Access |
|---|---|---|
| Euclid DR1 MER mosaics and catalogues (VIS, Y, J, H) | T4, T5, T6, T7, T9, T13, T18, lens fit | Anonymous: ESA Euclid archive TAP, or the IRSA Euclid DR1 S3 bucket (ranged reads of cut-outs) |
| Euclid DR1 SIR spectra (1D catalogue spectra; 2D science frames) | T2, T3, T11, T21a | Anonymous: IRSA S3 / ESA archive |
| Euclid DR1 PHZ / SPE catalogues | T6, T9 | Anonymous TAP |
| DECam images (DES and other programmes), NOIRLab Astro Data Archive | T8, T16, T19 | Anonymous |
| DES DR2, DELVE, DESI Legacy Surveys DR10 catalogues and cut-outs | T16, T20, T21b | Anonymous |
| Gaia DR3 (and DR4 where public), Milliquas | T15, T16, T19 | Anonymous (VizieR / Gaia archive) |
| ASKAP RACS, EMU and VAST images (CASDA) | T17 (and its sidelobe check) | **Needs a free CASDA/OPAL account** (see section 4) |
| SUMSS, GLEAM, eROSITA DR1, unWISE/CatWISE/NEOWISE | T17 | Anonymous (VizieR / survey sites) |
| ESO, MAST, HEASARC, Gemini (GOA) archives, NOIRLab SPARCL | T1, T15 | Anonymous metadata queries |
| arXiv / published lens-candidate tables | T15, novelty checks | Anonymous |
| Rubin/LSST alert brokers (Fink), 4MOST | T12, watchers | Anonymous |

## 4. Archive logins (no credentials are included anywhere in this record)
- **CASDA (ASKAP RACS/EMU/VAST), used by T17.** Register for a free OPAL account at CASDA. In the later code release, the T17 scripts will read the username and password from a file outside the repository, whose path is set in the environment variable `CASDA_CREDENTIALS_FILE`. Nothing is printed or logged, because astroquery's INFO logging, which would otherwise write the username to the log, is switched off *before* login.
- Everything else uses anonymous access.
