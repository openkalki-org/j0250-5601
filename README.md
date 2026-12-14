# J0250-5601: data for a candidate lensed quasar in Euclid DR1 (as of 13 December 2026)

**Status as of 13 December 2026.** Public data do not distinguish a lens from a compact group. All planned tests are complete, and the system remains an open, unconfirmed candidate. Only two factors moved the odds, the blind test of the lens-model verdict (x2.0) and the mass budget with the environment (x0.5), and both were weighted after their inputs were known. They cancel, so the posterior odds equal the prior odds, which are themselves uncertain. P(lens) = 0.50 at even prior odds (0.20-0.80 for prior odds 0.25-4) is therefore the prior returning, not a calibrated probability.

J0250-5601 is a candidate gravitationally lensed quasar with four images, found in public Euclid DR1 imaging.
The system centre is at RA 42.64563 deg, Dec -56.02496 deg (ICRS), and the lens galaxy at RA 42.645406,
Dec -56.024977. Four compact red sources, NW, E, SE and SW, with I_E = 22.7-24.8, lie 1.20-1.69 arcsec from a red
galaxy L (I_E 21.9-22.3 depending on the profile fitted, 22.5 in the DR1 MER catalogue; photometric redshift 1.08), and the widest pair (NW-SE) is 3.29 arcsec apart. The
system is not a confirmed lens. This record collects the data, measurements and tests so that others can check
the case and, ideally, settle it.

![J0250-5601 in Euclid DR1](figures/j0250_fig1.png)

*Euclid DR1, 5.2 arcsec square, with North up, East left and a 1 arcsec bar. (a) VIS. (b) H/Y/VIS colour
composite. (c) VIS minus a model of L. Yellow circles mark the candidate images, cyan marks the neighbouring
galaxy G5 and the cross marks the centre of L. Credit: ESA/Euclid/Euclid Consortium/NASA (CC BY-NC 3.0 IGO).*

## The case in brief

**For a lens.** The four sources sit where a lens would put them, and a simple lens model (an isothermal
ellipsoid with external shear, plus the neighbour G5) reproduces their positions. Their Euclid colours are similar
but not identical. A common-SED fit gives chi-squared = 23.3 for 9 degrees of freedom (p = 0.006, with a 0.04 mag
error floor). The misfit is NW (bluest) against SE (reddest), whose I_E-H_E colours differ by 0.45 +/- 0.07 mag,
while E, SE and SW are consistent with each other. A brighter, bluer NW is also what chromatic microlensing of a
magnified image would give. An eROSITA X-ray source (1eRASS J025035.1-560129) is positionally consistent with
the system (1.9 arcsec offset, 4.0 arcsec error radius). If real, it is most plausibly an X-ray active nucleus,
most likely NW, with an X-ray to optical ratio at least 10-20 times above even flaring M dwarfs. The brightest image, NW, faded by 0.6-0.8 mag and recovered between 2013 and 2021, as quasars
do. NW shows no proper motion, so it is not a nearby, fast-moving star.

**Against a lens.** The lens model is strained. It works only with G5 included and only at the edge of
plausibility limits set in advance, NW is about twice as bright as the model predicts, and the data disfavour
the model's predicted fifth image at about 3 sigma (see `data/lens_model.md`). To be the lens on its own, L would
need a velocity dispersion of 330-385 km/s, whereas a galaxy of its stellar mass should have about 240-290 km/s.
The mass inside the Einstein radius (1.39 arcsec) is about nine times the stellar mass there (about 6-11 over the
allowed source and lens redshifts). If L is the lens, the remaining mass would have to come from a surrounding
group or from mass along the line of sight, and current galaxy counts can neither confirm nor exclude that. The
images are also very red for quasars.

**The alternative.** A compact group of galaxies at z of about 1.08, with NW an active nucleus and E, SE and SW
compact members, explains the red colours, the colour difference between NW and SE, the large mass and the
strained model. NW's photometric redshift does not settle it: reddened-quasar templates put little probability
at z = 1.08 only with extreme template choices, and neither that fit nor the galaxy-template value (1.38) is
reliable for a quasar.

## Tests and odds

