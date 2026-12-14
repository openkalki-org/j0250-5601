# METHOD: how the J0250-5601 tests were run

This file describes the *process* that produced the results in this record, so that others can reuse it or audit it. Robin Dey directed the work and made the decisions to start, stop and publish. AI agents (see README, "How this work was done") did the planning, coding, analysis and checking described below.

## 1. The question and the two readings
- **L (lens).** One background quasar, lensed into four images by the red galaxy L at z ≈ 1.08.
- **G (group or impostor).** A compact group at the lens redshift, with NW an AGN member and E, SE and SW compact member galaxies.

Every test states what L predicts and what G predicts before it is run. Some later tests re-analyse data already used by earlier tests, and for those the rules were written before the re-analysis (see README).

## 2. The workflow for each test

```
draft pre-registration  ->  critic review  ->  fixes  ->  FREEZE (SHA-256)  ->  power test on fakes/controls
      ->  critic gate (proceed / fix first)  ->  real run  ->  result file (hashed)  ->  critic audit  ->  LR enters the product
```

1. **Pre-registration.** For each test, a text file fixes the data and the method, the statistic, and what L and G each predict. It also sets the threshold for each outcome ("supports L", "neutral", "supports G", "kill") and the likelihood ratio (LR) that each outcome earns, with a cap. Any facts already known that overlap the test are flagged so that they are not counted twice.
2. **Critic review.** A separate critic agent reads the draft and lists problems by severity, for example a kill rule with too little power, a threshold that cannot be reached, or double counting. The author fixes them, or answers them in writing.
3. **Freeze.** The file is hashed (SHA-256) and the hash is recorded *before* the test is run (for a re-analysis of data already used, before the re-analysis). Later pre-registration versions are new files with new hashes, and frozen files are never edited.
4. **Power first.** Where a test needs it, the same pipeline is first run on injected fakes or on control objects (for example, field quasars, blank sky, or injected point sources and small galaxies). This shows whether the test *can* tell L from G. If the measured power for an outcome is below the threshold stated in the pre-registration, that outcome cannot be claimed and counts as neutral (LR = 1), whatever the real data show.
5. **Critic gate.** The critic reviews the power report, then rules "proceed" or "fix first".
6. **Real run.** The frozen code runs on the real data. The result file states the outcome and the LR, and it is hashed.
7. **Deviations.** Any change to a frozen rule or to the code is written down as a labelled, timestamped deviation *before* the step it changes, and no deviation is applied silently. Examples are a bug fix, a different noise model and a review step that was skipped. Where a run had already happened, both the old and the new outcome are reported.
8. **Critic audit.** The critic re-checks the result, often by re-running part of it with its own code, and agrees or disagrees with the LR. Disagreements are recorded, together with the ruling on which LR enters the product and why.

## 3. How the likelihood ratios combine
- The tests are grouped into **independence groups**, so that two tests measuring the same thing (for example compactness and colour rarity) give one factor between them. Each group has a fixed LR rule and a cap, and most caps are between 2 and 5.
- **Posterior odds = prior odds × product of the group LRs**, and P(lens) = odds / (1 + odds).
- The prior odds are uncertain (test T10): there is no Euclid-specific forecast, and the impostor rate is not measured. Results are quoted at even prior odds as the reference case, and also for prior odds of 0.25 and 4.
- Evidence that both readings predict gets LR = 1. For example, "there is an AGN here" is true under both L and G, so radio, X-ray and mid-infrared detections of an AGN do not move the odds.

## 4. Stop rules (fixed before the final batch)
- **Confirmed** if P ≥ 0.99 at even prior odds and P ≥ 0.95 at prior odds 0.25.
- **Killed** if P ≤ 0.05 at even prior odds and P ≤ 0.2 at prior odds 4, or if any single result reaches the kill level (LR ≤ 0.01).
- **Otherwise open.** The record states the fixed posterior and the one observation that would settle the question. Active testing stops when the final pre-registered batch is done.
- **Re-opening.** New tests are added only if they are pre-registered as two-sided, with their LRs stated before the data, and their power is measured and reviewed by the critic before the real run. (Some of the final tests turned out to have little power; their outcomes are reported as neutral.) The case re-opens automatically, under a new pre-registration, if new public data appear, such as a spectrum of any image, new imaging epochs or a new survey release covering the position. Scheduled watcher agents check the public archives for such data.

## 5. Roles
| Role | Job in this workflow |
|---|---|
| Author (human) | Chooses what to test, adopts or rejects every rule and stop rule, and approves anything made public |
| Coordinator agent | Drafts the pre-registrations, freezes and hashes them, keeps blind sets, runs some tests and rules on deviations |
| Analysis agent | Writes and runs the code, including the power tests and the real runs |
| Critic agent | Reviews pre-registrations, gates on power, and audits results |
| Watcher agents | Run scheduled archive checks after the active tests stop |

All the agents use the same model family, so the critic is a *separate* checker but not an independent one in the sense of model diversity. A human reader should treat its agreement as a consistency check rather than as outside review.

## 6. What to reuse
To apply the method to another candidate, keep two rules. Fix the LR rules before the data, and log deviations before the step they change. The test-rule records and deviation logs, and the per-test code, are available from the author on request and will be added to a later version of this record (see `REPRODUCE.md`).

The analysis scripts are ordinary Python programs. The agent workflow that ran them has only been tested on Taurus, and although it should also work on other orchestration systems with similar features, we have not tried this.
