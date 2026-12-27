# Supplementary materials

Data and statistical results for **Optimizing Method Layout for AOT-Compiled JVM Applications**. Experimental setup and methodology are described in the paper.

## Evaluation datasets

[default-ee/](default-ee/) and [pgo-ee/](pgo-ee/) use the same directory structure for the four primary suites. The default build includes the two static layouts and both reference layouts. The PGO build adds four profile-guided layouts.

| Configuration | Layouts | Execution, latency and throughput files | TTFR launch files | Pairs per test report |
| --- | ---: | ---: | ---: | ---: |
| [default-ee](default-ee/) | 4 | 172 | 4,400 | 6 |
| [pgo-ee](pgo-ee/) | 8 | 344 | 8,800 | 28 |

Each configuration contains the following directories.

| Directory | Contents |
| --- | --- |
| `data/` | Redacted results.json files grouped by suite, measurement mode where applicable, layout and program. TTFR has one subdirectory per launch. |
| `per_program/` | Each suite has results.csv with values, units, percentages of BaselineOrder, observation counts and within-configuration geometric standard deviations. A blank GSD indicates one observation. Each suite also has build_timings.csv. |
| `stability/` | Each suite has statistics.json with means, medians, relative sample standard deviations and RMADs for execution time or Barista latency and throughput. |
| `statistical_significance/` | Each suite or Barista measurement mode has a statistics.json file per metric with pairwise p-values and counts. |

The separate [DaCapo method-order computation time experiment](pgo-ee/per_program/dacapo/method_order_computation_time.csv) is available only for PGO. Its baseline is the BaselineOrder build from that experiment.

The [random seed experiments](random/) cover Fop, PetClinic latency and PetClinic throughput. Each experiment contains `data/<seed>/results.json`, `build_timings.csv` and `statistics.json`. PetClinic also includes extracted `startup.json` records. The [Jasper results](jasper/) cover the two cloud-native macrobenchmarks.

## Reading the results

- **Random experiments:** [seeds.txt](random/seeds.txt) lists the 100 seeds in generation order, obtained from 100 calls to Java `Random.nextInt()` with the generator initialized using `new Random(42)`. Each seed identifies a data directory. RMAD is calculated across the 100 seed-specific values. Performance summaries include both means and medians; the paper uses the `avg_*` results. Memory values are p99; TTFR has one measurement per seed and experiment.
- Each random experiment has a `build_timings.csv` with one final image build per seed, ordered as in `random/seeds.txt`. `source_log` is the path inside the original `fop.zip` or `petclinic.zip` archive. The `total_image_build_time_s` column gives the duration in whole seconds. Each row includes the original `Finished generating` line from `build-opt.log`. PetClinic latency and throughput use separate builds.
- In each random experiment's `statistics.json`, `total_image_build_time_s` summarizes the 100 builds. The mean and median are in seconds. `stdev(%)` is 100 times the sample standard deviation divided by the mean. `RMAD(%)` is 100 times the unscaled median absolute deviation divided by the median.
- **Statistical significance:** Reports cover every pair of layouts within each configuration. The paper compares the two static layouts under default-ee and the eight static–profile-guided pairs under pgo-ee. Tests use benchmark-level log ratios within each suite, exact two-sided Wilcoxon signed-rank tests, and p < 0.05 without Holm correction. “Do not differ” means no statistically significant difference was detected.
- **Metric summaries:** Execution time, throughput, and TTFR use arithmetic means; latency uses the arithmetic mean of iteration-level p99 values. Total RSS and code-section RSS use p99. The report key `avg` also contains the RSS comparisons; it does not mean RSS was averaged.
- Each file at `<configuration>/per_program/<suite>/build_timings.csv` gives the original log path and the two log lines used to calculate method laying-out time and total image build time. Standalone timings come from the ST and MT build logs. Barista timings come from the build reused for all 100 TTFR launches. Each configuration contributes one build.
- **Barista memory:** The main evaluation uses throughput runs for both total RSS and code-section RSS. Random-seed memory results quoted in the paper use throughput runs. Both measurement modes are included.
- **Stability (pgo-ee)** RMAD is calculated over 100 retained measurements per configuration, rather than across seeds. All 344 execution-time, latency, and throughput configurations have RMAD below 3%. The highest RMAD is 2.91%, for Micronaut Hello World latency with OrderByEdges.
- **Stability (default-ee)** Two of 172 configurations exceeded 3% RMAD. Both measured quarkus-tika latency, with 3.92% for OrderByName and 3.80% for OrderByNameAndReachability.

The default-ee vanilla-hello-world BaselineOrder latency results use rerun 1798391344. The original and replacement runs had mean p99 latencies of 1.2739 and 1.2781 ms and RMADs of 3.15% and 2.33%, respectively. The two static layouts use rerun 1798320128 for micronaut-similarity throughput. The analyses use the replacement observations only.

Single-threaded and multi-threaded programs are combined within each suite. Measurement units are recorded in the source JSON files.

## Algorithm names

Dataset names `OrderByMethodName`, `OrderByMethodNameAndSemantics`, `Random`, and `RandomOnePerPage` correspond to the paper’s **OrderByName**, **OrderByNameAndReachability**, **BaselineOrder**, and **WorstCaseOrder**, respectively. Profile-guided algorithm names are unchanged.
