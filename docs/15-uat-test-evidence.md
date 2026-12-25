# Acceptance Test Plan and Evidence
25 December 2026 | Demo 1.1 local regression

The independent portfolio is not an employer UAT record. Results below refer to the checked-in Python test suite executed locally, not to formal stakeholder acceptance.

**Execution:** `cd enterprise && python -m unittest -v test_app`. 11 tests passed on the revised synthetic demo. Raw test names/results are in [TEST_RESULTS.txt](../enterprise/TEST_RESULTS.txt) and procedures are in [test_app.py](../enterprise/test_app.py). Frontend JavaScript syntax also checked with Node. Tests use a local FastAPI TestClient, isolated SQLite workspaces, fictional accounts and no external integrations.

| ID | Procedure / expected result | Observed result |
|---|---|---|
| TC-01 | Valid customer/product/quantity/payment creates unique draft; invalid fields rejected | Pass: draft no reservation; zero, malformed, missing fields and invalid product/customer rejected |
| TC-02 | Compare cash and financed quotes with independent reference (20.00 CU base, 5% markup, 20% tax) | Pass: unit 25.20 cash, 25.83 30-day, 26.15 45-day, 26.46 60-day, 25.96 card |
| TC-03 | Submit order; then approve changed terms | Pass: submitted price and version unchanged; new submission uses active revision |
| TC-04 | Reconcile group exposure and refresh synthetic ERP | Pass (API): Northstar 115,000.00 CU before reservation, timestamp/freshness available; analyst refresh |
| TC-05 | Above limit / old snapshot routes to review; stale approval routed to review | Pass: stale and insufficient submissions; stale approval; analyst resolution after refresh |
| TC-06 | Submit valid draft | Pass; repeated submit rejected |
| TC-07 | Wrong-role approval, approved decision, repeated approval, rejection without/with reason | Pass |
| TC-08 | Withdraw pending order twice | Pass: once only; reservation returned |
| TC-09 | Propose terms, check pending/approved version; invalid customer | Pass: pending unchanged, authorized activation, missing customer rejected |
| TC-10 | Inspect audit actor, timestamp, action, entity ID | Pass (API) |
| TC-11 | Retrieve and filter history; attempt other operator records | Partial: owner scope confirmed by API; browser filter needs retest |
| TC-12 | Generate notification in local outbox; no external connection | Pass (API/source); operator ownership scoped |
| TC-13 | Capture/export anonymized task timing | Not implemented |
| TC-14 | Wrong-role and other visitor records denied | Pass for selected negative cases; broader security review open |
| TC-15 | Review fixtures, configuration and outbound adapters | Targeted source/package inspection; not a full security or employer authorization audit |
| TC-16 | Parallel same-request drafts/submissions; duplicate reservations prevented | Pass for two simultaneous identical requests and repeated transition |
| TC-17 | Ordinary user cannot access/administer audit | Pass for tested role and unsupported modification |
| TC-18 | Search 10,000 records under 2 seconds | Not run |
| TC-19 | TXT acceptance, invalid type/encoding, another owner/visitor retrieval | Pass for tested cases; size/count boundaries not exhaustively tested |
| TC-20 | Backup, archive, restore and check foreign keys | Pass locally; audit preserved, synthetic ledger excluded |

## Release and residual work
The live predecessor was smoke-tested on 25 December: a 100 × 25.20 CU order was submitted and approved. The v1.1 source/package revision was committed on 25 December (d2d6b41). A subsequent Render deployment list and visitor-browser check still showed the predecessor. The revised release must be verified after deployment; the local browser test could not run because the local Chromium executable was unavailable. Full browser/UAT coverage, performance and formal production sign-off remain separate. No KPI benchmark or production acceptance is inferred from these tests.
