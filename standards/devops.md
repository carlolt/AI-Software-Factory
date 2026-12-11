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

## Git workflow and integration discipline — mandatory for all managed projects

- Work on short-lived feature branches or isolated worktrees from a verified base revision. Never commit directly to main during feature development. Assign one integration owner per branch; coordinate file ownership and serialize overlapping writes.
- Batch related code, tests, configuration and documentation into coherent, reviewable commits. Avoid per-file or cosmetic micro-commits; do not impose an arbitrary commit count. Use descriptive commit messages and preserve meaningful history.
- Run applicable local lint, unit and regression checks before committing a completed feature; record unavailable checks as NOT RUN. CI must validate the exact candidate revision before merge. Never bypass required checks.
- Synchronize with the target branch before integration, inspect both sides of conflicts and preserve intended changes. Resolve conflicts in the feature branch, rerun affected tests, and verify mergeability. Never blindly choose ours/theirs or force-push shared history. Escalate ambiguous changes to the operator.
- Prefer squash merge for a coherent approved feature PR where repository policy permits; preserve PR review and test evidence. Human approval remains mandatory before merging, publishing or deploying.
- Orchestrator records branch owner, base/head revisions, changed files, checks and blockers. Use atomic multi-file commits where supported; if tooling only supports individual writes, disclose the limitation and avoid concurrent writes. Do not claim automated enforcement until branch protections and CI controls are actually configured and verified.

## Periodic project status reporting (SAL) — mandatory design requirement

Enable periodic status reports by default for active managed projects. External validated configuration must expose enabled (default true), interval_minutes (default 240; operator may select 45), recipients, delivery channel (default email), format (default HTML), locale (operator-selected), project scope and critical-blocker alerts. Configure recipients and credentials externally; use scoped secrets and authorized delivery. Reports include timestamp, project and revision links, completed/in-progress/pending requirements, verified progress denominator, actual agent activity, test pass/fail/not-run counts, PR and conflict status, blockers, approvals, next milestones and evidence-based estimates or unknown. Never invent progress or imply agents are running without evidence. Validate scheduling, delivery, deduplication, access control and failure reporting; distinguish documented requirements from implemented capabilities. Critical alerts should be event-driven where supported. The manual workflow must disclose scheduler and delivery limits.
