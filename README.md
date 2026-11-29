# The Value of Adaptive Verification in Budget-Constrained Prediction Risk Monitoring

> **Complete archive:** Download and extract ESWA-prediction-risk-complete.zip for all simulation scripts, empirical replay data, 34 LaTeX manuscript sources, vector figures, and compiled PDFs (Article + Technical Supplement).


This archive accompanies the article "The Value of Adaptive Verification in Budget-Constrained Prediction Risk Monitoring" by Kehan Wang and Zhenzhang Li. It includes the manuscript, vector figures, proofs, numerical experiments and analysis inputs for both recording studies. The wearable inputs contain every 10 Hz triaxial acceleration used from the 61 HAPT sessions. The Pasadena inputs contain 118 waveform pairs at CI.PASC.00, including 68 held-out earthquake and prior-day pairs.

## Read the article

Open `ESWA-prediction-risk.pdf` for the 30-page article (including references) and the 56-page Technical Supplement (Appendices A--G, 86 pages total) in one file. Pre-generated cross-linked reading copies are also included in `reading/Article.pdf` (30 pages) and `reading/Technical-supplement.pdf` (56 pages); they can be regenerated via `python reading/split_reading.py ESWA-prediction-risk.pdf reading` with pypdf and PyMuPDF installed. Keep the two resulting PDFs together.

The article gives the main delay bound in Section 3 and the fixed-sleep rule in Section 4. Section 5 considers the timing of a fixed number of purchases. Section 6 reports the simulations, the wearable activity replay and the retrospective single-station study.

The wearable frontier fits the error tolerance and likelihoods on 14 official training participants, selects operating points on seven separate official training participants, and evaluates the selected schedules on the nine official test participants. Across the 869 calibration candidates, the archive gives the standing purchase count, standing bouts notified, walking time summed in 50 Hz clock ticks and walking notices on each split. It identifies the family-specific and joint calibration frontiers and the fastest schedule under both caps in each of 20 operating conditions. Run `python -B -m verification.eswa_hapt_frontier --output hapt-frontier.json` to recompute the table from the sensor arrays. The supporting 21-participant analyses in the supplement use the same test participants with their own fitted tolerances. The Pasadena decomposition is in `pooled_five_percent_paired_coverage` and the individual cases in `cohorts.*.five_percent_events` in `verification/eswa_pasadena_operating.json`. Its pooled interval refits the historical cutoffs while resampling event weeks.

The 39.6-second miss-price crossover compares the frozen `periodic` and `prior_matched_feedback` policies in `verification/eswa_quota_decision.json`. At zero premature-notice price, divide their difference in mean waits by the difference in fresh-notice probabilities (periodic minus feedback in both cases).

## Reproduce the budget comparisons

From the extracted root, run `python -B reproduce.py`. This regenerates the finite-record checks, conditional-envelope example, rational quota bounds, original jointly calibrated simulations and wearable cost curve. It also redraws the persistence figure from the archived eight-fit results. Add `--replays` to reconstruct both recording studies from the supplied inputs, and `--persistence` to refit and retest every point on the persistence grid. Both switches can be used together. Output goes to `reproduced/`, or to the directory selected with `--output-dir PATH`. Each option runs locally on a CPU.

The joint calibration uses 32,768 independent 2,000-round nominal streams to fit verification use, another 50,000 to fit first-notice probability, and 50,000 paired test paths per data-generating process. Its data-generating laws, seeds, fitted parameters, test uncertainties and both change clocks are in `verification/eswa_joint_matching.json`. The quota-slack calculation uses exact rational arithmetic and records its upward-rounded numerical bounds. The marginal-risk example uses an independent rational finite-state recurrence for all three processes.

For the persistence grid, eight independent calibration and test runs each cover seven correlation values and two budgets. The test trajectories couple the schedules on the physical clock. The paired intervals quantify variation across those eight fitted designs. The four columns of each archived policy row give test verification use, background notification rate, capped wait and fresh coverage. To use more or fewer local CPU workers, call `python -B -m verification.eswa_persistence --workers 2 --output persistence.json` directly. On the reference machine the full grid took about 2 min 33 s with three CPU workers. Separate output files allow the calibration results and the redraw to be checked independently.

