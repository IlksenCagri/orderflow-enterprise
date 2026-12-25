# Requirements Traceability Matrix
25 December 2026 | Demo 1.1 local and hosted verification

Evidence combines the checked-in backend regression suite, focused live browser smoke tests and the standalone timing-tool tests. These checks do not mean formal employer or production UAT. Jira keys identify the retrospective portfolio backlog; anonymous Jira access is not required to read this matrix.

| BR | FR | Epic / Story | Test | Implementation | Acceptance evidence |
|---|---|---|---|---|---|
| BR-01 | FR-01 | ORDF-1 / ORDF-9 | TC-01 | Persisted product-specific draft and input validation | Pass |
| BR-02 | FR-02 | ORDF-2 / ORDF-10 | TC-02 | Decimal half-up price calculation | Pass |
| BR-02 | FR-03 | ORDF-2 / ORDF-11 | TC-03 | Numeric and terms-version snapshot | Pass |
| BR-03 | FR-04 | ORDF-3 / ORDF-12 | TC-04 | Synthetic ledger refresh, source timestamp and group credit | Pass (API + hosted exposure/audit check) |
| BR-03 | FR-05 | ORDF-3 / ORDF-13 | TC-05 | Freshness and credit review routing at submit and approve | Pass |
| BR-04 | FR-06 | ORDF-4 / ORDF-14 | TC-06 | Draft-only submission; repeat prevented | Pass |
| BR-04 | FR-07 | ORDF-4 / ORDF-15 | TC-07 | Role-authorized decisions; rejection reason | Pass |
| BR-04 | FR-08 | ORDF-4 / ORDF-16 | TC-08 | Authorized withdrawal; reservation released once | Pass |
| BR-05 | FR-09 | ORDF-5 / ORDF-17 | TC-09 | Pending versus approved revisions | Pass |
| BR-06 | FR-10 | ORDF-6 / ORDF-18 | TC-10 | Structured order and action audit | Pass |
| BR-01 | FR-11 | ORDF-1 / ORDF-19 | TC-11 | Client-side filter, scoped order list | Pass: live filter match/no-match and other operator isolation |
| BR-07 | FR-12 | ORDF-7 / ORDF-20 | TC-12 | Scoped simulated outbox; no SMTP | Pass (API/source + hosted outbox) |
| BR-08 | FR-13 | ORDF-8 / ORDF-21 | TC-13 | Standalone anonymous timing recorder and CSV export | Pass (local tool tests; no historical data fabricated) |

| NFR | Test | Status |
|---|---|---|
| NFR-01 | TC-14 | Selected role/ownership/visitor isolation tests pass; fuller security review open |
| NFR-02 | TC-15 | Targeted source and package inspection; no real credentials/data identified; publishing permission separate |
| NFR-03 | TC-16 | Duplicate draft/submission and parallel duplicate test pass; broader load/concurrency open |
| NFR-04 | TC-17 | Ordinary user cannot read/administer audit in tested workflow |
| NFR-05 | TC-18 | Not run: 10,000-record performance target remains planned |
| Supporting attachment control | TC-19 | TXT validation, ownership and cross-session retrieval tested; additional boundary tests open |
| Supporting recovery control | TC-20 | Snapshot restore and foreign-key consistency pass locally |

[Detailed test procedures and limitations](15-uat-test-evidence.md) · [Public delivery backlog](23-delivery-backlog.md)
