# J0250-5601: a candidate quadruply imaged quasar in Euclid DR1

**Status as of 11 December 2026:** Open candidate. Product of likelihood ratios 1.0, so P(lens) = 0.50 at even prior odds (0.20-0.80 for prior odds 0.25-4). Two tests are pending (a joint four-band compactness fit and a matched-filter search of the slitless spectra); their results are expected on 12 December 2026.

J0250-5601 (RA 42.64563 deg, Dec -56.02496 deg, ICRS; system centre; lens galaxy at RA 42.645406, Dec -56.024977) is a candidate gravitationally lensed quasar with four
images, found in public Euclid DR1 imaging. Four compact red sources (NW, E, SE and SW; I_E = 22.7-24.8) lie
1.20-1.69 arcsec from a red galaxy L (I_E about 22.5, photometric redshift 1.08). The widest pair (NW-SE) is
3.29 arcsec apart. It is not a confirmed lens. This record collects the data, measurements and tests so that
others can check the case and, ideally, settle it.

![J0250-5601 in Euclid DR1](figures/j0250_fig1.png)

*Euclid DR1, 5.2 arcsec square, North up, East left; bar 1 arcsec. (a) VIS. (b) H/Y/VIS colour composite. (c)
VIS minus a model of L. Yellow circles: candidate images; cyan: the neighbouring galaxy G5; cross: centre of L.
Credit: ESA/Euclid/Euclid Consortium/NASA (CC BY-NC 3.0 IGO).*

## The case in brief

**For a lens.** The four sources sit where a lens would put them, and a simple lens model (an isothermal
ellipsoid with external shear, plus the neighbour G5) reproduces their positions. Their Euclid colours agree
within the errors once L's light is removed. An eROSITA X-ray source (1eRASS J025035.1-560129) lies on the
system with an X-ray to optical ratio typical of an active nucleus, and the brightest image, NW, faded by
0.6-0.8 mag and recovered between 2013 and 2021, as quasars do. NW does not move across the sky, so it is not a
nearby star.

**Against a lens.** The lens model is strained: it works only with G5 included and only at the edge of
plausibility limits set in advance, and NW is about twice as bright as the model predicts. The mass needed
inside the Einstein radius (about 1.4 arcsec) is about 7-10 times the stellar mass of L for the source redshifts
the model allows, so L would have to sit in a massive group, yet galaxy counts show no clear group. The images
are very red for quasars.

**The alternative.** A compact group of galaxies at z of about 1.08, with NW an active nucleus and E, SE and SW
compact members, explains the red colours, the large mass and the strained model. It is harder to reconcile
with the matching colours of the four sources and with NW's photometric redshift, which disfavours z = 1.08.

## Tests and odds

Each test had its prediction and its likelihood ratio (LR, lens versus group) written down before the test was
run; the exceptions are listed in the next paragraph. The posterior odds are the prior odds times the product of one LR per group of related
tests. The thresholds were also fixed in advance: confirmed if P(lens) >= 0.99 at even prior odds (and >= 0.95
at prior odds 0.25); rejected if P(lens) <= 0.05 at even prior odds (and <= 0.2 at prior odds 4), or if any
single test gives LR <= 0.01. Otherwise the system stays a candidate.

Some LRs are judgement calls, so P(lens) is a summary of the evidence, not a calibrated probability. Two of
the factors that move the odds were weighted after their inputs were known: the blind reliability test of the
lens-model verdict (x2.0) and the mass budget with the environment (x0.5). One combination rule (a test with
several analysis variants supports a side only if all variants agree) was adopted after two tests had been
seen; it worked against the lens here. Some later tests re-analyse data already used by earlier ones; their
rules were written before the re-analysis, and the later test replaces the earlier one in the product.

| Group | LR |
|---|---|
| G1 reliability | 2.0 |
| G2 mass and environment | 0.5 |
| G3 compactness | 1 (T18 pending) |
| G4 colours | 1 |
| G5 host arc | 1 |
| G6 variability | 1 |
| G7 spectra | 1 (T21a pending) |
| Product | 1.0 |

Product 1.0: P(lens) = 0.50 at even prior odds; 0.20-0.80 for prior odds 0.25-4; 0.25-0.82 across the most extreme readings of individual tests that a reviewer would defend.

