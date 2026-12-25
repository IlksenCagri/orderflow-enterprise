# Entity Relationship Diagram and Data Dictionary
25 December 2026 | Demo 1.1 SQLite schema

```mermaid
erDiagram
 CUSTOMERS ||--o{ ORDERS : customer
 CUSTOMERS ||--o{ TERMS : customer
 TERMS ||--o{ ORDERS : price_version
 ORDERS ||--o{ MESSAGES : order
 ORDERS ||--o{ ATTACHMENTS : order
 ORDERS o|--o{ MAIL : optional_order
 CUSTOMERS ||--o{ LEDGER : logical_cross_database
 CUSTOMERS {
 int id PK
 string advisor
 string name
 int credit
 int debt
 int checks
 int markup
 }
 ORDERS {
 int id PK
 int customer FK
 string product
 int qty
 int price
 int total
 string status
 string owner
 int terms_version FK
 string request_id
 string fingerprint
 }
 TERMS {
 int id PK
 int customer FK
 int markup
 string status
 string owner
 }
 AUDIT {
 int id PK
 string actor
 string action
 string entity_type
 int entity_id
 string event
 string stamp
 }
 MAIL {
 int id PK
 string owner
 int order_id FK
 string recipient
 string subject
 string body
 }
 MESSAGES {
 int id PK
 int order_id FK
 string actor
 string body
 }
 ATTACHMENTS {
 int id PK
 int order_id FK
 string name
 string data
 }
 LEDGER {
 int customer
 string kind
 int amount
 }
 SETTINGS {
 string key PK
 string value
 }
```

| Table | Purpose and units |
|---|---|
| customers | Fictional advisor group, financial snapshot, active markup; money in minor units, markup in basis points |
| orders | Product, quantity, frozen price inputs, terms version, state, owner, note, archive flag; unique owner/request ID and fingerprint, money in minor units |
| terms | Versioned terms, proposal owner, approval or supersession status |
| messages / attachments | Order collaboration; UTF-8 TXT as base64 |
| audit | Structured event, actor, entity type and ID, UTC timestamp; logical references retained even after restore |
| mail | Simulated notifications; optional order reference; owner scope |
| settings | ERP refresh timestamp |
| ledger | Separate synthetic ERP entries; customer logical reference across database |

Business relationships have SQLite foreign keys enabled and recovery respects dependency order. Ledger cross-database and audit history references are logical; actor identities and advisor groups remain text, not normalized production master data. Backup excludes audit and the ledger. Orders and terms use monotonic IDs to avoid reusing identifiers after snapshot restore.
