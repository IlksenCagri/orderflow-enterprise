# Current and Future State Process Models
Version 0.1 | Illustrative fictional workflow

## AS-IS
```mermaid
flowchart TD
 A([Order received]) --> B[Operator enters spreadsheet]
 B --> C[Calculate price manually]
 C --> D[Request finance exposure check]
 D --> E{Information sufficient?}
 E -- No --> D
 E -- Yes --> F[Email approval request]
 F --> G{Approved?}
 G -- Yes --> H[Record approved order]
 G -- No --> I[Record rejection]
 H --> J([Archive correspondence])
 I --> J
```

## TO-BE
```mermaid
flowchart TD
 A([Order received]) --> B[Create draft]
 B --> C[Calculate price from active terms]
 C --> D[Validate and submit]
 D --> E[Evaluate exposure snapshot]
 E --> F{Review required?}
 F -- Yes --> G[Finance review]
 G --> H{Resolved?}
 H -- No --> I[Reject with reason]
 H -- Yes --> E
 F -- No --> J[Authorized approval queue]
 J --> K{Decision}
 K -- Approve --> L[Approve and record decision]
 K -- Reject --> I
 L --> M[Audit event and simulated notification]
 I --> M
 M --> N([Searchable history])
```

These are simplified conceptual flowcharts. Editable descriptive BPMN 2.0 files with role swimlanes and decision gateways are provided separately: [AS-IS](bpmn/as-is.bpmn), [TO-BE](bpmn/to-be.bpmn). XML references and lane assignments were checked; execution and validation in a specialist BPMN viewer are outside this portfolio check.

## Control mapping
Manual pricing -> BR-02 / FR-02; fragmented approval -> BR-04 / FR-06 and FR-07; limited history -> BR-06 / FR-10; exposure uncertainty -> BR-03 / FR-04 and FR-05.