Each test had its prediction and its likelihood ratio (LR, lens versus group) written down before the test was
run, with the exceptions listed in the next paragraph. The posterior odds are the prior odds times the product
of one LR per group of related tests. Under thresholds that were also fixed in advance, the system counts as
confirmed if P(lens) >= 0.99 at even prior odds (and >= 0.95 at prior odds 0.25), and as rejected if P(lens) <= 0.05 at
even prior odds (and <= 0.2 at prior odds 4) or if any single test gives LR <= 0.01, and otherwise it stays a
candidate.

Some LRs are judgement calls, so P(lens) summarises the evidence and is not a calibrated probability. Two of
the factors that move the odds, the blind reliability test of the lens-model verdict (x2.0) and the mass budget
with the environment (x0.5), were weighted after their inputs were known. One combination rule (a test with
several analysis variants supports a side only if all variants agree) was adopted after two tests had been
seen, and it worked against the lens here. Some later tests re-analyse data already used by earlier ones.
Their rules were written before the re-analysis, and the later test replaces the earlier one in the product.

| Group | LR |
|---|---|
| G1 reliability | 2.0 |
| G2 mass and environment | 0.5 |
| G3 compactness (T18) | 1 |
| G4 colours (T21b) | 1 |
| G5 host arc | 1 |
| G6 variability | 1 |
| G7 spectra (T21a) | 1 |
| Product | 1.0 |

The product of the LRs is 1.0, so the posterior odds equal the prior odds, which are themselves uncertain.
P(lens) = 0.50 at even prior odds (0.20-0.80 for prior odds 0.25-4) is therefore the prior returning, not a calibrated
probability; the most extreme readings of individual tests that a reviewer would defend give 0.25-0.82. Public
data do not distinguish a lens from a compact group.

Tests that share data or ask the same question are grouped, and each group contributes one likelihood ratio (LR, lens versus the alternative). LR 1 means the test does not move the odds. A dash means the test carries no weight of its own or feeds another group.