Tests that share data or ask the same question are grouped, and each group contributes one likelihood ratio (LR, lens versus the alternative). LR 1 means the test does not move the odds. A dash means the test carries no weight of its own or feeds another group.

| Test | Group | Rule fixed before the test | Result | LR |
|---|---|---|---|---|
| R: Blind reliability test of the lens-model verdict | G1 | The automated lens-model check was scored in a sealed blind test of 54 items (simulated quads, real non-lenses, simulated compact groups, faulty inputs, and this system re-cut). Its pass rate on lenses versus non-lenses sets the weight of its verdict. | Passed 16 of 18 simulated quads and 4 of 30 non-lenses; passed 3 of 7 known Euclid quads. Its verdict on this system changes between cut-outs of the same data (implausible on the blind re-cut). | 2.0 |
| M: Mass budget and environment | G2 | If the lens model needs much more mass than the stars of L supply, a real galaxy group must be present; a galaxy overdensity at the lens redshift below 2 sigma within 60 arcsec counts against the lens. | Mass inside the Einstein radius is 8.7 times the stellar mass at source redshift 2 (18 at NW's photometric redshift); galaxies at z ~ 1.08 show only a 1.2 sigma overdensity within 60 arcsec. | 0.5 |
| T1: Archive search | - | Any existing spectrum covering two images, or HST/JWST/adaptive-optics imaging, would be analysed under its own written plan. | No ground-based, HST or JWST spectrum or high-resolution image in the ESO, NOIRLab, MAST, Gemini or ALMA archives; DESI does not cover the field. | - |
| T2: Broad H-alpha at the lens redshift in NW (catalogue 1D spectrum) | G7 | A broad line at 5 sigma would kill the lens reading; a 3 sigma equivalent-width limit below 150 A would support it. | No line; the limit is not deep enough at the red end. The public 1D spectrum is mostly light from neighbours. Superseded by T11. | - (superseded) |
| T3: Narrow H-alpha at the lens redshift in E and SE (catalogue 1D spectrum) | G7 | A narrow line at 5 sigma would favour the group reading. | Not possible with the blended 1D spectrum. Superseded by T11. | - (superseded) |
| T4: Compactness of E, SE and SW (VIS) | G3 | All three unresolved (2 sigma effective-radius limit below 0.05 arcsec) supports the lens; any image resolved above 0.08 arcsec at 3 sigma supports the group. | Unresolved, but the limit is 0.04 arcsec with a star-based PSF and 0.056-0.059 arcsec with NW as the PSF; the variants disagree, so neutral. To be replaced by T18. | 1 (to be replaced by T18) |
| T5: Chance-alignment rate | G3 | Counts only if T4 supports the lens: the expected number of such chance line-ups in all of DR1 must be below 0.05. | Far below one expected in all of DR1, but not counted because compactness is unsettled. | (in G3) |
| T6: Euclid colours and NW photometric redshift | G4 | Lens supported if all four colours agree within 0.3 mag (one image may have a smooth colour slope) and NW's photometric redshift lies at least 50% in the lens-model windows; group supported if any colour differs by more than 0.4 mag or NW prefers the lens redshift. | Colours agree within the errors (one pair just over 0.3 mag); NW disfavours the lens redshift (probability at most 3%) but does not land in the lens windows; model-limited. Superseded by T21b. | 1 (superseded by T21b) |
| T7: Lensed host-galaxy arc | G5 | A residual correlated with the predicted arc at p < 0.01 in VIS (same sign in H) supports the lens; p > 0.1 in both bands weakly supports the group. | Correlation in both bands at p = 0.1-0.19: neutral. The test is weak by construction. | 1 |
| T8: Time delay from DECam light curves | G6 | A cross-correlation peak with the counter-images lagging NW by 0-400 days supports the lens; weak by design. | A nominal +60 day peak in r+z (p = 0.05) driven by near-simultaneous epochs; absent with all bands. Neutral. | 1 |
| T9: Galaxy overdensity at the lens redshift (Euclid photometric redshifts) | G2 | Part of the mass-budget group: an excess of at least 2 sigma within 60 arcsec would remove the mass penalty. | 1.2 sigma within 60 arcsec; penalty stays. | (in G2) |
| T10: Prior odds | prior | Expected number of comparable quads in DR1 from forecasts, compared with the impostor rate. | About 1-7 such quads expected in DR1; even prior odds are reasonable, though the impostor rate is not measured. | prior odds 1 |
| T11: Per-image Euclid slitless spectra | G7 | The same line(s) in two images at a redshift other than the lens redshift supports the lens (up to LR 100-300); a lens-redshift line in E, SE or SW, or broad H-alpha at the lens redshift in NW, kills it (LR 0.01); nothing at 5 sigma is neutral. | One visit only, one of its two exposures hit by scattered light from a bright star. No line at 5 sigma in any image or analysis variant; a strong-lined (rest equivalent width above ~230 A) type-1 quasar at the lens redshift is ruled out in NW. Neutral. To be replaced by T21a. | 1 (to be replaced by T21a) |
| T12: Rubin alert monitoring | - | Monitoring only; no weight. | No alerts within 30 arcmin so far; monitoring continues. | - |
| T13: Tangential stretching of the faint images | - | Two of three faint images elongated tangentially (in both PSF variants) supports the lens (LR 1.5); radial or random elongation supports the group (LR 0.67). | Neutral. | 1 |
| T14: Robustness of an apparent co-variation of NW and the counter-images | - | Audit only: could downgrade an earlier claim that carried no weight. | Not robust across statistics and null models (p = 0.01-0.10); not evidence. | - |
| T15: Remaining archives and published rejected-candidate tables | - | A spectrum, if found, would be analysed under the T11 rules. | Nothing found. | - |
| T16: DECam difference imaging | G6 | Correlated variability with the counter-images lagging NW (p < 0.01) supports the lens (LR 3); no correlation while the test is shown to be powerful supports the group (LR 0.33). | NW varies at 11-14 sigma; the counter-images are 3-6 times fainter and undetectable at the predicted amplitude, so the test has no power. Neutral. | 1 |
| T17: Radio, mid-infrared and X-ray | - | Descriptive: an active nucleus is expected under both readings, so LR 1 by rule. | eROSITA X-ray source on the system with an X-ray to optical ratio typical of an active nucleus, not a star; WISE colour consistent with a diluted active nucleus; no radio source (EMU 5 sigma < 0.15 mJy at 944 MHz), so NW is probably radio-quiet. | 1 |
| T18: Joint four-band compactness fit of E, SE and SW (replaces T4) | G3 | All three unresolved with an extended model (effective radius 0.10 arcsec or more) excluded at 3 sigma, all PSF variants agreeing, and at least 80% injection power: supports the lens (G3 = 3 together with T5). Any image resolved (0.08 arcsec or more at 3 sigma, all variants): G3 = 0.2. Otherwise 1. | PENDING (power and false-rate report first, then the real fit). | PENDING |
| T19: Proper motion of NW, DECam 2013-2021 plus Euclid | - | Kill only: a motion of at least 5 sigma and well above the calibrated false-motion level would make NW a star. Otherwise LR 1. | No motion (95% limits about 23 mas/yr with DECam alone and 13 mas/yr with Euclid). Rules out only a nearby star. | 1 |
| T20: Two-plane lens models and a wider red-galaxy count | G2 | Could only lift the mass penalty (G2 to 1.0): the best-fitting model (compared by BIC) needs at most 3 times the stellar mass of L inside the Einstein radius, or a red-galaxy excess of 2 sigma within 3 arcmin. | The best-fitting model needs 6.7-9.5 times the stellar mass of L inside the Einstein radius (source redshift 2.9-1.9), and no model that fits the data comes near 3; no red-galaxy excess in Legacy Surveys or DES (the count had about 5% power to detect the required group). G2 stays 0.5. | (in G2) |
| T21a: Matched-filter search of the slitless spectra (replaces T11) | G7 | The same source redshift in NW and a counter-image, each with false-peak rate below 1% and in both grism orientations: LR up to 30. A lens-redshift line meeting the T11 kill criteria: LR 0.01. 'Predicted but absent': LR 0.2. Otherwise 1. | PENDING (null and power report done: the match route is essentially unpowered for typical quasar lines; the lens-redshift kill route is well powered for broad H-alpha). | PENDING |
| T21b: Eight-band colours (Legacy Surveys griz plus Euclid; replaces T6) | G4 | All four images preferring a reddened quasar over a z ~ 1.08 galaxy by delta-chi2 >= 9: G4 = 3. Any of E, SE, SW preferring the galaxy by delta-chi2 >= 9: G4 = 0.3. Otherwise 1. | With errors measured as the rule requires, SE and SW fall below the threshold: neutral. No image prefers a z ~ 1.08 galaxy. | 1 |

The same table is in `data/tests.csv`.

## What would decide it

One spectrum of NW and SE (or E) from a 4-8 m telescope would very likely settle the case if the images are
quasars with typical line strengths. A lens predicts the same broad-line redshift in both images (for a source
at z = 1.9-2.2, C III] at 5535-6108 A and Mg II at 8116-8956 A) and absorption from L at z of about 1.1.
H-alpha at the lens redshift (1.332-1.398 micron) in E, SE or SW would rule the lens out. A slit at position
angle about 137 deg covers NW and SE. Full recipe: `data/spectrum_recipe.md`.

