# Gap Analysis — OrderFlow Enterprise
Version 1.0 | 22 December 2026 | Portfolio baseline

Scope: illustrative independent demonstration of an enterprise order workflow. Current-state descriptions are reconstructed from the project process model; comparative test benefits are owner-confirmed; realized production savings are distinct.

| ID | AS-IS | TO-BE | Gap / control | Requirement | Validation |
|---|---|---|---|---|---|
| GAP-01 | Spreadsheet order capture | Central validated order entry | Structured fields and searchable history | BR-01 / FR-01, FR-11 | TC-01, TC-11 |
| GAP-02 | Manual price calculation | Active commercial terms and price snapshot | Consistent pricing and reproducibility | BR-02 / FR-02, FR-03 | TC-02, TC-03 |
| GAP-03 | Separate finance exposure request | ERP-derived exposure snapshot | Credit visibility and review of insufficient or stale information | BR-03 / FR-04, FR-05 | TC-04, TC-05 |
| GAP-04 | Email approval | Authorized workflow with decision reasons | State control and segregation of duties | BR-04 / FR-06, FR-07, FR-08 | TC-06–08 |
| GAP-05 | Commercial terms governance not specified in AS-IS | Proposed changes require approval | Prevent unapproved changes to active terms | BR-05 / FR-09 | TC-09 |
| GAP-06 | Archived correspondence | Searchable decision and change history | Auditability and retrieval | BR-06 / FR-10 | TC-10 |
| GAP-07 | Email correspondence | Simulated event notifications | Consistent notification generation | BR-07 / FR-12 | TC-12 |
| GAP-08 | No timing baseline documented | Timing measurement and export | Quantify benefits against controlled baseline | BR-08 / FR-13 | TC-13 |

## Prioritization
GAP-01–06: Must; GAP-07–08: Should, consistent with the business requirements baseline. Production integration and real credit decisions are outside public demo scope.

## Acceptance and residual gaps
Each gap is closed only after its linked acceptance tests pass and evidence is recorded. The public demo uses synthetic ERP and email integrations; it does not establish production integration reliability. Formal UAT, performance measurement, and production rollout evidence remain separate. Proposed targets: 50% reduction in median order preparation time and 80% reduction in historical retrieval time, subject to baseline validation.
