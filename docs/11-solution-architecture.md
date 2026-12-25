# Solution Architecture
25 December 2026 | Demo 1.1 source architecture

This is the independent synthetic demonstration, not an employer production architecture.

```mermaid
flowchart TD
 B[Browser HTML and JavaScript] -->|HTTPS JSON and cookie| A[FastAPI on Render]
 A --> I[Session registry and role checks]
 A --> P[Decimal pricing and idempotent draft]
 A --> R[Group risk and transition rules]
 A --> D[(Visitor SQLite database)]
 A --> E[(Visitor synthetic ERP ledger)]
 E -->|SQL aggregate refresh| D
 A --> F[Visitor JSON backup]
 D --> M[Scoped local mail outbox]
```

| Component | Implementation |
|---|---|
| Presentation | index.html served at GET /; exact minor-unit quote preview; order and review screens |
| Session | POST /api/start; random cookie and per-visitor DB; fixed one-hour lifetime; POST /api/role switches intentionally public demo accounts |
| State | GET /api/state; role and owner filters for orders, messages, attachments and outbox |
| Business API | POST /api/action; validated drafts, submission, decisions, terms, refresh, collaboration and backup |
| Pricing | Integer minor units, Decimal half-up; base × markup factor × 1.20 synthetic tax × finance factor; CU; snapshot at submit with version |
| Risk | Group credit less debt, checks and reserved Submitted/Approved/Review/Held orders; 15-minute freshness rule |
| Persistence | SQLite foreign keys on business relationships; transaction and per-workspace locking; idempotency key unique per owner |
| Audit | Actor, action, entity type/ID and UTC timestamp; ordinary user audit access denied |
| Integration | Separate read-only synthetic ledger on refresh; local outbox, no live SMTP |
| Health | GET /health |
| Hosting | Single-worker Uvicorn; Render extracts the release ZIP at build |

## Security and residual limitations
Cookie is HttpOnly, SameSite Strict, Secure on Render. Session isolation and selected concurrent duplicate cases were tested locally. Capacity 100 workspaces; action limit 500 audit events; 20 TXT attachments per workspace, 200 KB each. Operator ownership checks apply to business records; analysts/approvers/admin have shared fictional review visibility, not production department assignments. Public account selection is a deliberate demo mechanic. Data is ephemeral and recovery restores a visitor snapshot, not durable disaster recovery. Timing export, full live UAT, load tests and independent security verification remain open.
