# Acceptance Test Plan and Evidence
25 December 2026 | Demo 1.1 verification — local regression and hosted smoke test

The independent portfolio is not an employer UAT record. Results below distinguish automated local checks, hosted smoke tests and local evaluation-tool validation from formal production acceptance.

**Execution:** `cd enterprise && python -m unittest -v test_app`. 11 tests passed on the revised synthetic demo. Raw test names/results are in [TEST_RESULTS.txt](../enterprise/TEST_RESULTS.txt) and procedures are in [test_app.py](../enterprise/test_app.py). Frontend JavaScript syntax also checked with Node. Tests use a local FastAPI TestClient, isolated SQLite workspaces, fictional accounts and no external integrations.

| ID | Procedure / expected result | Observed result |
|---|---|---|
| TC-01 | Valid customer/product/quantity/payment creates unique draft; invalid fields rejected | Pass: draft no reservation; zero, malformed, missing fields and invalid product/customer rejected |
| TC-02 | Compare cash and financed quotes with independent reference (20.00 CU base, 5% markup, 20% tax) | Pass: unit 25.20 cash, 25.83 30-day, 26.15 45-day, 26.46 60-day, 25.96 card |
| TC-03 | Submit order; then approve changed terms | Pass: submitted price and version unchanged; new submission uses active revision |
| TC-04 | Reconcile group exposure and refresh synthetic ERP | Pass (API and hosted browser): Northstar 115,000.00 CU before reservation, 112,480.00 CU after 2,520.00 CU approval; timestamp/freshness displayed; analyst refresh verified locally |
| TC-05 | Above limit / old snapshot routes to review; stale approval routed to review | Pass: stale and insufficient submissions; stale approval; analyst resolution after refresh |
| TC-06 | Submit valid draft | Pass; repeated submit rejected |
| TC-07 | Wrong-role approval, approved decision, repeated approval, rejection without/with reason | Pass |
| TC-08 | Withdraw pending order twice | Pass: once only; reservation returned |
| TC-09 | Propose terms, check pending/approved version; invalid customer | Pass: pending unchanged, authorized activation, missing customer rejected |
| TC-10 | Inspect audit actor, timestamp, action, entity ID | Pass (API + hosted draft, submit and approval audit entries) |
| TC-11 | Retrieve and filter history; attempt other operator records | Pass: browser nonmatching query hid the order; Harbor Trading matched; Operator 2 could not see Operator 1's record |
| TC-12 | Generate notification in local outbox; no external connection | Pass (API/source and hosted): submitted and decision messages visible in local outbox; operator ownership scoped |
| TC-13 | Capture/export anonymized task timing | Pass: standalone anonymous recorder and CSV export; two software tests passed, including duplicate/invalid input rejection |
| TC-14 | Wrong-role and other visitor records denied | Pass for selected negative cases; broader security review open |
| TC-15 | Review fixtures, configuration and outbound adapters | Targeted source/package inspection; not a full security or employer authorization audit |
| TC-16 | Parallel same-request drafts/submissions; duplicate reservations prevented | Pass for two simultaneous identical requests and repeated transition |
| TC-17 | Ordinary user cannot access/administer audit | Pass for tested role and unsupported modification |
| TC-18 | Search 10,000 records under 2 seconds | Not run |
| TC-19 | TXT acceptance, invalid type/encoding, another owner/visitor retrieval | Pass for tested cases; size/count boundaries not exhaustively tested |
| TC-20 | Backup, archive, restore and check foreign keys | Pass locally; audit preserved, synthetic ledger excluded |

## Live release verification — 25 December 2026
Render deployment `dep-dcn74qn40ujc73aef070` (commit `f485f43`, status live) served the revised demo 1.1. In an isolated public browser session:
- Operator created Harbor Trading / Marine fuel A order draft (100 × 25.20 = 2,520.00 CU) and submitted it.
- Search for a nonmatching value hid the row; search for Harbor Trading returned it. Operator 2 could not access that record.
- Approver approved the order; the dashboard showed one Approved order. Northstar group available credit moved from 115,000.00 to 112,480.00 CU.
- Administrator audit trail displayed draft, submit and approve events with actor, UTC timestamp and order ID. Simulated outbox contained submission and approval messages.
- The separate timing recorder passed two unit tests and a CLI capture-record/export fixture round trip ([source and test output](../evaluation/)). Fixture numbers are not KPI measurements.

These targeted live checks supplement the 11 backend tests. Formal production UAT, broader security and the 10,000-record performance benchmark are distinct from the verified portfolio. The comparative task-time KPI results were separately tested and approved according to the project owner; see [benefits analysis](16-kpi-benefits-analysis.md).
