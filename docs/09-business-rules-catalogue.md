# Business Rules Catalogue
Version 1.1 | Independent demo baseline | 25 December 2026

These rules refine BRD/FRD requirements for the independent synthetic demonstration. They are design requirements, not a certification of deployed behavior or confidential employer policies.

| Rule | Domain | Rule statement | Traceability |
|---|---|---|---|
| RULE-01 | Order | Customer, product, positive quantity and supported payment terms are required before submission. | FR-01 / TC-01 |
| RULE-02 | Pricing | Only approved effective terms may determine a new order price. | FR-02 / TC-02 |
| RULE-03 | Pricing | Calculate unit price from reference price, commercial adjustment, applicable tax and payment financing; calculate total from quantity and unit price. | FR-02 / TC-02 |
| RULE-04 | Pricing | Preserve submitted pricing inputs and terms version; subsequent changes must not reprice historical orders. | FR-03 / TC-03 |
| RULE-05 | Risk | Available credit equals limit less outstanding exposure and applicable reservations, without double counting. | FR-04 / TC-04 |
| RULE-06 | Risk | Missing, stale or insufficient exposure information prevents automatic clearance and requires review. | FR-05 / TC-05 |
| RULE-07 | Workflow | Only a valid draft may be submitted; repeat requests must not create duplicate reservations. | FR-06 / TC-06, TC-16 |
| RULE-08 | Authorization | Only an authorized approver may approve or reject an eligible submitted order; administrator status alone confers no approval authority. | FR-07 / TC-07, TC-14 |
| RULE-09 | Workflow | Rejection and exception decisions require a recorded reason. | FR-07 / TC-07 |
| RULE-10 | Workflow | Eligible pending orders may be withdrawn by authorized owners; release reservation once. | FR-08 / TC-08 |
| RULE-11 | Terms | Pending revisions must not replace active terms until approved by an authorized decision maker. | FR-09 / TC-09 |
| RULE-12 | Audit | Record actor, timestamp, action and relevant entity ID; ordinary users cannot silently edit audit history. | FR-10 / TC-10, TC-17 |
| RULE-13 | Access | History and attachments must respect server-side role and ownership restrictions. | FR-11 / TC-11, TC-14 |
| RULE-14 | Integration | Notifications are recorded in a simulated outbox; no external delivery or live ERP connection is permitted in the public demo. | FR-12 / TC-12, TC-15 |
| RULE-15 | Measurement | Compare equivalent tasks using anonymized timing evidence; distinguish forecasts from observed savings. | FR-13 / TC-13 |
| RULE-16 | Isolation | Visitor workspaces must not expose or modify other visitors' records. | NFR-01, NFR-02 / TC-14, TC-15 |

## Open decisions
Demo assumptions: currency units (CU); unit price = reference minor units × (1 + markup/10,000) × 1.20 × (1 + financing/10,000), half-up, then multiply by whole quantity. Credit is shared by fictional advisor group; Submitted, Approved, Intelligence Review and Held reserve. Draft and withdrawn/rejected do not reserve; archive does not release approved exposure. Snapshot freshness is 15 minutes; release rules require production validation. Explicit version captured at submission; superseded versions retained. Visitor sessions expire after one hour; no employer terms included. See [test status](15-uat-test-evidence.md).

## Governance
Proposed changes require impact analysis, updated acceptance criteria, traceability and regression testing. Rule owners: finance for risk, commercial owner for pricing and terms, process owner for workflow, system owner for access and audit. These are illustrative roles, not actual named stakeholders.