## Build the article

From the extracted root, change to `manuscript/eswa/` and run `tectonic paper.tex`. XeLaTeX, BibTeX and two further runs of XeLaTeX also build the article. The Elsevier document class, bibliography style and figure files are included. The Windows build uses Times New Roman and Arial if installed. On other platforms the source permits the default TeX fonts.

## Reproduce the numerical results

Run commands from the extracted root unless a different directory is named. The tested environment uses Python 3.11, NumPy 1.26.4, SciPy 1.11.4, Numba 0.59.0, mpmath 1.3.0 and Matplotlib 3.8.0. All experiments run on a CPU. To install these versions in an existing Python environment, use `python -m pip install -r theory-companion/requirements.txt`.

```text
python -B verification/eswa_first_order_record.py
python -B verification/eswa_weighted_converse.py
python -B verification/eswa_exogenous_projection.py
python -B verification/eswa_multinomial_history.py --output multinomial-rerun.json
python -B -m verification.eswa_critical_practical --output critical-rerun.json
python -B -m verification.eswa_timing_ablation --output timing-rerun.json
python -B -m verification.eswa_common_schedule --output common-schedule-rerun.json
python -B -m verification.eswa_alarm_scale --output scale-rerun.json
python -B -m verification.eswa_family_stress --output family-rerun.json
python -B -m verification.eswa_history_sensitivity --output history-rerun.json
python -B -m verification.eswa_gap_control --output gap-rerun.json
python -B verification/eswa_quota_decision.py --output quota-rerun.json --timings quota-times.json
python -B verification/eswa_quota_value.py --output quota-value-rerun.json
python -B -m verification.eswa_quota_transfer --output quota-transfer-rerun.json
python -B verification/eswa_quota_sensitivity.py --output quota-sensitivity-rerun.json --figure quota-sensitivity-rerun.pdf
```

The first program enumerates the fixed-date reference and common restart weights used in the first-order proof, including records that stop on a skipped round or before the chosen change. The next two programs print exact finite-record checks of the likelihood identities, including projection over hidden policy randomization. A finite example checks that the independent-date likelihood uses only dates through its reference horizon, even on a skip run extending beyond that horizon. The critical-budget experiment reports all-prefix spending bounds, policy comparisons, finite-horizon threshold fits and comparisons on a shared purchase schedule. The timing ablation compares matched depth recovery, purchase clocks and alarms, and evaluates conditional delay at reachable states. The alarm-scale calculation follows a single sparse-budget sequence and uses separate path samples for fitting and checking the two finite-threshold background rates. It also reconstructs eight prechange histories from the timing-ablation results to evaluate the 0.10 allocation. The family stress test keeps the two-candidate monitor fixed and varies the true synthetic mark law. The history experiment uses independent binomial histories, reports all 81 settings and includes three designs with equal one-mark information. The gap experiment generates continuous bounded losses and binary Markov paths on a shared physical clock. The fixed-quota program integrates all onsets and purchased words, optimizes fixed calendars and evaluates the two-rule matched mixture. The sensitivity calculation varies onset priors, risk, quota, permitted advances and background target. Its short-block calculation uses exact rational arithmetic. The 120-round calculation recomputes the globally optimal fixed calendar for each prior and fits feedback to the same prechange notification probability.

The thirty-second comparison repeats the periodic and six-opportunity confirmation schedules across a block reset. It uses the later instrument's design, verifies both implementations on all 4,096 paid words, and sums rational probabilities for every onset at a reference maturity. The same input settings as the one-block comparison give a distinct observation window. Its output includes mean waiting times, purchases and notification probabilities for all 120 onsets.

The common-schedule comparison uses one continuing purchase sequence per path and compares two alarm scores at a shared finite-horizon calibration target. The independent fits, holdout notice counts, nominal purchase counts and paired changed-path waits are in `verification/eswa_common_schedule.json`.

