# Security and Internal Control Framework
Scope: independent public demo. No claim about employer production security.

| Control | Demo implementation / evidence status |
|---|---|
| Role-based access and segregation of duties | Server-side role checks; prior authorization test reported, live regression pending |
| Order ownership | Operator ownership checks; prior test reported |
| Session isolation | Separate visitor databases and random session token; prior cross-session test reported |
| Cookie protection | HttpOnly, SameSite Strict, Secure on Render; source observation |
| Session lifecycle | One-hour expiry from login/start; cleanup on new session creation |
| Commercial terms | Proposal and approval workflow; regression pending |
| Audit trail | Actor, action and timestamp; structured entity references incomplete |
| Attachment controls | TXT only, 200 KB and 20 per workspace; prior test reported |
| Data recovery | JSON backup/restore; excludes audit and synthetic ERP ledger |
| Integration boundary | Synthetic ERP and local mail outbox; no live ERP or SMTP intended |
| Resource limits | 100 sessions and 500 audit-count action limit; load test pending |

## Residual risks and verification
Stale exposure routing, explicit terms version linkage, database foreign keys, concurrency/idempotency and finer-grained access require further work. Public demo credentials are intentionally public, not production authentication. Temporary storage is not durable. Verify TC-14–20 and perform source/history secret review before asserting release security. No penetration test or production certification is claimed.
