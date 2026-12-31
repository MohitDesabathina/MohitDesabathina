# Mohit Desabathina

**Software Engineer at Goldman Sachs · Financial systems and data engineering**

I build Java services that reconcile tax lots, validate incoming financial data and track failures in event-driven workflows on AWS. I hold an MS in Financial Technology and Analytics from The University of Texas at Dallas.

[LinkedIn](https://www.linkedin.com/in/mohitdesabathina) · [Project history](https://github.com/MohitDesabathina/MohitDesabathina/blob/main/HISTORY.md) · [CI measurements](https://github.com/MohitDesabathina/MohitDesabathina/blob/main/measurements/README.md) · [Merged pull requests](https://github.com/search?q=is%3Apr+author%3AMohitDesabathina+is%3Amerged&type=pullrequests)

## Selected projects

What happens when a transfer arrives twice, a message goes missing or a staged upload loses a part? These personal projects explore those questions in Java and Python. They are independent of my employer.

| Project | Behavior under test | Evidence |
| --- | --- | --- |
| [LedgerCore](https://github.com/MohitDesabathina/ledgercore) | Twelve submissions share one journal entry. Reusing the request ID with a different amount fails. | [Code](https://github.com/MohitDesabathina/ledgercore/blob/db4accb653a7af83da3caa65e424784dbf3dfacb/src/main/resources/ledger.sql) · [Test](https://github.com/MohitDesabathina/ledgercore/blob/db4accb653a7af83da3caa65e424784dbf3dfacb/src/test/java/ledger/LedgerTest.java#L54) · [Run](https://github.com/MohitDesabathina/ledgercore/actions/runs/53025195563) |
| [EventFlow](https://github.com/MohitDesabathina/eventflow) | An order saga in embedded Kafka and H2 rejects replay after a forged step or a missing receipt. | [Code](https://github.com/MohitDesabathina/eventflow/blob/84bfa477d923390231abcf27fb51e6d4bab46d2e/src/main/java/flow/Saga.java) · [Test](https://github.com/MohitDesabathina/eventflow/blob/84bfa477d923390231abcf27fb51e6d4bab46d2e/src/test/java/flow/IncidentTest.java#L61) · [Run](https://github.com/MohitDesabathina/eventflow/actions/runs/53025189011) |
| [OrderBookX](https://github.com/MohitDesabathina/orderbookx) | A simulated order book checks iceberg priority and cancellations against a reference queue across 80 seeded trials. | [Code](https://github.com/MohitDesabathina/orderbookx/blob/625b5ba247b8d43a896ffc74b7d2dbb8ad75a9d2/src/main/java/book/Book.java) · [Test](https://github.com/MohitDesabathina/orderbookx/blob/625b5ba247b8d43a896ffc74b7d2dbb8ad75a9d2/src/test/java/book/PriorityIndexTest.java#L57) · [Run](https://github.com/MohitDesabathina/orderbookx/actions/runs/53025195272) |
| [Tickline](https://github.com/MohitDesabathina/realtime-market-data-pipeline) | Two synthetic ticks claim the same sequence. The conflicting payload stays pending for investigation. | [Code](https://github.com/MohitDesabathina/realtime-market-data-pipeline/blob/8b481f64fe1ebf68d575e139994d0282ea9ad3cc/src/main/java/tick/Ticks.java) · [Test](https://github.com/MohitDesabathina/realtime-market-data-pipeline/blob/8b481f64fe1ebf68d575e139994d0282ea9ad3cc/src/test/java/tick/TicksTest.java#L54) · [Run](https://github.com/MohitDesabathina/realtime-market-data-pipeline/actions/runs/53025200888) |
| [CloudParcel](https://github.com/MohitDesabathina/cloudparcel) | A local upload recovers from a missing part and a corrupt part. The final digest must match the original file. | [Code](https://github.com/MohitDesabathina/cloudparcel/blob/c81d47163462ea73fec09e6391b6efe44260ed7b/src/main/java/parcel/Transfers.java) · [Test](https://github.com/MohitDesabathina/cloudparcel/blob/c81d47163462ea73fec09e6391b6efe44260ed7b/src/test/java/parcel/RecoveryTest.java#L18) · [Run](https://github.com/MohitDesabathina/cloudparcel/actions/runs/53025183261) |
| [Credit Risk Prediction](https://github.com/MohitDesabathina/credit-risk-prediction) | On historical German credit data, the model’s feature contributions plus the base value must recover its raw margin. | [Code](https://github.com/MohitDesabathina/credit-risk-prediction/blob/7f5b5c5435b05c8f6ae8cf40e184c0c58c8d998b/simulation.py) · [Test](https://github.com/MohitDesabathina/credit-risk-prediction/blob/7f5b5c5435b05c8f6ae8cf40e184c0c58c8d998b/test_model.py#L22) · [Run](https://github.com/MohitDesabathina/credit-risk-prediction/actions/runs/53025183335) |

**Project history.** I published these 39 repositories in December 2026. Their commit dates include reconstructed milestones. Several original specifications record implementation in December 2026 despite earlier dates in Git. I used OpenAI Codex for documentation, CI workflows and the [project history and test index](https://github.com/MohitDesabathina/MohitDesabathina/blob/main/HISTORY.md).

## Merged open-source contributions

- [Apache Druid #21379](https://github.com/apache/druid/pull/21379) — Kept carriage returns in query results from splitting rows in web console exports.
- [DataHub #22494](https://github.com/datahub-project/datahub/pull/22494) — Replaced a JSON decoding error with an endpoint diagnostic when the Python SDK received HTML.
- [ComfyUI Lora Manager #1311](https://github.com/willmiao/ComfyUI-Lora-Manager/pull/1311) — Preserved unsaved recipe activity during concurrent updates.
- [llama.vscode #340](https://github.com/ggml-org/llama.vscode/pull/340) — Preserved Markdown examples at the boundaries of chat edits.
- [Morphic #1176](https://github.com/miurla/morphic/pull/1176) — Prevented text truncation from splitting UTF-16 surrogate pairs.

[All merged pull requests](https://github.com/search?q=is%3Apr+author%3AMohitDesabathina+is%3Amerged&type=pullrequests) · [Open pull requests](https://github.com/search?q=is%3Apr+author%3AMohitDesabathina+is%3Aopen&type=pullrequests)

I used AI tools for these contributions. The linked PRs describe the assistance, which included writing patches and regression tests. My forks are working copies of upstream projects.

<details>
<summary>Explore 33 more projects by topic</summary>

| Area | Repositories |
| --- | --- |
| Payments and accounting | [PayStream](https://github.com/MohitDesabathina/paystream) · [Subscription Billing](https://github.com/MohitDesabathina/subscription-billing) · [Personal Expense Manager](https://github.com/MohitDesabathina/personal-expense-manager) |
| Investment and reporting | [Investment Portfolio API](https://github.com/MohitDesabathina/investment-portfolio-api) · [Startup Financial Intelligence](https://github.com/MohitDesabathina/startup-financial-intelligence) · [FinSight AI](https://github.com/MohitDesabathina/finsight-ai) |
| Portfolio research | [Portfolio Optimization](https://github.com/MohitDesabathina/portfolio-optimization) · [FactorLab](https://github.com/MohitDesabathina/factorlab) · [StatArb (Kalman)](https://github.com/MohitDesabathina/statarb-kalman) · [QuantForge](https://github.com/MohitDesabathina/quantforge) |
| Markets and risk | [MicrostructureX](https://github.com/MohitDesabathina/microstructurex) · [YieldCurveX](https://github.com/MohitDesabathina/yieldcurvex) · [RiskMatrix VaR/ES](https://github.com/MohitDesabathina/riskmatrix) · [MacroQuant](https://github.com/MohitDesabathina/macroquant) |
| Derivatives and volatility | [Options Pricing Simulator](https://github.com/MohitDesabathina/options-pricing-simulator) · [VolSurface](https://github.com/MohitDesabathina/volsurface) · [HedgeLab Greeks](https://github.com/MohitDesabathina/hedgelab-greeks) · [VolPredict GARCH](https://github.com/MohitDesabathina/volpredict-garch) |
| Data processing | [High-Performance Data Processor](https://github.com/MohitDesabathina/high-performance-data-processor) · [FileForge](https://github.com/MohitDesabathina/fileforge) |
| Messaging and monitoring | [ResilientQueue](https://github.com/MohitDesabathina/resilientqueue) · [Event-Driven Notification Service](https://github.com/MohitDesabathina/event-driven-notification-service) · [PulseOps](https://github.com/MohitDesabathina/pulseops) |
| Scheduling and inventory | [Distributed Appointment Booking](https://github.com/MohitDesabathina/distributed-appointment-booking) · [Student Management System](https://github.com/MohitDesabathina/student-management-system) · [StockSync](https://github.com/MohitDesabathina/stocksync) · [E-commerce Inventory](https://github.com/MohitDesabathina/ecommerce-inventory) |
| Blockchain simulations | [Digital Certificate Verification](https://github.com/MohitDesabathina/digital-certificate-verification) · [Decentralized Auction](https://github.com/MohitDesabathina/decentralized-auction) · [Seafood Supply Chain](https://github.com/MohitDesabathina/seafood-supply-chain) · [Blockchain Healthcare Records](https://github.com/MohitDesabathina/blockchain-healthcare-records) · [Agricultural Crowdfunding](https://github.com/MohitDesabathina/agricultural-crowdfunding) · [Blockchain Trade Finance](https://github.com/MohitDesabathina/blockchain-trade-finance) |

</details>
