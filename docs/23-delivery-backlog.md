# Public Delivery Backlog
25 December 2026 | Reviewer-facing snapshot

The authenticated Jira workspace contains 8 epics and 13 retrospective user stories for the independent portfolio. The key mapping below is publicly readable without Atlassian login. Implementation status describes demo 1.1 and the standalone evaluation tool, backed by local regression and focused live browser evidence. All 13 stories and all 8 epics are completed within the independent portfolio scope; formal production UAT remains separate.

| Epic | Story | Acceptance / evidence status |
|---|---|---|
| ORDF-1 Order Management | ORDF-9 Create an order draft | Implemented; local TC-01 pass |
| ORDF-2 Automated Pricing | ORDF-10 Calculate order price | Implemented; local TC-02 pass |
| ORDF-2 Automated Pricing | ORDF-11 Preserve pricing snapshot | Implemented; local TC-03 pass |
| ORDF-3 Financial Risk Assessment | ORDF-12 Retrieve exposure snapshot | Implemented; TC-04 pass; hosted risk balance checked |
| ORDF-3 Financial Risk Assessment | ORDF-13 Evaluate financial exposure | Implemented; local TC-05 pass |
| ORDF-4 Approval Workflows | ORDF-14 Submit order for approval | Implemented; local TC-06 pass |
| ORDF-4 Approval Workflows | ORDF-15 Approve or reject order | Implemented; local TC-07 pass |
| ORDF-4 Approval Workflows | ORDF-16 Withdraw pending order | Implemented; local TC-08 pass |
| ORDF-5 Commercial Terms Management | ORDF-17 Approve commercial terms revision | Implemented; local TC-09 pass |
| ORDF-6 Audit and Data Governance | ORDF-18 Record workflow audit events | Implemented; local TC-10 pass |
| ORDF-1 Order Management | ORDF-19 Search order history | Implemented; TC-11 pass; live search match/no-match and role isolation |
| ORDF-7 Workflow Notifications | ORDF-20 Simulate workflow notifications | Implemented; TC-12 pass; hosted simulated outbox checked |
| ORDF-8 UAT and Benefits Evaluation | ORDF-21 Capture task timing | Implemented; TC-13 pass (standalone anonymous timing capture/CSV export) |

Priorities are based on the BRD (Must for BR-01–06, Should for BR-07–08). No fabricated historical tickets, artificial sprint velocity or production acceptance. See [traceability](06-requirements-traceability.md) and [test evidence](15-uat-test-evidence.md).
