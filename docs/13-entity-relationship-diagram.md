# Entity Relationship Diagram and Data Dictionary
Version 1.0 | 23 December 2026 | Derived from SQLite CREATE TABLE statements

```mermaid
erDiagram
 CUSTOMERS ||--o{ ORDERS : logical_customer
 CUSTOMERS ||--o{ TERMS : logical_customer
 ORDERS ||--o{ MESSAGES : logical_order
 ORDERS ||--o{ ATTACHMENTS : logical_order
 CUSTOMERS ||--o{ LEDGER : logical_customer_cross_database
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
 int customer
 int qty
 int price
 int total
 string status
 string note
 int archived
 string owner
 string payment
 int base
 int vat
 int finance
 int markup
 }
 TERMS {
 int id PK
 int customer
 int markup
 string status
 }
 MESSAGES {
 int id PK
 int order_id
 string actor
 string body
 }
 ATTACHMENTS {
 int id PK
 int order_id
 string name
 string data
 }
 LEDGER {
 int customer
 string kind
 int amount
 }
 AUDIT {
 int id PK
 string actor
 string event
 string stamp
 }
 MAIL {
 int id PK
 string recipient
 string subject
 string body
 }
 SETTINGS {
 string key PK
 string value
 }
```

## Data dictionary
| Table | Purpose | Key and units |
|---|---|---|
| customers | Synthetic customer, advisor group, financial snapshot and active markup | id; money in minor units, markup in basis points |
| orders | Order quantity, price snapshot, owner and workflow status | id; customer logical reference; price/total/base minor units; VAT/finance/markup basis points |
| terms | Proposed commercial markup revisions | id; customer logical reference |
| messages | Order collaboration | id; order_id logical reference |
| attachments | Synthetic TXT documents | id; order_id logical reference; data base64 |
| audit | Actor, textual event and timestamp | id; no explicit order FK |
| mail | Simulated notification content | id; no explicit order FK |
| settings | ERP refresh metadata | key |
| ledger | Separate synthetic ERP financial entries | no declared primary key; customer, kind, amount in minor units |

## Integrity and limitations
Relationships are logical, not enforced SQL foreign keys: the source declares no FOREIGN KEY constraints. Advisor and owner are text attributes, not normalized entities. Demo accounts reside in Python configuration, not a users table. Ledger resides in a separate SQLite database. Proposed normalization, explicit terms version linkage, structured audit references and database-enforced integrity are future improvements, not implemented features. Diagram cardinalities express intended associations, not guaranteed database constraints.
