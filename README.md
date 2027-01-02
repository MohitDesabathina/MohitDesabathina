# Mohit Desabathina

**Software Engineer at Goldman Sachs · Financial systems and data engineering**

I build Java services that reconcile tax lots, validate incoming financial data and track failures in event-driven workflows on AWS. I hold an MS in Financial Technology and Analytics from The University of Texas at Dallas.

[Mohit.desabathina@gmail.com](mailto:Mohit.desabathina@gmail.com) · [LinkedIn](https://www.linkedin.com/in/mohitdesabathina) · [Project history](https://github.com/MohitDesabathina/MohitDesabathina/blob/main/HISTORY.md) · [CI measurements](https://github.com/MohitDesabathina/MohitDesabathina/blob/main/measurements/README.md) · [Merged pull requests](https://github.com/search?q=is%3Apr+author%3AMohitDesabathina+is%3Amerged&type=pullrequests)

## Selected projects

I use personal projects to explore how financial systems handle retries and partial failures. These projects are independent of my employer.

- **[LedgerCore](https://github.com/MohitDesabathina/ledgercore)** · A stale sequence number returns HTTP 409. When the journal head has the wrong digest, the API returns HTTP 500 and tells the caller to stop posting. The test checks that neither request adds a journal entry. [Test](https://github.com/MohitDesabathina/ledgercore/blob/fa7db5f678ca19c98aa3b06aa3062cc23379680c/src/test/java/ledger/PostingGuardTest.java#L77) · [Run](https://github.com/MohitDesabathina/ledgercore/actions/runs/53216127037) · [Try a hold retry](https://github.com/MohitDesabathina/ledgercore#try-it-and-share-feedback)
- **[EventFlow](https://github.com/MohitDesabathina/eventflow)** · In this test, a stored event has the wrong quantity. The dispatcher holds that order for review. A second order completes its workflow on the same embedded Kafka broker. [Test](https://github.com/MohitDesabathina/eventflow/blob/d3a388bb0c113a7f680617539340f59ae34557c8/src/test/java/flow/PipeBatchTest.java#L60) · [Run](https://github.com/MohitDesabathina/eventflow/actions/runs/53216214565) · [Try a dispatch failure](https://github.com/MohitDesabathina/eventflow#try-it-and-share-feedback)

### More test cases

| Project | Behavior under test | Evidence |
| --- | --- | --- |
| [LedgerCore](https://github.com/MohitDesabathina/ledgercore) | When two holds have the same amount, a retry cannot switch the payment from one hold to the other. | [Code](https://github.com/MohitDesabathina/ledgercore/blob/eb982f50713468935a903bbf2201b681fc0badde/src/main/resources/ledger.sql) · [Test](https://github.com/MohitDesabathina/ledgercore/blob/eb982f50713468935a903bbf2201b681fc0badde/src/test/java/ledger/LedgerTest.java#L109) · [Change](https://github.com/MohitDesabathina/ledgercore/commit/eb982f50713468935a903bbf2201b681fc0badde) · [Run](https://github.com/MohitDesabathina/ledgercore/actions/runs/53049817552) |
| [EventFlow](https://github.com/MohitDesabathina/eventflow) | The test delays a refund acknowledgement, repairs the order view and checks that a duplicate refund leaves the pending work unchanged. | [Code](https://github.com/MohitDesabathina/eventflow/blob/5a4a0fd1e85f75e592a2d317b0b984ba4296a138/src/main/java/flow/Saga.java) · [Test](https://github.com/MohitDesabathina/eventflow/blob/5a4a0fd1e85f75e592a2d317b0b984ba4296a138/src/test/java/flow/IncidentTest.java#L93) · [Change](https://github.com/MohitDesabathina/eventflow/commit/5a4a0fd1e85f75e592a2d317b0b984ba4296a138) · [Run](https://github.com/MohitDesabathina/eventflow/actions/runs/53049822597) |
| [OrderBookX](https://github.com/MohitDesabathina/orderbookx) | A rejected fill-or-kill order must leave both visible depth and iceberg queue priority unchanged. | [Code](https://github.com/MohitDesabathina/orderbookx/blob/51ed8d869e2280940266569baef79e94b12b80f6/src/main/java/book/Book.java) · [Test](https://github.com/MohitDesabathina/orderbookx/blob/51ed8d869e2280940266569baef79e94b12b80f6/src/test/java/book/BookTest.java#L129) · [Change](https://github.com/MohitDesabathina/orderbookx/commit/51ed8d869e2280940266569baef79e94b12b80f6) · [Run](https://github.com/MohitDesabathina/orderbookx/actions/runs/53049827297) |
| [Tickline](https://github.com/MohitDesabathina/realtime-market-data-pipeline) | Two messages carry the same synthetic trade. The system records both receipts and counts the volume once, even after replay. | [Code](https://github.com/MohitDesabathina/realtime-market-data-pipeline/blob/bd4df76967aa819615ffb97dbf72503be1b33254/src/main/java/tick/Ticks.java) · [Test](https://github.com/MohitDesabathina/realtime-market-data-pipeline/blob/bd4df76967aa819615ffb97dbf72503be1b33254/src/test/java/tick/TicksTest.java#L162) · [Change](https://github.com/MohitDesabathina/realtime-market-data-pipeline/commit/bd4df76967aa819615ffb97dbf72503be1b33254) · [Run](https://github.com/MohitDesabathina/realtime-market-data-pipeline/actions/runs/53049831412) |
| [CloudParcel](https://github.com/MohitDesabathina/cloudparcel) | After reopening the upload from disk, the test resends only the damaged part and verifies the whole-file digest. | [Code](https://github.com/MohitDesabathina/cloudparcel/blob/425114b7eb1d4ca54f6a1ccb00fbbe2aade520b2/src/main/java/parcel/Transfers.java) · [Test](https://github.com/MohitDesabathina/cloudparcel/blob/425114b7eb1d4ca54f6a1ccb00fbbe2aade520b2/src/test/java/parcel/RecoveryTest.java#L91) · [Change](https://github.com/MohitDesabathina/cloudparcel/commit/425114b7eb1d4ca54f6a1ccb00fbbe2aade520b2) · [Run](https://github.com/MohitDesabathina/cloudparcel/actions/runs/53049365061) |
| [Credit Risk Prediction](https://github.com/MohitDesabathina/credit-risk-prediction) | A credit model drift check separates values outside the training range from those at its endpoints. | [Code](https://github.com/MohitDesabathina/credit-risk-prediction/blob/1ec66b2a766641fdc5de253ed991b5a2468fe463/simulation.py) · [Test](https://github.com/MohitDesabathina/credit-risk-prediction/blob/1ec66b2a766641fdc5de253ed991b5a2468fe463/test_metrics.py#L68) · [Change](https://github.com/MohitDesabathina/credit-risk-prediction/commit/1ec66b2a766641fdc5de253ed991b5a2468fe463) · [Run](https://github.com/MohitDesabathina/credit-risk-prediction/actions/runs/53049836527) |

**Project history.** I published these 39 repositories in December 2026. Their commit dates include reconstructed milestones. Several original specifications record implementation in December 2026 despite earlier dates in Git. I used OpenAI Codex to help implement and test changes, including journal error handling, event isolation and Kafka partition support. I also used it for documentation, CI workflows, billing report validation and the [project history and test index](https://github.com/MohitDesabathina/MohitDesabathina/blob/main/HISTORY.md).

## Merged open-source contributions

- [DataHub #22494](https://github.com/datahub-project/datahub/pull/22494) — A reviewer spotted that my initial error handling could trigger a second request with forced deletion enabled. I changed the exception type and added a regression test that checks for a single POST. [Review and approval](https://github.com/datahub-project/datahub/pull/22494#pullrequestreview-6532732760)
- [AWS Labs #1979](https://github.com/awslabs/cli-agent-orchestrator/pull/1979) — Fixed vault lookups to use the stored key. After a reviewer showed how two similar filenames could lead to deleting the wrong note, I added a check that skips unsafe entries during migration. [Review example](https://github.com/awslabs/cli-agent-orchestrator/pull/1979#issuecomment-8088517604)

- [Apache Druid #21379](https://github.com/apache/druid/pull/21379) — Kept carriage returns in query results from splitting rows in web console exports.
- [ComfyUI Lora Manager #1311](https://github.com/willmiao/ComfyUI-Lora-Manager/pull/1311) — Preserved unsaved recipe activity during concurrent updates.
- [llama.vscode #340](https://github.com/ggml-org/llama.vscode/pull/340) — Preserved Markdown examples at the boundaries of chat edits.
- [Morphic #1176](https://github.com/miurla/morphic/pull/1176) — Prevented text truncation from splitting UTF-16 surrogate pairs.

[All merged pull requests](https://github.com/search?q=is%3Apr+author%3AMohitDesabathina+is%3Amerged&type=pullrequests) · [Open pull requests](https://github.com/search?q=is%3Apr+author%3AMohitDesabathina+is%3Aopen&type=pullrequests)

I used AI tools for these contributions. The linked PRs describe the assistance, which included writing patches and regression tests. My forks are working copies of upstream projects.

## Earlier work

My 2019 GitHub projects include a [tuna tracking network](https://github.com/MohitDesabathina/Fish_market--Blockchain) and a [Solidity certificate exercise](https://github.com/MohitDesabathina/Certification--Blockchain). My [auction exercise](https://github.com/MohitDesabathina/Auction--Blockchain) followed in 2020 and a [health records prototype](https://github.com/MohitDesabathina/Blockchain-based-EHR) in 2021. The newer simulations below revisit those topics in separate implementations. [View the early source files and creation records](https://github.com/MohitDesabathina/MohitDesabathina/blob/main/HISTORY.md#earlier-repositories).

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
