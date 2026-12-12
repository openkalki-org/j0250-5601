# J0250-5601: a candidate quadruply imaged quasar in Euclid DR1

**Status as of 12 December 2026.** All planned tests are complete, and the system remains an open and unconfirmed candidate. The product of the likelihood ratios is 1.0, so P(lens) = 0.50 at even prior odds (0.20-0.80 for prior odds 0.25-4). The last two tests, a joint four-band compactness fit and a matched-filter search of the slitless spectra, were both neutral, as their measured power predicted.

J0250-5601 is a candidate gravitationally lensed quasar with four images, found in public Euclid DR1 imaging.
The system centre is at RA 42.64563 deg, Dec -56.02496 deg (ICRS), and the lens galaxy at RA 42.645406,
Dec -56.024977. Four compact red sources, NW, E, SE and SW, with I_E = 22.7-24.8, lie 1.20-1.69 arcsec from a red
galaxy L (I_E about 22.5, photometric redshift 1.08), and the widest pair (NW-SE) is 3.29 arcsec apart. The
system is not a confirmed lens. This record collects the data, measurements and tests so that others can check
the case and, ideally, settle it.

![J0250-5601 in Euclid DR1](figures/j0250_fig1.png)

*Euclid DR1, 5.2 arcsec square, with North up, East left and a 1 arcsec bar. (a) VIS. (b) H/Y/VIS colour
composite. (c) VIS minus a model of L. Yellow circles mark the candidate images, cyan marks the neighbouring
galaxy G5 and the cross marks the centre of L. Credit: ESA/Euclid/Euclid Consortium/NASA (CC BY-NC 3.0 IGO).*

## The case in brief

**For a lens.** The four sources sit where a lens would put them, and a simple lens model (an isothermal
ellipsoid with external shear, plus the neighbour G5) reproduces their positions. Their Euclid colours agree
within the errors once L's light is removed. An eROSITA X-ray source (1eRASS J025035.1-560129) lies on the
system. It is an X-ray active nucleus, most likely NW, with an X-ray to optical ratio at least 10-20 times above
even flaring M dwarfs. The brightest image, NW, faded by 0.6-0.8 mag and recovered between 2013 and 2021, as quasars
do. NW shows no proper motion, so it is not a nearby, fast-moving star.

**Against a lens.** The lens model is strained. It works only with G5 included and only at the edge of
plausibility limits set in advance, and NW is about twice as bright as the model predicts. The mass needed
inside the Einstein radius (about 1.4 arcsec) is about 7-10 times the stellar mass of L for the source redshifts
the model allows, so L would have to sit in a massive group, yet galaxy counts show no clear group. The images
are also very red for quasars.

**The alternative.** A compact group of galaxies at z of about 1.08, with NW an active nucleus and E, SE and SW
compact members, explains the red colours, the large mass and the strained model. However, it is harder to
reconcile with the matching colours of the four sources and with NW's photometric redshift, which disfavours z = 1.08.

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

The product of 1.0 gives P(lens) = 0.50 at even prior odds, 0.20-0.80 for prior odds 0.25-4, and 0.25-0.82 across the most extreme readings of individual tests that a reviewer would defend.

Tests that share data or ask the same question are grouped, and each group contributes one likelihood ratio (LR, lens versus the alternative). LR 1 means the test does not move the odds. A dash means the test carries no weight of its own or feeds another group.

