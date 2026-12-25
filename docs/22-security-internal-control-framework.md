# Security and Internal Control Framework
25 December 2026 | Independent demo; not production certification

| Control | Implementation and evidence |
|---|---|
| Role and order ownership | Selected negative tests pass; scoped orders, attachments, messages, mail for operators |
| Session isolation | Random token, per-visitor databases, fixed one-hour lifetime; selected cross-session test pass |
| Cookie | HttpOnly, SameSite Strict, Secure on Render; source observation |
| Input and reference integrity | Field validation, product/customer checks, SQLite foreign keys; regression pass |
| Duplicate prevention | Unique owner/request key, fingerprint, draft-only transition; parallel duplicate test pass |
| Financial control | Versioned price snapshot, approved terms, 15-minute exposure freshness and credit check; regression pass |
| Audit | Actor/action/type/entity ID/timestamp; local regression pass |
| Attachment | TXT UTF-8, 200 KB, 20 per workspace; type/encoding and scoped retrieval verified; full boundary tests open |
| Recovery | JSON visitor snapshot; dependency-safe restoration; audit retained; ledger excluded |
| Integration | Synthetic ledger and local outbox; no external delivery |
| Resource controls | 100 workspaces, 500 audit-event action cap; load test open |

Public demo role switching is intentional. Analysts and approvers share a fictional review queue; production-level assignment, real identities, durable storage, performance, comprehensive security regression and formal acceptance require separate work. No penetration-test or production security certification is claimed.
