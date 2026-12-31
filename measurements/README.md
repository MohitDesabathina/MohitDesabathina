# Timings from GitHub Actions

These are individual workloads on shared Linux runners on December 31, 2026 UTC. Runner load and fixture sizes vary. Each project links to its job. The [project index](../HISTORY.md) identifies the exact revisions.

Run `python3 verify.py` from this directory with Python 3.9 or later. It reads [5,000 samples](samples.csv) in nanoseconds, sorts each workload, takes the one-based rank `ceil(n × p / 100)` and checks the millisecond values below. No network or third-party packages are needed.

| Project | Timed operation | Samples | p50 ms | p95 ms | p99 ms |
| --- | --- | ---: | ---: | ---: | ---: |
| [cloudparcel](https://github.com/MohitDesabathina/cloudparcel/actions/runs/53025183261/job/164187807906) | One verified download from S3Mock | 50 | 16.021204 | 21.778452 | 24.011170 |
| [credit-risk-prediction](https://github.com/MohitDesabathina/credit-risk-prediction/actions/runs/53025183335/job/164187807860) | Score and save one synthetic trial | 500 | 3.256100 | 3.629800 | 3.951800 |
| [distributed-appointment-booking](https://github.com/MohitDesabathina/distributed-appointment-booking/actions/runs/53025185296/job/164187815616) | Read one confirmed appointment | 500 | 0.532733 | 1.093597 | 2.191934 |
| [event-driven-notification-service](https://github.com/MohitDesabathina/event-driven-notification-service/actions/runs/53025182901/job/164187806254) | Submit and route one notification in H2 | 500 | 0.328466 | 0.441686 | 0.515178 |
| [eventflow](https://github.com/MohitDesabathina/eventflow/actions/runs/53025189011/job/164187829267) | Rebuild one seven-event order projection | 100 | 0.165345 | 0.248421 | 0.278302 |
| [fileforge](https://github.com/MohitDesabathina/fileforge/actions/runs/53025190199/job/164187833144) | Import a 100-row batch before transaction commit | 200 | 3.706798 | 11.703868 | 22.312197 |
| [finsight-ai](https://github.com/MohitDesabathina/finsight-ai/actions/runs/53025189640/job/164187831531) | Search the repeated-topic corpus | 100 | 1.844000 | 1.918900 | 2.005900 |
| [high-performance-data-processor](https://github.com/MohitDesabathina/high-performance-data-processor/actions/runs/53025191758/job/164187838902) | Aggregate one generated CSV file | 100 | 21.282786 | 28.053026 | 30.463262 |
| [investment-portfolio-api](https://github.com/MohitDesabathina/investment-portfolio-api/actions/runs/53025195331/job/164187851127) | Read a statement repeatedly with caching enabled | 200 | 1.339476 | 1.658497 | 2.814141 |
| [ledgercore](https://github.com/MohitDesabathina/ledgercore/actions/runs/53025195563/job/164187853265) | Commit a transfer between two contended accounts | 1000 | 5.457890 | 15.395107 | 349.248914 |
| [orderbookx](https://github.com/MohitDesabathina/orderbookx/actions/runs/53025195272/job/164187850728) | Match an order from scheduled arrival to completion | 100000 | 0.000141 | 0.001615 | 0.213181 |
| [paystream](https://github.com/MohitDesabathina/paystream/actions/runs/53025197082/job/164187857170) | Reconcile one ledger export against two files | 50 | 15.451294 | 25.416860 | 29.609895 |
| [realtime-market-data-pipeline](https://github.com/MohitDesabathina/realtime-market-data-pipeline/actions/runs/53025200888/job/164187869817) | Commit one PostgreSQL sink receipt without Kafka | 500 | 0.455771 | 0.705564 | 4.026109 |
| [resilientqueue](https://github.com/MohitDesabathina/resilientqueue/actions/runs/53025200930/job/164187870254) | Claim a queued job including connection and commit | 200 | 6.747286 | 11.473786 | 88.600681 |
| [stocksync](https://github.com/MohitDesabathina/stocksync/actions/runs/53025201103/job/164187871008) | Reserve one unit of a contended SKU | 500 | 7.132774 | 27.011377 | 50.368779 |
| [subscription-billing](https://github.com/MohitDesabathina/subscription-billing/actions/runs/53025202329/job/164187875176) | Commit a usage command for one customer | 500 | 0.732996 | 0.982332 | 2.546919 |

**OrderBookX** reports 100,000 scheduled-arrival observations in CI. Only its summary was retained. The verifier excludes that row.

The Tickline measurement covers a PostgreSQL sink receipt and excludes Kafka. The data processor measures a CSV aggregation. These measurements cannot validate older workstation results or predict production latency.