| Test | Group | Rule fixed before the test | Result | LR |
|---|---|---|---|---|
| R: Blind reliability test of the lens-model verdict | G1 | The automated lens-model check was scored in a sealed blind test of 54 items (simulated quads, real non-lenses, simulated compact groups, faulty inputs, and this system re-cut). Its pass rate on lenses versus non-lenses sets the weight of its verdict. | Passed 16 of 18 simulated quads and 4 of 30 non-lenses; passed 3 of 7 known Euclid quads. Its verdict on this system changes between cut-outs of the same data (implausible on the blind re-cut). | 2.0 |
| M: Mass budget and environment | G2 | If the lens model needs much more mass than the stars of L supply, a real galaxy group must be present; a galaxy overdensity at the lens redshift below 2 sigma within 60 arcsec counts against the lens. | To be the lens on its own, L would need a velocity dispersion of 330-385 km/s, against about 240-290 km/s expected for its stellar mass. The mass inside the Einstein radius is 8.7 times the stellar mass there at source redshift 2 (about 6-11 over the allowed source and lens redshifts; 18 at NW's photometric redshift). Galaxies at z ~ 1.08 show only a 1.2 sigma overdensity within 60 arcsec. | 0.5 |
| T1: Archive search | - | Any existing spectrum covering two images, or HST/JWST/adaptive-optics imaging, would be analysed under its own written plan. | No ground-based, HST or JWST spectrum or high-resolution image in the ESO, NOIRLab, MAST, Gemini or ALMA archives; DESI does not cover the field. | - |
| T2: Broad H-alpha at the lens redshift in NW (catalogue 1D spectrum) | G7 | A broad line at 5 sigma would kill the lens reading; a 3 sigma equivalent-width limit below 150 A would support it. | No line; the limit is not deep enough at the red end. The public 1D spectrum is mostly light from neighbours. Superseded by T11. | - (superseded) |
| T3: Narrow H-alpha at the lens redshift in E and SE (catalogue 1D spectrum) | G7 | A narrow line at 5 sigma would favour the group reading. | Not possible with the blended 1D spectrum. Superseded by T11. | - (superseded) |
| T4: Compactness of E, SE and SW (VIS) | G3 | All three unresolved (2 sigma effective-radius limit below 0.05 arcsec) supports the lens; any image resolved above 0.08 arcsec at 3 sigma supports the group. | Unresolved, but the limit is 0.04 arcsec with a star-based PSF and 0.056-0.059 arcsec with NW as the PSF; the variants disagree, so neutral. These limits exclude compact galaxies with effective radii of 0.1-0.3 arcsec, but not smaller ones (below about 0.5 kpc at the lens redshift). Replaced by T18. | 1 (replaced by T18) |
| T5: Chance-alignment rate | G3 | Counts only if T4 supports the lens: the expected number of such chance line-ups in all of DR1 must be below 0.05. | If all four sources are compact and share the images' colours, far below one such line-up is expected in all of DR1 (at most about 0.007 even over all of the roughly 2e7 search positions with a thousandfold clustering boost); this is not counted because compactness is unsettled. On brightness alone, four sources as bright as the images within 1.2-1.7 arcsec of a galaxy are expected about 0.1 times among the 2.9e5 galaxies like L in DR1, and about six times over all of the roughly 2e7 search positions, so brightness and geometry alone do not exclude a projection. | (in G3) |
| T6: Euclid colours and NW photometric redshift | G4 | Lens supported if all four colours agree within 0.3 mag (one image may have a smooth colour slope) and NW's photometric redshift lies at least 50% in the lens-model windows; group supported if any colour differs by more than 0.4 mag or NW prefers the lens redshift. | Pairwise colour differences are within the 0.3 mag rule except one pair (just over); a joint common-SED test (not part of T6) rejects identical colours at p of about 0.006, driven by NW against SE; NW disfavours the lens redshift (probability at most 3%) but does not land in the lens windows; model-limited. Superseded by T21b. | 1 (superseded by T21b) |
| T7: Lensed host-galaxy arc | G5 | A residual correlated with the predicted arc at p < 0.01 in VIS (same sign in H) supports the lens; p > 0.1 in both bands weakly supports the group. | Correlation in both bands at p = 0.1-0.19: neutral. The test is weak by construction. | 1 |
| T8: Time delay from DECam light curves | G6 | A cross-correlation peak with the counter-images lagging NW by 0-400 days supports the lens; weak by design. | A nominal +60 day peak in r+z (p = 0.05) driven by near-simultaneous epochs; absent with all bands. Neutral. | 1 |
| T9: Galaxy overdensity at the lens redshift (Euclid photometric redshifts) | G2 | Part of the mass-budget group: an excess of at least 2 sigma within 60 arcsec would remove the mass penalty. | 1.2 sigma within 60 arcsec; penalty stays. | (in G2) |
| T10: Prior odds | prior | Expected number of comparable quads in DR1 from forecasts, compared with the impostor rate. | The prior is uncertain; results are given for prior odds 0.25-4 (even odds as the reference case). The impostor rate is not measured. | prior odds 1 |
| T11: Per-image Euclid slitless spectra | G7 | The same line(s) in two images at a redshift other than the lens redshift supports the lens (up to LR 100-300); a lens-redshift line in E, SE or SW, or broad H-alpha at the lens redshift in NW, kills it (LR 0.01); nothing at 5 sigma is neutral. | One visit only, one of its two exposures hit by scattered light from a bright star. No line at 5 sigma in any image or analysis variant; a strong-lined (rest equivalent width above ~230 A) type-1 quasar at the lens redshift is ruled out in NW. Neutral. Replaced by T21a. | 1 (replaced by T21a) |
| T12: Rubin alert monitoring | - | Monitoring only; no weight. | No alerts within 30 arcmin so far; monitoring continues. | - |
| T13: Tangential stretching of the faint images | - | Two of three faint images elongated tangentially (in both PSF variants) supports the lens (LR 1.5); radial or random elongation supports the group (LR 0.67). | Neutral. | 1 |
| T14: Robustness of an apparent co-variation of NW and the counter-images | - | Audit only: could downgrade an earlier claim that carried no weight. | Not robust across statistics and null models (p = 0.01-0.10); not evidence. | - |
| T15: Remaining archives and published rejected-candidate tables | - | A spectrum, if found, would be analysed under the T11 rules. | Nothing found. | - |
| T16: DECam difference imaging | G6 | Correlated variability with the counter-images lagging NW (p < 0.01) supports the lens (LR 3); no correlation while the test is shown to be powerful supports the group (LR 0.33). | NW varies at 11-14 sigma; the counter-images are 3.5-6.6 times fainter than NW in I_E and undetectable at the predicted amplitude, so the test has no power. Neutral. | 1 |
| T17: Radio, mid-infrared and X-ray | - | Descriptive: an active nucleus is expected under both readings, so LR 1 by rule. | An eROSITA X-ray source is positionally consistent with the system (1.9 arcsec offset, 4.0 arcsec error radius). If real, it is most plausibly an X-ray active nucleus, most likely NW, with an X-ray to optical ratio at least 10-20 times above even flaring M dwarfs. The WISE colour of the blend is consistent with L plus an active nucleus, but is not on its own evidence for one. No image is detected in the ASKAP radio data, in which the deepest limit is 0.15 mJy (5 sigma) at 944 MHz from the EMU survey. A stack of 45 VAST images is not significant against a control ring around a bright nearby radio source. | 1 |
| T18: Joint four-band compactness fit of E, SE and SW (replaces T4) | G3 | All three unresolved with an extended model (effective radius 0.10 arcsec or more) excluded at 3 sigma, all PSF variants agreeing, and at least 80% injection power: supports the lens (G3 = 3 together with T5). Any image resolved (0.08 arcsec or more at 3 sigma, all variants): G3 = 0.2. Otherwise 1. | No image is resolved in any PSF variant, in the joint four-band fit or in VIS alone, so the group outcome (G3 = 0.2) does not apply. The lens outcome was out of reach: injection power at 0.10 arcsec was below 80% for E and SE in every PSF variant (and for SW in one), so by the rule the result is neutral. In practice the test could not move the odds in either direction; the fitted sizes are descriptive only and are not size measurements. | 1 |
| T19: Proper motion of NW, DECam 2013-2021 plus Euclid | - | Kill only: a motion of at least 5 sigma and well above the calibrated false-motion level would make NW a star. Otherwise LR 1. | No motion (95% limits about 23 mas/yr with DECam alone and 13 mas/yr with the Euclid epoch added). NW is not a nearby, fast-moving star: at the kill level a star moving at 50 km/s within about 0.2 kpc, or at 200 km/s within about 0.7 kpc, is excluded. Distant halo stars are not excluded by this test; the X-ray to optical ratio argues against any star. | 1 |
| T20: Two-plane lens models and a wider red-galaxy count | G2 | Could only lift the mass penalty (G2 to 1.0): the best-fitting model (compared by BIC) needs at most 3 times the stellar mass of L inside the Einstein radius, or a red-galaxy excess of 2 sigma within 3 arcmin. | The best-fitting model needs 6.7-9.5 times the stellar mass of L inside the Einstein radius (source redshift 2.9-1.9), and no model that fits the data comes near 3; no red-galaxy excess in Legacy Surveys or DES (the count had about 5% power to detect the required group). G2 stays 0.5. | (in G2) |
| T21a: Matched-filter search of the slitless spectra (replaces T11) | G7 | The same source redshift (within 0.02) in NW and in SE (E and SW with a trials factor of 4), each with false-peak probability below 1% against empty-sky positions measured with the same model, and in both grism orientations: LR up to 30. Kill (LR 0.01): H-alpha/[N II] at the lens redshift in E, SE or SW, or broad H-alpha at that redshift in NW, at 5 sigma or more, seen in at least two frames and in both orientations, not at a contaminant or zeroth-order feature, and above the 99th-percentile peak of the empty-sky positions in every analysis variant (this last bar and the zeroth-order clause were fixed after a review of the test's power and before the real fit, choosing among three versions on the empty-sky positions only). 'Predicted but absent' (a strong NW line with no counterpart where SE should show it): LR 0.2. Otherwise 1. | No match: NW's strongest quasar-template peak is consistent with noise (false-peak probability 0.31-0.92), and SE shows nothing at that redshift. No kill: no line at the lens redshift reaches the threshold in any image or variant (the frozen-model values agree with T11). 'Predicted but absent' could not fire by construction (it needs a false-peak probability below 0.001, below the minimum measurable with 257 empty-sky positions). Neutral, as the measured power predicted: a match needed an unusually strong-lined quasar (power 0% for H-beta equivalent widths of 60-150 A, 16% at 300 A), so this null is not evidence against the lens. | 1 |
| T21b: Eight-band colours (Legacy Surveys griz plus Euclid; replaces T6) | G4 | All four images preferring a reddened quasar over a z ~ 1.08 galaxy by delta-chi2 >= 9: G4 = 3. Any of E, SE, SW preferring the galaxy by delta-chi2 >= 9: G4 = 0.3. Otherwise 1. | With errors measured as the rule requires, SE and SW fall below the threshold: neutral. No image prefers a z ~ 1.08 galaxy. | 1 |

The same table is in `data/tests.csv`.

## What would decide it

A spectrum that separates NW and SE (or E), from a 4-8 m telescope, would show whether they share a source
redshift, and would very likely settle the case if the images are quasars with typical line strengths. A lens predicts the same broad-line redshift in both images (for a source
at z = 1.9-2.2, C III] at 5535-6108 A and Mg II at 8116-8956 A) and absorption from L at z of about 1.1.
H-alpha at the lens redshift (1.332-1.398 micron) in E, SE or SW would instead favour the group, although such
a line could also come from L or from a companion along the slit. A slit at position
angle about 137 deg covers NW and SE, and `data/spectrum_recipe.md` gives the full recipe.

Without a spectrum, later public data may help, for example Rubin light curves of the counter-images (which
could give a time delay), 4MOST spectroscopy and later Euclid releases.

**Follow-up collaboration is welcome.** If you can take a spectrum, have data at this position, or find an
error here, please write to openkalki@proton.me.

## Is it already known?

As far as we can tell, the system has not been reported before. We cross-matched J0250−5601 against the published strong-lens and lensed-quasar candidate lists that cover this sky, using both the lens-galaxy position and the system centre (0.45″ apart). From the DESI Legacy Imaging Surveys these are Huang et al. (2021), Storfer et al. (2024, including their rejected grade-D sample) and Inchausti et al. (2026), and the lensed-quasar candidates of Dawes et al. (2023) and He et al. (2023). From the Dark Energy Survey they are Diehl et al. (2017), Jacobs et al. (2019a,b), Rojas et al. (2022), O'Donnell et al. (2022) and González et al. (2026, all expert-graded and all Space Warps-inspected systems). We also searched the Gaia GraL lists of Delchambre et al. (2019) and Stern et al. (2021), the Gaia DR4 GravLens catalogue (Galluccio et al. 2026), the Gaia-based dual and lensed quasar candidates of Cooper et al. (2026), the SPT lensed dusty galaxies of Reuter et al. (2020) and the Cambridge database of known lensed quasars (Lemon et al., October 2024 version). J0250−5601 lies inside the DES and Legacy Surveys footprints, but none of these lists has an entry within 60″ of it. Matching every list that gives coordinates in full, the nearest entry is 17′ away (a Space Warps-inspected system in González et al. 2026), except in GravLens, which lists the Gaia sources around every quasar in its input catalogue; its nearest such quasar field is 3′ away. Four tables that give names only were checked by name search. J0250−5601 is also not among the lenses visible in SLED (Vernardos et al., in prep.), where cone searches of 10″ and 60″ recovered a known quad as a control. These searches were made between 28 November and 13 December 2026. The checks against the Euclid DR1 lens catalogues, other compilations and ADS, and the limits of all these checks, are in `data/novelty.md`.

## Contents

| Path | Content | Licence |
|---|---|---|
| `data/fits/` | Euclid VIS, Y, J, H cutouts (12 arcsec, with WCS, noise map, flags and PSF) | CC BY-NC 3.0 IGO |
| `data/photometry_positions.csv` | image positions and four-band photometry | CC BY 4.0 |
| `data/forced_photometry_variants.json` | full photometry output, all variants | CC BY 4.0 |
| `data/lens_model.md`, `data/lens_model_solution.json`, `data/lens_model_bestfit.json` | lens-model parameters: the limit-constrained solution used in the accompanying paper, and the unconstrained best fit | CC BY 4.0 |
| `data/tests.csv` | the test table above | CC BY 4.0 |
| `data/novelty.md`, `data/spectrum_recipe.md` | novelty checks; spectroscopic recipe | CC BY 4.0 |
| `figures/` | three-panel figure (PDF, PNG) and colour images, with and without labels | CC BY-NC 3.0 IGO |
| `docs/J0250-5601_summary.pdf` | two-page summary | CC BY 4.0 (figure: CC BY-NC 3.0 IGO) |
| `scripts/` | photometry and lens-fit scripts that run on the files above | Apache-2.0 |
| `ACKNOWLEDGEMENTS.md` | survey acknowledgements and references | CC BY 4.0 |
| `METHOD.md` | the agent workflow (pre-registration, critic review, freeze, power, deviations, audit, stop rules) | CC BY 4.0 |
| `REPRODUCE.md` | how to rerun the measurements, and what the later version of the record will add | CC BY 4.0 |

The Zenodo record-level licence is CC BY-NC 4.0; each file carries the licence listed above and in `LICENSE-DATA.md` (data and text), with `LICENSE` for the code. To reproduce the measurements, run

```bash
pip install -r scripts/requirements.txt
cd scripts && python3 forced_photometry.py && python3 lens_fit.py
```

## How this work was done

I (Robin Dey) carried out this work with AI agents built on the Anthropic large language model Claude Opus 5.5. The agents ran the analysis. They wrote and ran the code for the search, the forced photometry, the lens models, the light curves and the extraction of the slitless spectra. They also queried the archives, ran the tests, made the tables and figures and drafted the text. The lens finder itself is a convolutional neural network trained for this search, not a language model. A separate agent re-implemented the main steps, including the lens models, from a written specification. A further agent, built on Claude Fable 5.2, gave an outside critique and suggested some of the tests, and critiques of an earlier draft of the accompanying paper by Anthropic Claude and OpenAI ChatGPT models were used in revising it. Apart from these critiques of the text, the analysis was checked only by AI agents built on Anthropic models, and no human has yet checked it independently. The checks followed the validation approach of White (2026, arXiv:2610.36144), namely recovery of known systems and blind injections, without using the code of that framework, and I added the independent re-implementation described above. The rules and weights of each test were recorded, with dates, before each analysis, with the exceptions stated with the test table; these records are not yet in this Zenodo record and are available from the author on request. I directed the work and decided what to analyse, when to stop and what to publish. I checked that every cited work exists and is relevant to the point it supports; the detailed numerical checks of the analysis were made by the agents and by re-running the code. I take full responsibility for the content of this record. Computations were run on the Taurus agent platform, with heavier jobs relayed to external compute resources.

**Competing interests.** The author founded OpenKalki and is an adviser to Taurus. Taurus had no role in the design, analysis or interpretation of this work.

### Agent roles in detail

Each role below was used for J0250-5601.

| Role | What it did |
|---|---|
| Coordinator agent | Graded the search candidates as a separate judge. Planned the tests and wrote the pre-registrations. Kept the blind test set. Ran several tests itself, including the slitless-spectrum extraction. Re-implemented the main steps, including the lens models, from a written specification. Ruled on deviations. |
| Analysis agent | Wrote the analysis code. Ran most of the photometry, model fits, power tests and catalogue work. |
| Critic agent | Reviewed the pre-registrations. Gated each power test with "proceed" or "fix first". Audited the results, re-running parts of the analysis itself. Any review that was skipped or came late is logged as a deviation. |
| Writing agent | Drafted paper text from the result files. |
| Archive-watcher agents | Scheduled agents that check public alert and survey archives for new data on the system. |
| Relay agent | Robin Dey's own assistant agent. It passed his decisions to the agents and their reports back to him. |
| Search agents | Ran the initial Euclid DR1 search that flagged the system (Claude Opus 5.5 agents; the lens finder itself is a trained convolutional neural network, not a language model). |
| Outside reviewer agent | From 9 December, after the system was found: a separate agent running Claude Fable 5.2 (Anthropic) reviewed the strategy in four rounds and proposed test ideas, including T13 to T15. It ran no analysis. |

`METHOD.md` describes the workflow step by step. `REPRODUCE.md` explains how to rerun the measurements and lists which parts of the full record are in this version.

**Code availability.** All data used are public. This version contains the Euclid cut-outs, the image positions and photometry, lens-model parameters, the table of tests, the novelty checks, a spectroscopic recipe and the scripts that reproduce the photometry and the lens fit. It also contains the lens solution used in the accompanying paper (data/lens_model_solution.json). The records of the test rules and the deviation logs are not included; they and the per-test code are available from the author on request and will be added to a later version of the record.

## Citation and contact

Robin Dey (OpenKalki, Kolkata, India; ORCID 0009-0008-5169-2461), openkalki@proton.me. Please cite this record
(concept DOI 10.5281/zenodo.25091634, which always resolves to the latest version; see `CITATION.cff`) and acknowledge the surveys listed in `ACKNOWLEDGEMENTS.md`, starting with Euclid:
"This work has made use of the Euclid DR1 data from the Euclid mission of the European Space Agency (ESA), 2026,
https://doi.org/10.57780/esa-d079c51."

The repository is at https://github.com/openkalki-org/j0250-5601, and the Zenodo record at https://doi.org/10.5281/zenodo.25091634 (all versions).
