# Solution Architecture
Version 1.0 | 23 December 2026 | Public demo implementation

Source: OrderFlow_Final.zip, app.py and index.html. This describes the independent demo, not the employer's production architecture.

```mermaid
flowchart TD
 B[Browser HTML and JavaScript] -->|HTTPS JSON and cookie| A[FastAPI on Render]
 A --> S[In-memory session registry and role checks]
 A --> P[Decimal pricing function]
 A --> R[Group exposure and workflow logic]
 A --> D[(Visitor SQLite database)]
 A --> E[(Visitor synthetic ERP SQLite ledger)]
 E -->|SQL aggregate refresh| D
 A --> F[Visitor JSON backup]
 D --> M[Simulated mail outbox]
```

## Components and interfaces
| Component | Implementation |
|---|---|
| Presentation | index.html served at GET / |
| Session | POST /api/start creates random token and separate databases; POST /api/role authenticates public demo accounts |
| State | GET /api/state returns role-filtered records |
| Business actions | POST /api/action handles orders, decisions, terms, refresh, collaboration and backup |
| Attachment | GET /api/attachment/{id}, ownership check for operators |
| Health | GET /health |
| Pricing | Integer minor units; Decimal half-up unit rounding; base multiplied by markup, 20% synthetic tax and payment financing factors |
| Risk | Advisor group credit minus debt, checks and reservations for Submitted, Approved, Intelligence Review and Held |
| ERP adapter | Separate SQLite ledger; aggregate by customer and refresh cached credit/debt/checks |
| Mail | Local outbox rows; no SMTP network delivery |
| Hosting | Render Python service, Uvicorn, GitHub ZIP extraction at build |

## Security and operational boundaries
Session cookie is HttpOnly, SameSite strict and Secure when RENDER is set. Sessions expire after one hour of inactivity as measured from login/start; cleanup occurs on new session creation. Capacity is 100 sessions, with an action audit-count limit of 500 and TXT attachment limits of 200 KB and 20 per workspace. These are code observations, not penetration-test results. Temporary files and in-memory sessions are not durable across process restart; single-process hosting is assumed.

## Implementation gaps versus requirements
No separate persisted Draft state or product field; order creation submits directly. ERP refresh timestamp exists but stale-data routing is not implemented. Pricing snapshots store numeric inputs but not an explicit terms-version foreign key. Audit events contain textual action references rather than structured order IDs. Timing export and search performance target remain unverified. Analyst and approver visibility is broader than the proposed scoped access matrix. No production SMTP, ERP or disaster recovery guarantee is implied.
