# OrderFlow Enterprise
**Business analysis case study · Order management and financial controls · Çağrı Ünal**

[Explore the live demo](https://orderflow-enterprise-1q5k.onrender.com) · [Requirements and test evidence](docs/06-requirements-traceability.md) · [Delivery backlog](docs/23-delivery-backlog.md)

## Business problem
An order request handled through email, spreadsheets and separate financial checks creates repeated data entry, inconsistent calculations and fragmented approval history. This independent case study reconstructs that problem using fictional customers and synthetic data.

## Analysis and solution
- Map current and target processes, stakeholder responsibilities and gaps.
- Translate needs into 8 business requirements, 13 functional requirements, business rules and acceptance tests.
- Demonstrate a controlled draft-to-approval workflow, versioned pricing, financial exposure checks, exception review, decision history and simulated notifications.
- Evaluate implementation against the traceability matrix and maintain residual risks rather than claim unsupported production results.

## Try the demo
**Release status (25 December 2026):** version 1.1 is available in this repository and has passed local regression. The hosted demo was still serving the earlier release when last checked; the draft-to-submit instructions below apply to the local 1.1 version until Render deployment is verified.
1. Select **Operator**, create a draft, then submit it from **Order History**.
2. Select **Approver** to approve an eligible order; **Analyst** reviews exceptions and refreshes the synthetic ERP snapshot.
3. Inspect **Risk Center**, **Commercial Terms**, **Mail Outbox** and **Audit Log** (Administrator).

The public roles are intentionally switchable within your isolated visitor workspace. Fictional data only; no production ERP, SMTP or employer data. The free host may take time to wake up and sessions are temporary.

## Verification and benefits
The 1.1 demo includes a reproducible 11-test backend regression suite covering validation, pricing, snapshots, freshness, approvals, duplicate requests, ownership, attachments and recovery. See [test evidence](docs/15-uat-test-evidence.md) for exact coverage and limitations. Automated backend tests are not formal user acceptance or a production security certification.

A controlled benefits evaluation is still open. The historical 10→5 minute preparation and 5→1 minute retrieval figures have no retained raw timing logs or sample size; they are illustrative planning scenarios here, not independently measured outcomes. The 110 hours/year figure is a scenario projection. See [KPI method](docs/16-kpi-benefits-analysis.md).

## Documentation
| Analysis area | Deliverables |
|---|---|
| Initiation and discovery | [Charter](docs/01-project-charter.md) · [Business requirements](docs/02-business-requirements.md) · [Stakeholders and RACI](docs/04-stakeholders-raci.md) · [Project history](docs/07-project-history.md) · [Methodology](docs/20-business-analysis-methodology.md) · [Elicitation](docs/21-requirements-elicitation-discovery.md) |
| Process and requirements | [Functional requirements](docs/03-functional-requirements.md) · [Process models](docs/05-process-models.md) · [Gap analysis](docs/08-gap-analysis.md) · [Rules catalogue](docs/09-business-rules-catalogue.md) · [Decision tables](docs/10-decision-tables.md) |
| Solution and controls | [Architecture](docs/11-solution-architecture.md) · [Data flows](docs/12-data-flow-diagrams.md) · [ERD and dictionary](docs/13-entity-relationship-diagram.md) · [Risk register](docs/14-risk-register.md) · [Control framework](docs/22-security-internal-control-framework.md) |
| Verification and delivery | [Traceability](docs/06-requirements-traceability.md) · [Test evidence](docs/15-uat-test-evidence.md) · [Benefits analysis](docs/16-kpi-benefits-analysis.md) · [Change plan](docs/17-change-management-plan.md) · [Rollout plan](docs/18-go-live-rollout-plan.md) · [Conditional closure](docs/19-project-closure-report.md) · [Public backlog](docs/23-delivery-backlog.md) |
| Descriptive BPMN 2.0 models | [AS-IS](docs/bpmn/as-is.bpmn) · [TO-BE](docs/bpmn/to-be.bpmn) |

## Implementation and local run
FastAPI, HTML/CSS/JavaScript, SQLite, synthetic ERP ledger and local mail outbox. Readable [application source](enterprise/) is included; the deployment archive [OrderFlow_Final.zip](OrderFlow_Final.zip) contains the same files. The earlier Streamlit prototype is retained in [demo/](demo/) and has a separate scope.

```sh
cd enterprise
python -m pip install -r requirements.txt
python -m unittest -v test_app
python -m uvicorn app:app --host 127.0.0.1 --port 8503
```

## Governance
The public portfolio was assembled retrospectively beginning 22 December 2026. It is an independent demonstration, not a historical production audit trail or a representation of employer systems. Jira and Confluence are managed separately and require sign-in; the public backlog and documentation in this repository provide the reviewer-facing record without access to private workspace material. No production sign-off, realized savings or unrestricted reuse license is asserted.
