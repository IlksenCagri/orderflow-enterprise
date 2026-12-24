# OrderFlow Enterprise
**Business Analysis & Digital Transformation Portfolio | Çağrı Ünal**

[Open the interactive demo](https://orderflow-enterprise-1q5k.onrender.com) · [Jira backlog](https://cagriunal.atlassian.net/browse/ORDF) · [Confluence knowledge base](https://cagriunal.atlassian.net/wiki/spaces/BAP/pages/6881281/OrderFlow+Enterprise+Portfolio+Knowledge+Base)

## Business problem and solution
Fragmented spreadsheet order intake, manual pricing, separate financial checks and email approvals create rework and limited traceability. OrderFlow demonstrates a centralized order workflow with automated pricing, synthetic ERP exposure, role-based decisions, commercial terms, collaboration, audit and simulated notifications.

## Try the demo
Open the hosted application and use the displayed demo accounts. Explore order entry, approval, risk, terms and administration. Use fictional inputs only. Free hosting may cold-start; visitor records are temporary. No live ERP or SMTP connections are used.

## Analysis approach
The original professional work preceded this independently implemented synthetic portfolio. The repository and Jira records were assembled retrospectively; their creation dates do not represent the original project timeline. Discovery examined email workflows, spreadsheet calculations and ERP financial checks; requirements were derived from operational friction and refined through reported user feedback. A single role-oriented interface was designed to simplify adoption.

## Evidence and status
Public page opening and earlier prototype tests were user-reported. The documentation baseline is prepared; full deployed-revision UAT, security and performance verification remain open. See the test evidence and conditional closure report. Production rollout is separate.

| Reported preliminary comparative test | Manual | Portal |
|---|---:|---:|
| Order preparation | 10 min | 5 min |
| Historical retrieval | 5 min | 1 min |
Timing results are project-owner-reported; raw logs and sample size are not independently available. Projected preparation savings: 110 hours/year under an illustrative workload, not realized savings.

## Documentation index
- [project charter](docs/01-project-charter.md)
- [business requirements](docs/02-business-requirements.md)
- [functional requirements](docs/03-functional-requirements.md)
- [stakeholders raci](docs/04-stakeholders-raci.md)
- [process models](docs/05-process-models.md)
- [requirements traceability](docs/06-requirements-traceability.md)
- [project history](docs/07-project-history.md)
- [gap analysis](docs/08-gap-analysis.md)
- [business rules catalogue](docs/09-business-rules-catalogue.md)
- [decision tables](docs/10-decision-tables.md)
- [solution architecture](docs/11-solution-architecture.md)
- [data flow diagrams](docs/12-data-flow-diagrams.md)
- [entity relationship diagram](docs/13-entity-relationship-diagram.md)
- [risk register](docs/14-risk-register.md)
- [uat test evidence](docs/15-uat-test-evidence.md)
- [kpi benefits analysis](docs/16-kpi-benefits-analysis.md)
- [change management plan](docs/17-change-management-plan.md)
- [go live rollout plan](docs/18-go-live-rollout-plan.md)
- [project closure report](docs/19-project-closure-report.md)
- [AS-IS BPMN](docs/bpmn/as-is.bpmn)
- [TO-BE BPMN](docs/bpmn/to-be.bpmn)

- [Business analysis methodology](docs/20-business-analysis-methodology.md)
- [Requirements elicitation and discovery](docs/21-requirements-elicitation-discovery.md)
- [Security and internal control framework](docs/22-security-internal-control-framework.md)

## Implementation
FastAPI, HTML/CSS/JavaScript, SQLite, synthetic ERP ledger and local mail outbox. The release is packaged in [OrderFlow_Final.zip](OrderFlow_Final.zip); the earlier Streamlit prototype is retained in demo/. Render extracts the release archive during build.

## Governance
Atlassian links may require authentication. Public documentation was prepared retrospectively beginning 22 December 2026; it is not a historical production audit trail. This independent demonstration excludes employer production data and credentials. No formal production sign-off or measured business outcome is claimed.