Each experiment has a corresponding results file in `verification/`. Smaller calculations for finite change families and historical bounds are included there. The recursions and simulation data for the asymptotic comparisons and the six-panel all-safe figure are in `theory-companion/`. From that directory, `python -B reproduce.py check` runs the short checks. For the finite worst-history comparison, `python -B reproduce.py critical --paths 0 --output critical-check.json` recomputes the seven threshold levels at each of three nominal risks. The late-sleep calculation counts purchases and skips starting on the change date. The companion readme gives the paper-scale commands.

The decision-cost calculation reoptimizes both schedule classes for each pair of miss and early-notice prices. It also evaluates the periodic endpoint at the smallest feasible pre-onset notice rate. It includes exact small-block tests, integer bounds on the posterior grid, and a common 2.10% pre-onset cap. The tabulated costs are in seconds.

The multinomial-history command checks the finite-alphabet confidence argument with exact count-vector enumeration and reproduces the Bernoulli endpoint budgets. The example probabilities and training sizes are in its JSON. The archived quota decision, quota value and sensitivity results contain the exact fixed-calendar objectives, search information and numerical bounds for each posterior comparison. The corresponding programs reconstruct them from the model specification.

## Replay wearable motion and evaluate the waiting coefficient

~~~text
python -B verification/eswa_hapt_replay.py --output hapt-rerun.json
python -B verification/eswa_hapt_ladder.py --source hapt-rerun.json --output hapt-ladder-rerun.json
python -B verification/plot_eswa_wearable_subjects.py --data hapt-rerun.json
~~~

The first command uses the original participant split, estimates scores and calibration parameters on the 21 training participants and yields paired outcomes on the nine test participants. It reconstructs the onset-aligned, five-second lead-in and uninterrupted recordings with repeated notices. The second command uses one million changed paths per threshold and marginal-law setting, computes run lengths, escape probabilities and transferred costs, and compares the recorded standing and walking errors with permutations that preserve each bout's error count. The compact input, source attribution and instructions to rebuild it from the public recording archive are in [the wearable data notes](experiments/data/hapt/README.md).

## Replay the Pasadena data

```text
python -B verification/eswa_pasadena_replay.py --bootstrap --output pasadena-replay.json --reference verification/seismic_reference_resampling.json
python -B verification/pasadena_calendars.py --data-root experiments/data --output pasadena-calendars.json
python -B -m verification.eswa_pasadena_clock_checks
python -B -m verification.eswa_pasadena_decision --data-root experiments/data --output decision-rerun.json
python -B verification/eswa_pasadena_pooled.py --output pooled-rerun.json
python -B -m verification.eswa_pasadena_input --output input-rerun.json
python -B -m verification.eswa_pasadena_posterior --output posterior-station-rerun.json
python -B -m verification.eswa_pasadena_operating --output operating-rerun.json
python -B verification/eswa_pasadena_catalog.py --output catalog-rerun.json
```

The decision analysis replays fixed UTC at three historical block targets, reconstructs the development-selected calendar, and gives the paired event-deletion ranges and the paid error sequences in the June and August cases. The operating analysis adds the 1% target, notice burden per hour of observed background, credit through equal purchase ranks, and joint resampling after that adjustment. The station replay reports a fresh-notice probability for each event by integrating the same block ties as the capped wait. These probabilities count a new notice in the half-open interval from P to P + 30 seconds. The catalog command reproduces the reported magnitude, depth and epicentral distance from the archived fields. Its optional --refresh-magnitudes reads the original SCEDC request URLs to update catalog magnitudes.

The forecast-trigger analysis advances requests on high predictions using only horizontal measurements already available at decision time. The percentile is fitted on training backgrounds separately by instrument and reused in 2026. The pooled fixed-UTC intervals use 65,536 bootstrap draws. Each draw carries the 2023–25 evaluation multiplicities onto the corresponding prior-day records used in the 2026 fit.

The three chronological directories under `experiments/data/` contain event IDs and picks, acquisition logs and compressed waveform pairs. Each pair contains a three-component earthquake recording and its same-clock recording one day earlier. The two instrument epochs have separate forecast fits. In 2026 the forecast, error tolerance, score increments and scheduling lag carry over from the later epoch. The 25 prior control records then determine that cohort's notification cutoffs. The original waveforms and analyst picks are available from the [Southern California Earthquake Data Center](https://doi.org/10.7909/C3WD3xH1).

