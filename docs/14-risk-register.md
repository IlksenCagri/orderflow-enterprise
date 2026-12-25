# Risk Register
25 December 2026 | Proposed portfolio risk assessment and residual controls
Scope: independent public demo; not an assessment of the employer's production controls.
Likelihood (L) and impact (I): 1 low to 5 high. Score=L×I; 15–25 high, 8–14 medium, 1–7 low. Ratings and owners are proposed, not stakeholder-approved.

| ID | Risk | L | I | Score | Proposed owner | Response / evidence required |
|---|---|---:|---:|---:|---|---|
| R01 | Incorrect pricing or rounding | 3 | 5 | 15 | Commercial owner | Reference calculations and boundary regression tests |
| R02 | Stale ERP exposure used for approval | 4 | 5 | 20 | Finance | 15-minute freshness routing implemented; selected stale cases tested |
| R03 | Duplicate reservations or concurrent approval | 3 | 5 | 15 | System owner | Unique owner/request key and atomic transition; parallel duplicate tests pass locally |
| R04 | Unauthorized decision or cross-session access | 3 | 5 | 15 | System owner | Negative endpoint and isolation tests |
| R05 | Unapproved terms become active | 2 | 5 | 10 | Commercial owner | Approval and snapshot regression tests |
| R06 | Confidential information disclosed publicly | 2 | 5 | 10 | Portfolio owner | Synthetic-only content and prepublication review |
| R07 | Inadequate audit entity linkage | 4 | 3 | 12 | Control owner | Structured references implemented; broader lifecycle/restore review |
| R08 | Restart loses demo session data | 4 | 2 | 8 | System owner | Explain ephemeral storage; verify recovery limitations |
| R09 | Orphan records or restore inconsistency | 3 | 3 | 9 | System owner | Foreign keys enabled; selected restore integrity test pass |
| R10 | Email simulation mistaken for production delivery | 2 | 3 | 6 | Process owner | Explicit simulation labels and outbox verification |
| R11 | Free hosting cold start or outage | 4 | 2 | 8 | Portfolio owner | Document startup delay and monitor availability |
| R12 | Benefits overstated without baseline | 3 | 4 | 12 | Business analyst | Controlled timing study; distinguish estimates |
| R13 | Public demo resource exhaustion | 3 | 3 | 9 | System owner | Session quotas, cleanup and load tests |
| R14 | Backup excludes audit and ERP ledger | 3 | 4 | 12 | Control owner | Document scope; verify restore and reconciliation |

Residual ratings and acceptance remain open for evidence-based review; mitigations and selected local verification are recorded above. Existing demo controls are described in the architecture document; residual scores and formal acceptance are not established. High risks block production readiness, not necessarily a clearly labeled synthetic demonstration. Review before release changes and after incidents.
