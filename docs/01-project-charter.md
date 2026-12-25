# Project Charter
Version 0.1 | Draft | Owner: Çağrı Ünal

## Purpose
Demonstrate how a distributor can replace fragmented order intake, manual pricing and email-based approvals with a controlled digital workflow.

## Scope
In scope: order capture, configurable commercial terms, price calculation, exposure assessment, approval routing, searchable history and simulated notifications.
Out of scope: real payments, live ERP access, legal credit decisions and production deployment.

## Stakeholders
| Role | Responsibility |
|---|---|
| Business sponsor | Approve scope and success criteria |
| Order operator | Capture and submit orders |
| Finance reviewer | Review exposure and exceptions |
| Approver | Decide on submitted requests |
| Administrator | Maintain access and configuration |
| Business analyst | Elicit, model and validate requirements |

These are proposed fictional demo roles, not confirmed real participants.

## Success criteria
Baseline targets: reduce order preparation time by 50% and historical retrieval time by 80%; reproduce reference pricing calculations and retain decision history. The project owner confirms that comparative task-time testing achieved the first two targets (see [benefits analysis](16-kpi-benefits-analysis.md)).

## Milestones
Requirements baseline; process models; implementation; verification; public portfolio release on 25 December 2026. Historical employer milestones and production approval remain separate.

## Constraints and risks
Synthetic data only; no live email or ERP credentials; avoid stale risk snapshots, duplicate orders and unauthorized decisions. Scope changes require documented review.
