# UAT Plan and Test Evidence
23 December 2026 | Independent public demo
Purpose: validate requirements against the released demonstration. This is not employer production UAT or formal sign-off.

## Evidence already reported
- Earlier v2 prototype: user reported all seven manual scenarios passed (order creation, pricing, limit calculation, approval, history, audit and role-based UI restriction). Exact inputs and screenshots for each case were not retained here.
- Final package: earlier development conversation reported an automated API scenario passed for pricing, authorization, ownership, attachments, approval, mail, ERP refresh, restore and session isolation. Raw test output and exact revision have not been independently recovered in this documentation pass. A SQLite resource-management warning was reported.
- Public Render URL: user screenshot confirmed the page opened. This is availability evidence only, not end-to-end UAT.

## Acceptance test matrix
All rows below require fresh execution against the deployed revision. Known design gaps are not marked PASS.

| ID | Scenario / procedure | Expected result | Current evidence status |
|---|---|---|---|
| TC-01 | Enter valid order; repeat with zero quantity | Valid draft created; invalid input rejected | Gap: direct submission rather than persisted draft |
| TC-02 | Calculate cash and financed prices against independent reference | Exact documented rounding and total | Prior reported API pass; retest |
| TC-03 | Submit order then approve changed terms | Historical snapshot unchanged | Partial: explicit terms version missing |
| TC-04 | Refresh synthetic ERP; reconcile group exposure | Correct credit, debt, checks and reservations | Prior reported refresh pass; reconciliation pending |
| TC-05 | Submit above available credit and with stale data | Review required in both cases | Gap: stale-data routing missing |
| TC-06 | Submit valid order | Eligible state transition | Retest |
| TC-07 | Attempt operator approval, then approver decision; reject without reason | Unauthorized action denied; valid decision recorded; reason required | Prior reported authorization pass; retest |
| TC-08 | Withdraw pending order twice | Reservation released exactly once | Not run |
| TC-09 | Propose terms; compare price before and after approval | Only approved terms affect new price | Not run |
| TC-10 | Reconstruct order lifecycle from audit | Actor, timestamp, action and entity traceable | Partial: textual entity references |
| TC-11 | Search own and other operator orders | Authorized matching results only | Prior reported ownership pass; retest |
| TC-12 | Trigger notification and inspect outbox | Correct simulated message; no external delivery | Prior reported pass; retest |
| TC-13 | Capture and export task timings | Anonymized timing evidence | Not verified |
| TC-14 | Attempt protected endpoints with wrong role and other session | Denied; no data leakage | Prior reported pass; retest |
| TC-15 | Inspect fixtures, configuration and outbound integrations | Synthetic data only; no production credentials | Review pending |
| TC-16 | Concurrent and repeated state changes | No duplicate reservations or inconsistent states | Not run |
| TC-17 | Attempt ordinary-user audit modification | Denied | Not run |
| TC-18 | Search 10,000 synthetic records | Under two seconds in documented environment | Not run |
| TC-19 | Upload TXT, attempt oversized file and unauthorized download | Limits and ownership enforced | Prior reported attachment pass; retest |
| TC-20 | Backup, modify records, restore and reconcile | Documented backup scope restored; exclusions disclosed | Prior reported restore pass; retest |

## Execution and sign-off
Record revision, URL, timestamp, tester, input, expected/actual output, evidence reference, status (Pass/Fail/Blocked/Not run), defect ID and retest result. Use synthetic data only. Entry: deployed revision and agreed test baseline. Exit: mandatory tests passed or explicitly accepted exceptions; no unresolved critical security defects. Formal production acceptance and portfolio demonstration acceptance are separate decisions. No new execution or sign-off is claimed by this document.
