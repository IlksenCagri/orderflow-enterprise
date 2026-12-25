# Data Flow Diagrams
Version 1.1 | 25 December 2026 | Logical DFDs derived from demo source

## Level 0 — Context
```mermaid
flowchart LR
 O[Operator] -->|Credentials, order, terms proposal| P((0 OrderFlow))
 P -->|Price, risk, status| O
 A[Approver] -->|Decision| P
 P -->|Order and terms queue| A
 I[Analyst] -->|Review decision| P
 P -->|Risk exceptions| I
 D[Administrator] -->|Archive, backup, recovery| P
 P -->|Audit and records| D
```
ERP and outbox are internal simulated stores, not external live systems.

## Level 1 — Internal data flows
```mermaid
flowchart TD
 U[Demo users] -->|Credentials| P1((1 Authenticate))
 P1 <-->|Session identity| S1[(D1 Session registry)]
 U -->|Order inputs| P2((2 Validate draft, price and submit))
 P2 -->|Read exposure and approved terms| S2[(D2 Customers)]
 S2 -->|Cached financial data| P2
 S3[(D3 Orders)] -->|Reservations| P2
 P2 -->|Draft and submitted snapshot| S3
 U -->|Review or approval| P3((3 Workflow))
 S3 -->|Current order| P3
 P3 -->|State and reason| S3
 U -->|Terms proposal or decision| P4((4 Terms governance))
 P4 <-->|Revision records| S4[(D4 Terms)]
 P4 -->|Approved markup| S2
 U -->|Refresh request| P5((5 ERP refresh))
 S5[(D5 Synthetic ledger)] -->|SQL aggregates| P5
 P5 -->|Credit debt checks| S2
 P5 -->|Refresh timestamp| S6[(D6 Settings)]
 P2 -->|Structured event| P6((6 Audit and notifications))
 P3 -->|Structured event| P6
 P4 -->|Structured event| P6
 P6 --> S7[(D7 Audit)]
 P6 --> S8[(D8 Mail outbox)]
 U -->|Messages and TXT documents| P7((7 Collaboration))
 P7 <-->|Order references| S3
 P7 --> S9[(D9 Messages and attachments)]
 U -->|Admin backup or recovery| P8((8 Data administration))
 P8 <-->|Business records| S10[(D10 JSON backup)]
 P8 <-->|Read or restore| S3
```

Backup includes customers, orders, terms, mail, messages, attachments and settings; excludes audit and synthetic ledger. All stores are visitor-specific except the process-wide session registry. The diagram uses Mermaid as a logical representation rather than a formal Yourdon or Gane-Sarson notation. Authentication checks apply to protected flows; operators have owner-scoped records including outbox. ERP refresh is Analyst/Administrator only. Arrows are simplified for readability.
