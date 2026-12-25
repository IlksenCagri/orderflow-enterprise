# Decision Tables
Version 1.1 | Demo requirements baseline | 25 December 2026

Tables specify intended behavior, not verified live implementation. Evaluate rows top-down; first matching row applies. A dash means irrelevant.

## DT-01 — Order submission and risk routing
RULE-01, 05–07; FR-01, 04–06.

| Valid input | Authorized owner | Eligible draft | Fresh complete risk data | Amount within available credit | Action |
|---|---|---|---|---|---|
| - | No | - | - | - | Deny |
| No | Yes | - | - | - | Validation error |
| Yes | Yes | No | - | - | Reject state transition |
| Yes | Yes | Yes | No | - | Review required |
| Yes | Yes | Yes | Yes | No | Review required |
| Yes | Yes | Yes | Yes | Yes | Submit for approval |

Boundary tests: amount equal to available credit qualifies; amount above by smallest currency unit requires review. Zero or negative quantity is invalid. Repeated submission must not duplicate exposure.

## DT-02 — Approval and rejection
RULE-08–10; FR-07–08.

| Authorized approver | Eligible submitted order | Decision | Current risk cleared | Reason provided | Action |
|---|---|---|---|---|---|
| No | - | - | - | - | Deny |
| Yes | No | - | - | - | Reject transition |
| Yes | Yes | Reject | - | No | Require reason |
| Yes | Yes | Reject | - | Yes | Reject; release applicable reservation once |
| Yes | Yes | Approve | No | - | Route to review; no approval |
| Yes | Yes | Approve | Yes | - | Approve; record decision |

Withdrawal is a separate owner-authorized transition for eligible pending orders. Review resolution requires authorized reassessment; unresolved risk must not be silently overridden.

## DT-03 — Commercial terms revision
RULE-02, 04, 11; FR-02, 03, 09.

| Action | Authorized role | Valid terms | Pending revision | Result |
|---|---|---|---|---|
| Propose | No | - | - | Deny |
| Propose | Yes | No | - | Validation error |
| Propose | Yes | Yes | - | Create pending revision; active terms unchanged |
| Approve | No | - | - | Deny |
| Approve | Yes | - | No | Reject transition |
| Approve | Yes | No | Yes | Validation error |
| Approve | Yes | Yes | Yes | Activate approved version; retain historical snapshots |

## DT-04 — Access control
RULE-08, 12–14, 16; NFR-01–02.

| Action | Operator | Analyst | Approver | Administrator |
|---|---|---|---|---|
| Create own order | Allow | Deny | Deny | Deny |
| View own order | Allow | Scoped | Scoped | Scoped |
| Review assigned exception | Deny | Allow | Scoped | Deny |
| Approve eligible order | Deny | Deny | Allow | Deny |
| View audit log | Deny | Deny | Deny | Allow |
| Administer demo data | Deny | Deny | Deny | Allow |
| Access another visitor workspace | Deny | Deny | Deny | Deny |

Scoped means permission within the isolated fictional review workspace. Operator ownership is enforced for orders, messages, attachments and outbox; Analyst/Approver/Administrator have shared review visibility rather than production assignment-based permissions. ERP refresh is allowed for Analyst and Administrator only. See the [actual control framework](22-security-internal-control-framework.md).

## Validation
Use positive, negative, boundary, duplicate-request and cross-session tests. Link results to TC-01–12 and TC-14–17. Execution evidence is tracked separately in [the test matrix](15-uat-test-evidence.md).