Without a spectrum, later public data may help: Rubin light curves of the counter-images (a time delay),
4MOST spectroscopy, and later Euclid releases.

**Follow-up collaboration is welcome.** If you can take a spectrum, have data at this position, or find an
error here, please write to openkalki@proton.me.

## Is it already known?

Not as far as we can tell. The position is in none of the lens and quasar catalogues searched, does not appear in
an ADS full-text search, and is not among the lenses visible in SLED (Vernardos et al., in prep.), searched 11 Dec 2026. One large Euclid DR1 lens search has not
yet released its catalogue, so the system could not be checked against it. Details: `data/novelty.md`.

## Contents

| Path | Content | Licence |
|---|---|---|
| `data/fits/` | Euclid VIS, Y, J, H cutouts (12 arcsec, with WCS, noise map, flags and PSF) | CC BY-NC 3.0 IGO |
| `data/photometry_positions.csv` | image positions and four-band photometry | CC BY 4.0 |
| `data/forced_photometry_variants.json` | full photometry output, all variants | CC BY 4.0 |
| `data/lens_model.md`, `data/lens_model_bestfit.json` | lens-model parameters | CC BY 4.0 |
| `data/tests.csv` | the test table above | CC BY 4.0 |
| `data/novelty.md`, `data/spectrum_recipe.md` | novelty checks; spectroscopic recipe | CC BY 4.0 |
| `figures/` | three-panel figure (PDF, PNG) and colour images, with and without labels | CC BY-NC 3.0 IGO |
| `docs/J0250-5601_summary.pdf` | two-page summary | CC BY 4.0 (figure: CC BY-NC 3.0 IGO) |
| `scripts/` | photometry and lens-fit scripts that run on the files above | Apache-2.0 |
| `ACKNOWLEDGEMENTS.md` | survey acknowledgements and references | CC BY 4.0 |

See `LICENSE-DATA.md` (data and text) and `LICENSE` (code). To reproduce the measurements:

    pip install -r scripts/requirements.txt
    cd scripts && python3 forced_photometry.py && python3 lens_fit.py

## How this work was done

The search, measurements and tests used only public archival data; no new observations were made. The work was
carried out with AI-agent software under the author's direction; the author checked the results and is
responsible for them. The approach (rules fixed before each test, with the disclosed exceptions, independent checks, honest
reporting of negative results) follows the validation approach of White (2026, arXiv:2610.36144).

## Citation and contact

Robin Dey (OpenKalki, Kolkata, India; ORCID 0009-0008-5169-2461), openkalki@proton.me. Please cite this record
(see `CITATION.cff`) and acknowledge the surveys listed in `ACKNOWLEDGEMENTS.md`, starting with Euclid:
"This work has made use of the Euclid DR1 data from the Euclid mission of the European Space Agency (ESA), 2026,
https://doi.org/10.57780/esa-d079c51."

Repository: https://github.com/openkalki-org/j0250-5601
