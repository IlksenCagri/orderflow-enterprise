# Business Requirements Document
Version 0.1 | Proposed baseline | Not yet approved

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
Currency, rounding policy, exposure freshness threshold, reservation release timing and exception authority require validation before implementation baseline. All organizations, amounts and transactions are fictional.

## Benefits measurement
Record manual and demo task times using identical scenarios; report sample size, median and limitations. Proposed targets are not actual savings.
