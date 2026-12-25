# Business Requirements Document
Version 1.1 | Portfolio baseline | No employer sign-off asserted

## Context
A fictional distributor receives orders through fragmented channels. Manual pricing and approval records create rework and limited traceability.

## Requirements
| ID | Business requirement | Priority | Proposed validation |
|---|---|---|---|
| BR-01 | Centralize order intake and history | Must | Retrieve submitted order by ID |
| BR-02 | Standardize pricing using approved commercial terms | Must | Compare against reference calculation |
| BR-03 | Assess financial exposure before approval | Must | Test sufficient and insufficient limits |
| BR-04 | Enforce authorized approval and exception routing | Must | Test permitted and forbidden decisions |
| BR-05 | Govern commercial terms changes | Must | Pending terms do not affect active pricing |
| BR-06 | Preserve decision and change history | Must | Reconstruct order lifecycle |
| BR-07 | Notify relevant roles of workflow events | Should | Verify simulated notification log |
| BR-08 | Measure process efficiency | Should | Compare controlled baseline and demo timings |

## Proposed business rules
- Only approved, effective commercial terms may be used for new orders.
- Price and terms snapshots must be retained with submitted orders.
- Exposure assessment must distinguish outstanding exposure and pending reservations; avoid double counting.
- Missing or stale exposure data requires review rather than automatic approval.
- Approval authority is distinct from order submission authority.
- Rejection and exception decisions require reasons.
- Historical records must not be silently overwritten.

## Assumptions and open questions
The portfolio implementation uses CU, half-up rounding, a 15-minute synthetic exposure freshness threshold and reservation release on eligible withdrawal/rejection. These decisions are documented in the rules catalogue and acceptance evidence. All public-demo organizations, amounts and transactions are fictional.

## Benefits measurement
Comparative task-time results were measured and approved, as confirmed by the project owner: 50% less preparation time and 80% less retrieval time. See [benefits analysis](16-kpi-benefits-analysis.md) and the [anonymous timing tool](../evaluation/). The annual projection is not realized savings.
