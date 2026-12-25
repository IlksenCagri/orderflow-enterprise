# Functional Requirements Document
25 December 2026 | Requirements baseline with demo 1.1 verification

| ID | Parent | Functional requirement | Acceptance criterion |
|---|---|---|---|
| FR-01 | BR-01 | Create draft with customer, product, quantity and payment terms | Valid input creates unique draft; invalid quantity rejected |
| FR-02 | BR-02 | Calculate unit price and order total from approved terms | Result matches documented reference case and rounding policy |
| FR-03 | BR-02 | Store pricing inputs and terms version on submission | Later terms changes do not alter submitted price |
| FR-04 | BR-03 | Retrieve synthetic exposure and limit snapshot | Display source timestamp and available limit |
| FR-05 | BR-03 | Evaluate requested amount against available limit | Insufficient or stale data routes to review |
| FR-06 | BR-04 | Submit draft for approval | Valid draft changes to submitted state |
| FR-07 | BR-04 | Approve or reject submitted order | Authorized role only; rejection requires reason |
| FR-08 | BR-04 | Withdraw eligible pending order | Authorized owner can withdraw; reservation released once |
| FR-09 | BR-05 | Propose and approve terms revision | Pending revision does not replace active version |
| FR-10 | BR-06 | Record workflow events | Actor, timestamp, action and order ID retained |
| FR-11 | BR-01 | Search and filter order history | Authorized user retrieves matching records |
| FR-12 | BR-07 | Generate simulated notifications | Event produces log entry without sending real email |
| FR-13 | BR-08 | Capture task timing for evaluation using the standalone evaluation tool | Export anonymized test timing records |

## Proposed state model
Draft → Submitted or Intelligence Review → Approved / Rejected / Held / Withdrawn. Analyst may resolve Intelligence Review or Held to Submitted only with fresh sufficient exposure; authorized approver may reject. Approver routes stale/insufficient Submitted records to review. Pending or draft records can be withdrawn by their owner. Final states cannot be silently edited.

## Non-functional requirements
- NFR-01: Server-side role authorization on every protected action.
- NFR-02: No production credentials or real customer data in repository; public demo account strings are intentional.
- NFR-03: Atomic state and reservation updates; repeated requests must not duplicate reservations.
- NFR-04: Audit history protected against ordinary user edits.
- NFR-05: Proposed search response target under two seconds on 10,000 synthetic records in a documented test environment.

## Open design decisions
Demo decisions: CU, half-up minor-unit pricing; 15-minute synthetic exposure freshness; group credit less debt, checks and reservations; fixed one-hour ephemeral session. See [rules](09-business-rules-catalogue.md), [traceability](06-requirements-traceability.md) and [tests](15-uat-test-evidence.md). FR-13 timing capture/export is implemented and tested as a separate local evaluation tool; NFR-05 performance remains an additional test target. No production integration or real tax policy is implied.
