# Go-Live and Rollout Plan
23 December 2026 | Proposed production readiness framework

Public demo hosting and employer production rollout are separate releases. Demo 1.1 passed local regressions and the revised hosted workflow was smoke-tested on 25 December. Formal production acceptance remains distinct from these checks.

| Gate | Activity | Exit evidence |
|---|---|---|
| G1 | Confirm scope, rules and ownership | Approved baseline and role matrix |
| G2 | Validate integrations and data | Reconciled ERP snapshots, pricing cases and notification tests |
| G3 | Security and recovery | Authorization, concurrency, backup/restore and incident tests |
| G4 | UAT and training | Mandatory tests passed or exceptions accepted; training records |
| G5 | Controlled pilot | Limited authorized users; daily reconciliation and defect triage |
| G6 | Go/no-go | Sponsor, finance and system owner approval |
| G7 | Rollout and hypercare | Monitoring, support handover and benefits baseline |

## Cutover checklist
Confirm approved configuration, backup and recovery test, access assignments, integration health, support contacts and rollback authority. Freeze unapproved changes. Reconcile open orders and reservations. Verify representative transactions after cutover.

## Rollback
For critical authorization failure, financial discrepancy, integration failure or unrecoverable data issue, stop new submissions under authorized incident control, preserve evidence, switch to approved fallback and reconcile transactions before restoration. Do not blindly restore over new financial records.

## Public demo
GitHub source package and Render free service are independent of production. Synthetic ERP and mail only; visitor data is temporary. Cold starts and restart loss are disclosed. No production go-live date or formal sign-off is claimed.
