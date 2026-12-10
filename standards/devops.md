# DevOps by Design — mandatory
- CI: protected branches, reviewed PRs, reproducible builds, linting, unit/integration/contract/E2E tests and immutable artifacts.
- CD: automated delivery to staging; automated deployment only within human-approved scope, with separate production approval.
- IaC and GitOps: versioned declarative infrastructure and desired state, plan review, drift detection, idempotency, external configuration and secrets.
- Release management: semantic versioning where applicable, changelog, pinned dependencies, artifact digests, promotion of the same tested artifact.
- Deployment: health/readiness checks, rolling, blue/green and canary strategies where supported; automated rollback on defined failure thresholds, safe database migrations and tested recovery.
- Containers: reproducible OCI builds, non-root execution, resource limits, persistent storage, supported architectures and tested installation.
- Observability and SRE: structured logs, Syslog, OpenTelemetry, metrics, traces, actionable alerts, SLI/SLO/error budgets, SLA where contractual, capacity planning and DORA metrics.
- Disaster recovery: define RPO/RTO, encrypted backups, restore drills, failure scenarios and operational runbooks.
- QA records pipeline runs, deployment/rollback/restore evidence and measured results. Missing mandatory evidence blocks release. Document applicability and approved exceptions; never deploy without authorization.