The posterior transport command reconstructs the two model decision trees and reproduces their independent-model evaluation before applying them to the later station instrument. It retains the model cutoff and block tie probability. It integrates the scheduling lottery and the shared scheduling/alarm tie per block before combining the blocks in a recording. Its results use a different alarm calibration from the primary station replay.

The supplied arrays support the complete analysis offline. To query the live SCEDC catalog again, the optional acquisition program also requires ObsPy and Requests. Use a separate output directory for the new catalog snapshot. The original date ranges were 2021-01-01 through 2023-07-31, 2023-09-01 through 2025-12-31 and 2026-01-01 through 2026-10-31 (inclusive). The original requests and the decisions for each half-month are archived in each cohort's acquisition.csv.

~~~text
python experiments/seismic_deployment_download.py --start-date 2026-01-01 --end-date 2026-10-31 --output-dir station-download-2026
~~~

The replay integrates the block tie randomization. Its `historically_calibrated_fixed_utc` object gives the three evaluation cohorts and their pooled summary. The first cohort uses the historical development fit. To recover the 2026 event table, join `event_ids` and `event_picks_utc` to the two `utc.arms` arrays of `by_event_wait_seconds` in event order. Across the 68 events the mean capped waits are 24.35 and 23.19 seconds, with 16 faster, 48 tied and four slower under confirmation. Forty-six ties are joint 30-second misses.

The bootstrap uses 4,096 draws per later cohort (seeds 3297543 and 5871631). It resamples event weeks and, for the joint intervals, independently resamples historical control records to refit score cutoffs and tie probabilities. Averaging origins uses 120 alignments within each earthquake. The prescheduled comparisons fit a calendar on development cases or draw one from a training library before the block. The clock checks also reconstruct all purchases maturing in each half-open 30-second event window, including purchases after a notice, and count complete quarter-second forecasts on both sides of each pick. At fixed UTC, the 26, 25 and 17 event windows use 312/314, 300/300 and 204/207 purchases (periodic/confirmation). Counts agree in 65 of 68 windows; the pooled totals are 816 and 821.

## Redraw the figures

From the extracted root use the following commands. The quota and finite-budget plots read the archived numerical results. The event comparison reads paired gains and resampling intervals. The timing diagram reconstructs purchases directly for the first two chronological 2026 events and for the two largest gains. It integrates both tie outcomes. The final command is run inside `theory-companion/`.

```text
python -B -m verification.eswa_hapt_frontier_plot --output manuscript/eswa/figures/hapt-frontier.pdf
python -B -m verification.plot_eswa_hapt_calibration --output manuscript/eswa/figures/hapt-calibration-curves.pdf
python -B -m verification.eswa_wearable_tradeoff --figure manuscript/eswa/figures/wearable-cost-curve.pdf
python -B -m verification.eswa_persistence_plot --output manuscript/eswa/figures/persistence-results.pdf
python -B verification/plot_eswa_finite_delays.py --output manuscript/eswa/figures/finite-delays.pdf
python -B verification/plot_eswa_unknown_onset.py --output manuscript/eswa/figures/unknown-onset.pdf
python -B verification/eswa_quota_sensitivity.py --plot-only
python -B verification/plot_eswa_pasadena.py
python -B verification/plot_eswa_pasadena.py --operating-points
python -B verification/plot_eswa_pasadena_clock.py
python -B verification/plot_eswa_pasadena_rank.py
python -B -m verification.eswa_matched_resource_ablation --output matched-resource-ablation.json
python -B verification/eswa_hapt_robust_cooldown.py --output hapt-robust-cooldown.json
python -B verification/gen_fig1_3d.py --output manuscript/eswa/figures/decision-map.pdf
python -B verification/plot_eswa_decision_map.py
```

```text
python -B reproduce.py figure --output ../manuscript/eswa/figures/safe-delay-components.pdf
```

The optional quota timing report measures shared preparation, the fixed-calendar search and posterior policy design. The original three measurements are in `verification/eswa_quota_runtime.json`.