| Test | Group | Rule fixed before the test | Result | LR |
|---|---|---|---|---|
| R: Blind reliability test of the lens-model verdict | G1 | The automated lens-model check was scored in a sealed blind test of 54 items (simulated quads, real non-lenses, simulated compact groups, faulty inputs, and this system re-cut). Its pass rate on lenses versus non-lenses sets the weight of its verdict. | Passed 16 of 18 simulated quads and 4 of 30 non-lenses; passed 3 of 7 known Euclid quads. Its verdict on this system changes between cut-outs of the same data (implausible on the blind re-cut). | 2.0 |
| M: Mass budget and environment | G2 | If the lens model needs much more mass than the stars of L supply, a real galaxy group must be present; a galaxy overdensity at the lens redshift below 2 sigma within 60 arcsec counts against the lens. | Mass inside the Einstein radius is 8.7 times the stellar mass at source redshift 2 (18 at NW's photometric redshift); galaxies at z ~ 1.08 show only a 1.2 sigma overdensity within 60 arcsec. | 0.5 |
| T1: Archive search | - | Any existing spectrum covering two images, or HST/JWST/adaptive-optics imaging, would be analysed under its own written plan. | No ground-based, HST or JWST spectrum or high-resolution image in the ESO, NOIRLab, MAST, Gemini or ALMA archives; DESI does not cover the field. | - |
| T2: Broad H-alpha at the lens redshift in NW (catalogue 1D spectrum) | G7 | A broad line at 5 sigma would kill the lens reading; a 3 sigma equivalent-width limit below 150 A would support it. | No line; the limit is not deep enough at the red end. The public 1D spectrum is mostly light from neighbours. Superseded by T11. | - (superseded) |
| T3: Narrow H-alpha at the lens redshift in E and SE (catalogue 1D spectrum) | G7 | A narrow line at 5 sigma would favour the group reading. | Not possible with the blended 1D spectrum. Superseded by T11. | - (superseded) |
| T4: Compactness of E, SE and SW (VIS) | G3 | All three unresolved (2 sigma effective-radius limit below 0.05 arcsec) supports the lens; any image resolved above 0.08 arcsec at 3 sigma supports the group. | Unresolved, but the limit is 0.04 arcsec with a star-based PSF and 0.056-0.059 arcsec with NW as the PSF; the variants disagree, so neutral. Replaced by T18. | 1 (replaced by T18) |
| T5: Chance-alignment rate | G3 | Counts only if T4 supports the lens: the expected number of such chance line-ups in all of DR1 must be below 0.05. | Far below one expected in all of DR1, but not counted because compactness is unsettled. | (in G3) |
| T6: Euclid colours and NW photometric redshift | G4 | Lens supported if all four colours agree within 0.3 mag (one image may have a smooth colour slope) and NW's photometric redshift lies at least 50% in the lens-model windows; group supported if any colour differs by more than 0.4 mag or NW prefers the lens redshift. | Colours agree within the errors (one pair just over 0.3 mag); NW disfavours the lens redshift (probability at most 3%) but does not land in the lens windows; model-limited. Superseded by T21b. | 1 (superseded by T21b) |
| T7: Lensed host-galaxy arc | G5 | A residual correlated with the predicted arc at p < 0.01 in VIS (same sign in H) supports the lens; p > 0.1 in both bands weakly supports the group. | Correlation in both bands at p = 0.1-0.19: neutral. The test is weak by construction. | 1 |
| T8: Time delay from DECam light curves | G6 | A cross-correlation peak with the counter-images lagging NW by 0-400 days supports the lens; weak by design. | A nominal +60 day peak in r+z (p = 0.05) driven by near-simultaneous epochs; absent with all bands. Neutral. | 1 |
| T9: Galaxy overdensity at the lens redshift (Euclid photometric redshifts) | G2 | Part of the mass-budget group: an excess of at least 2 sigma within 60 arcsec would remove the mass penalty. | 1.2 sigma within 60 arcsec; penalty stays. | (in G2) |
| T10: Prior odds | prior | Expected number of comparable quads in DR1 from forecasts, compared with the impostor rate. | About 1-7 such quads expected in DR1; even prior odds are reasonable, though the impostor rate is not measured. | prior odds 1 |
| T11: Per-image Euclid slitless spectra | G7 | The same line(s) in two images at a redshift other than the lens redshift supports the lens (up to LR 100-300); a lens-redshift line in E, SE or SW, or broad H-alpha at the lens redshift in NW, kills it (LR 0.01); nothing at 5 sigma is neutral. | One visit only, one of its two exposures hit by scattered light from a bright star. No line at 5 sigma in any image or analysis variant; a strong-lined (rest equivalent width above ~230 A) type-1 quasar at the lens redshift is ruled out in NW. Neutral. Replaced by T21a. | 1 (replaced by T21a) |
| T12: Rubin alert monitoring | - | Monitoring only; no weight. | No alerts within 30 arcmin so far; monitoring continues. | - |
| T13: Tangential stretching of the faint images | - | Two of three faint images elongated tangentially (in both PSF variants) supports the lens (LR 1.5); radial or random elongation supports the group (LR 0.67). | Neutral. | 1 |
| T14: Robustness of an apparent co-variation of NW and the counter-images | - | Audit only: could downgrade an earlier claim that carried no weight. | Not robust across statistics and null models (p = 0.01-0.10); not evidence. | - |
| T15: Remaining archives and published rejected-candidate tables | - | A spectrum, if found, would be analysed under the T11 rules. | Nothing found. | - |
| T16: DECam difference imaging | G6 | Correlated variability with the counter-images lagging NW (p < 0.01) supports the lens (LR 3); no correlation while the test is shown to be powerful supports the group (LR 0.33). | NW varies at 11-14 sigma; the counter-images are 3-6 times fainter and undetectable at the predicted amplitude, so the test has no power. Neutral. | 1 |
| T17: Radio, mid-infrared and X-ray | - | Descriptive: an active nucleus is expected under both readings, so LR 1 by rule. | An eROSITA X-ray source lies on the system: an X-ray active nucleus, most likely NW, with an X-ray to optical ratio at least 10-20 times above even flaring M dwarfs. The WISE colour of the blend is consistent with L plus an active nucleus, but is not on its own evidence for one. No radio source at any of the image positions (EMU 5 sigma < 0.15 mJy at 944 MHz), so NW is likely radio-quiet if z is about 2 or more (single epoch; NW varies). A stack of 45 VAST images is not significant against a control ring around a bright nearby radio source. | 1 |
| T18: Joint four-band compactness fit of E, SE and SW (replaces T4) | G3 | All three unresolved with an extended model (effective radius 0.10 arcsec or more) excluded at 3 sigma, all PSF variants agreeing, and at least 80% injection power: supports the lens (G3 = 3 together with T5). Any image resolved (0.08 arcsec or more at 3 sigma, all variants): G3 = 0.2. Otherwise 1. | No image is resolved in any PSF variant, in the joint four-band fit or in VIS alone, so the group outcome (G3 = 0.2) does not apply. The lens outcome was out of reach: injection power at 0.10 arcsec was below 80% for E and SE in every PSF variant (and for SW in one), so by the rule the result is neutral. In practice the test could not move the odds in either direction; the fitted sizes are descriptive only and are not size measurements. | 1 |
| T19: Proper motion of NW, DECam 2013-2021 plus Euclid | - | Kill only: a motion of at least 5 sigma and well above the calibrated false-motion level would make NW a star. Otherwise LR 1. | No motion (95% limits about 23 mas/yr with DECam alone and 13 mas/yr with the Euclid epoch added). NW is not a nearby, fast-moving star: at the kill level a star moving at 50 km/s within about 0.2 kpc, or at 200 km/s within about 0.7 kpc, is excluded. Distant halo stars are not excluded by this test; the X-ray to optical ratio argues against any star. | 1 |
| T20: Two-plane lens models and a wider red-galaxy count | G2 | Could only lift the mass penalty (G2 to 1.0): the best-fitting model (compared by BIC) needs at most 3 times the stellar mass of L inside the Einstein radius, or a red-galaxy excess of 2 sigma within 3 arcmin. | The best-fitting model needs 6.7-9.5 times the stellar mass of L inside the Einstein radius (source redshift 2.9-1.9), and no model that fits the data comes near 3; no red-galaxy excess in Legacy Surveys or DES (the count had about 5% power to detect the required group). G2 stays 0.5. | (in G2) |
| T21a: Matched-filter search of the slitless spectra (replaces T11) | G7 | The same source redshift (within 0.02) in NW and in SE (E and SW with a trials factor of 4), each with false-peak probability below 1% against empty-sky positions measured with the same model, and in both grism orientations: LR up to 30. Kill (LR 0.01): H-alpha/[N II] at the lens redshift in E, SE or SW, or broad H-alpha at that redshift in NW, at 5 sigma or more, seen in at least two frames and in both orientations, not at a contaminant or zeroth-order feature, and above the 99th-percentile peak of the empty-sky positions in every analysis variant (this last bar and the zeroth-order clause were fixed after a review of the test's power and before the real fit, choosing among three versions on the empty-sky positions only). 'Predicted but absent' (a strong NW line with no counterpart where SE should show it): LR 0.2. Otherwise 1. | No match: NW's strongest quasar-template peak is consistent with noise (false-peak probability 0.31-0.92), and SE shows nothing at that redshift. No kill: no line at the lens redshift reaches the threshold in any image or variant (the frozen-model values agree with T11). 'Predicted but absent' could not fire by construction (it needs a false-peak probability below 0.001, below the minimum measurable with 257 empty-sky positions). Neutral, as the measured power predicted: a match needed an unusually strong-lined quasar (power 0% for H-beta equivalent widths of 60-150 A, 16% at 300 A), so this null is not evidence against the lens. | 1 |
| T21b: Eight-band colours (Legacy Surveys griz plus Euclid; replaces T6) | G4 | All four images preferring a reddened quasar over a z ~ 1.08 galaxy by delta-chi2 >= 9: G4 = 3. Any of E, SE, SW preferring the galaxy by delta-chi2 >= 9: G4 = 0.3. Otherwise 1. | With errors measured as the rule requires, SE and SW fall below the threshold: neutral. No image prefers a z ~ 1.08 galaxy. | 1 |

The same table is in `data/tests.csv`.

## What would decide it

One spectrum of NW and SE (or E) from a 4-8 m telescope would very likely settle the case if the images are
quasars with typical line strengths. A lens predicts the same broad-line redshift in both images (for a source
at z = 1.9-2.2, C III] at 5535-6108 A and Mg II at 8116-8956 A) and absorption from L at z of about 1.1.
H-alpha at the lens redshift (1.332-1.398 micron) in E, SE or SW would rule the lens out. A slit at position
angle about 137 deg covers NW and SE, and `data/spectrum_recipe.md` gives the full recipe.

Without a spectrum, later public data may help, for example Rubin light curves of the counter-images (which
could give a time delay), 4MOST spectroscopy and later Euclid releases.

**Follow-up collaboration is welcome.** If you can take a spectrum, have data at this position, or find an
error here, please write to openkalki@proton.me.

## Is it already known?

As far as we can tell, the system has not been reported before. We cross-matched J0250−5601 (both the lens-galaxy position, RA 42.645406, Dec -56.024977, and the system centre, RA 42.64563, Dec -56.02496) within 60″ against the published strong-lens candidate lists that cover this sky. From the DESI Legacy Imaging Surveys these are Huang et al. (2021), Storfer et al. (2024, including their rejected grade-D sample) and Inchausti et al. (2026), and the lensed-quasar candidates of Dawes et al. (2023) and He et al. (2023). From the Dark Energy Survey they are Diehl et al. (2017), Jacobs et al. (2019a,b), Rojas et al. (2022), O'Donnell et al. (2022) and González et al. (2026, all expert-graded and all Space Warps-inspected systems). We also searched the Gaia GraL lists of Delchambre et al. (2019) and Stern et al. (2021), the SPT lensed dusty galaxies of Reuter et al. (2020) and the Cambridge database of known lensed quasars (Lemon et al., October 2024 version). J0250−5601 lies inside the DES and Legacy Surveys footprints but appears in none of these lists, and the nearest entry in any of them is 17′ away. It is also not among the lenses visible in SLED (Vernardos et al., in prep.), where cone searches of 10″ and 60″ were made by hand on 11 Dec 2026, with a known quad recovered as a control. The checks against the Euclid DR1 lens catalogues, other compilations and ADS, and the limits of all these checks, are in `data/novelty.md`.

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
| `METHOD.md` | the agent workflow (pre-registration, critic review, freeze, power, deviations, audit, stop rules) | CC BY 4.0 |
| `REPRODUCE.md` | how to rerun the tests and check them against the hashed record | CC BY 4.0 |

See `LICENSE-DATA.md` (data and text) and `LICENSE` (code). To reproduce the measurements, run

```bash
pip install -r scripts/requirements.txt
cd scripts && python3 forced_photometry.py && python3 lens_fit.py
```

## How this work was done

Robin Dey directed this work and made every go/stop and publication decision. He checked the results and takes full responsibility for them, including any errors. The analysis was carried out by AI agents, which are tools, not authors. The agents used the language model Claude Opus 5.5 (Anthropic). They were coordinated on the Taurus multi-agent platform (https://taurusagents.com). The platform provided separate agents with their own workspace and memory, a separate critic agent, parallel and scheduled runs, and connections to remote compute servers. A coordinator agent planned the tests and wrote the rules for each one. An analysis agent ran the measurements. The critic agent reviewed the rule sets and audited the results. A writing agent drafted text, and scheduled agents watch the public archives. All these agents share one model family, so the critic is separate from the others but not independent of them. The initial search that flagged the system was run by a separate team of search agents set up by OpenKalki, also using Claude Opus 5.5; the lens finder itself is a convolutional neural network trained for this search, not a language model. From 9 December, after the system was found, the work had additional review by a separate agent running Claude Fable 5.2 (Anthropic), which proposed search strategies and test ideas, including three of the tests. Every analysis and test was run by agents using Claude Opus 5.5. Before each test, its rules were frozen with a SHA-256 hash. Later changes were logged as deviations before the step they changed. Heavier processing ran on remote Linux servers provided by OpenKalki. Only public archival data were used. The analysis scripts are ordinary Python programs. The agent workflow that ran them has only been tested on Taurus. It should also work on other orchestration systems with similar features, but we have not tried this.

**Competing interests.** R.D. is an adviser to Taurus. Taurus had no role in the design, analysis or interpretation of this work.

### Agent roles in detail

Each role below was used for J0250-5601.

| Role | What it did |
|---|---|
| Coordinator (ASTRA) | Graded the search candidates as a separate judge. Planned the tests and wrote the pre-registrations. Kept the blind test set. Ran several tests itself, including the slitless-spectrum extraction. Ruled on deviations. |
| Analysis agent (astra-orchestrator) | Wrote the analysis code. Ran most of the photometry, model fits, power tests and catalogue work. |
| Critic agent (astra-critic) | Reviewed the pre-registrations. Gated each power test with "proceed" or "fix first". Audited the results, re-running parts of the analysis itself. Any review that was skipped or came late is logged as a deviation. |
| Writing agent (astra-writer) | Drafted paper text from the result files. |
| Archive watchers (astra-watch) | Scheduled agents that check public alert and survey archives for new data on the system. |
| Relay agent (Kenny) | Robin Dey's own assistant agent. It passed his decisions to the agents and their reports back to him. |
| Search agents (OpenKalki) | Ran the initial Euclid DR1 search that flagged the system (Claude Opus 5.5 agents; the lens finder itself is a trained convolutional neural network, not a language model). |
| Outside reviewer agent | From 9 December, after the system was found: a separate agent running Claude Fable 5.2 (Anthropic) reviewed the strategy in four rounds and proposed test ideas, including T13 to T15. It ran no analysis. |

`METHOD.md` describes the workflow step by step. `REPRODUCE.md` explains how to rerun the tests and lists which parts of the full code and pre-registration pack are in this version.

The approach follows the validation approach of White (2026, arXiv:2610.36144), with rules fixed before each test (exceptions disclosed), checks by a separate agent and the reporting of negative results.

**Code availability.** This version contains the scripts that reproduce the photometry and the lens fit, with METHOD.md and REPRODUCE.md. The pre-registrations, deviation logs and per-test code will be released as a new version of the same Zenodo record. For redacted files, that version will give the hashes of the originals, and the originals are available from the author for checking.

## Citation and contact

Robin Dey (OpenKalki, Kolkata, India; ORCID 0009-0008-5169-2461), openkalki@proton.me. Please cite this record
(doi:10.5281/zenodo.25091635; see `CITATION.cff`) and acknowledge the surveys listed in `ACKNOWLEDGEMENTS.md`, starting with Euclid:
"This work has made use of the Euclid DR1 data from the Euclid mission of the European Space Agency (ESA), 2026,
https://doi.org/10.57780/esa-d079c51."

The repository is at https://github.com/openkalki-org/j0250-5601, and the Zenodo record at https://doi.org/10.5281/zenodo.25091635.
