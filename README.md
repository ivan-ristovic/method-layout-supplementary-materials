# Supplementary materials

Data and statistical results for **Optimizing Method Layout for AOT-Compiled JVM Applications**. Experimental setup and methodology are described in the paper.

| Folder | Contents |
| --- | --- |
| [random/](random/) | Measurements for 100 random layout seeds: Fop, PetClinic latency, and PetClinic throughput. Each experiment contains `data/<seed>/results.json`, `build_timings.csv`, and a summary `statistics.json`. PetClinic also includes extracted `startup.json` records. |
| [per_program/](per_program/) | One per-program results CSV per benchmark suite. Each row gives the measured value and unit, percentage of the same program’s BaselineOrder result, observation count, and within-configuration geometric standard deviation (blank for one observation). The separate [DaCapo method-order computation time CSV](per_program/dacapo/method_order_computation_time.csv) reports percentages relative to each program’s BaselineOrder build in that experiment. |
| [data/](data/) | Main evaluation measurements for DaCapo, Scala DaCapo, Renaissance, and Barista. Contains 344 benchmark/layout/measurement-mode files and 8,800 TTFR launch files. |
| [statistical_significance/](statistical_significance/) | Pairwise comparison results at `<suite>/<metric>/statistics.json`: p-values, counts, and lists of significant and nonsignificant pairs. |
| [stability/](stability/) | One `statistics.json` per suite, containing mean, median, relative standard deviation, and RMAD for each benchmark/layout configuration. Barista latency and throughput are separate sections. |

## Reading the results

- **Random experiments:** [seeds.txt](random/seeds.txt) lists the 100 seeds in generation order, obtained from 100 calls to Java `Random.nextInt()` with the generator initialized using `new Random(42)`. Each seed identifies a data directory. RMAD is calculated across the 100 seed-specific values. Performance summaries include both means and medians; the paper uses the `avg_*` results. Memory values are p99; TTFR has one measurement per seed and experiment.
- Each random experiment has a `build_timings.csv` with one final image build per seed, ordered as in `random/seeds.txt`. `source_log` is the path inside the original `fop.zip` or `petclinic.zip` archive. The `total_image_build_time_s` column gives the duration in whole seconds. Each row includes the original `Finished generating` line from `build-opt.log`. PetClinic latency and throughput use separate builds.
- In each random experiment's `statistics.json`, `total_image_build_time_s` summarizes the 100 builds. The mean and median are in seconds. `stdev(%)` is 100 times the sample standard deviation divided by the mean. `RMAD(%)` is 100 times the unscaled median absolute deviation divided by the median.
- **Statistical significance:** Reports contain all 28 pairs of eight layouts. The paper discusses the eight static–profile-guided pairs. Tests use benchmark-level log ratios within each suite, exact two-sided Wilcoxon signed-rank tests, and p < 0.05 without Holm correction. “Do not differ” means no statistically significant difference was detected.
- **Metric summaries:** Execution time, throughput, and TTFR use arithmetic means; latency uses the arithmetic mean of iteration-level p99 values. Total RSS and code-section RSS use p99. The report key `avg` also contains the RSS comparisons; it does not mean RSS was averaged.
- Each file at `per_program/<suite>/build_timings.csv` gives the original log path and the two log lines used to calculate method laying-out time and total image build time. Standalone timings come from the ST and MT build logs. Barista timings come from the build reused for all 100 TTFR launches. Each configuration contributes one build.
- **Barista memory:** The main evaluation uses throughput runs for both total RSS and code-section RSS. Random-seed memory results quoted in the paper use throughput runs. Both measurement modes are included.
- **Stability:** RMAD is calculated over 100 retained measurements per configuration, rather than across seeds. All 344 execution-time, latency, and throughput configurations have RMAD below 3%. The highest RMAD is 2.91%, for Micronaut Hello World latency with OrderByEdges.

Single-threaded and multi-threaded programs are combined within each suite. Measurement units are recorded in the source JSON files.

## Algorithm names

Dataset names `OrderByMethodName`, `OrderByMethodNameAndSemantics`, `Random`, and `RandomOnePerPage` correspond to the paper’s **OrderByName**, **OrderByNameAndReachability**, **BaselineOrder**, and **WorstCaseOrder**, respectively. Profile-guided algorithm names are unchanged.
