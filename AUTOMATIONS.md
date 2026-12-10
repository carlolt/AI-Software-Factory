# Automation by Design — Human in Control

The LLM recommends applicable preconfigured automation templates. The operator selects, configures and approves activation. No unapproved execution or production changes.

| Template | Recommended default after approval |
|---|---|
| CVE and dependency checks | Enabled |
| Security scanning | Enabled |
| Regression tests | Enabled |
| Documentation generation | Enabled |
| OCI build | Enabled |
| Backup and restore verification | Enabled where applicable |
| Performance tests | Enabled where applicable |
| Production upgrades | Disabled |
| Automatic remediation | Disabled |

Each template must expose configurable triggers, schedule, thresholds, permissions, notifications, retry limits, timeout and approval policy via standard external configuration files, Web GUI and documented APIs. Defaults are recommendations, not authorization.

## Automation Dashboard — mandatory for products with automations
Display enabled/disabled state, queued/running/succeeded/failed/blocked/awaiting approval status, last and next run, duration, resource consumption where measured, severity, results, logs, downloadable reports, execution history, recommended remediation and pending approvals. Provide authorized manual execution, pause/resume and configuration through GUI and API with functional parity. Enforce server-side RBAC, audit configuration changes and executions, redact secrets, support localization and accessible status indicators that do not rely on color alone. Persist results with configurable retention and integrate alerts with monitoring/Syslog where applicable. Distinguish real evidence from examples and unavailable metrics. Test successful, failed, disabled, unauthorized and approval-required workflows before release.


## Human-readable results visualization

Structured JSON is an API interchange format, not the primary operator interface. Render automation results using appropriate accessible charts, KPI cards, sortable/filterable tables, timelines, severity indicators, drill-down details and configurable dashboards. Select visualizations according to result semantics; support raw JSON as an optional technical view and export, with redaction and RBAC. Clearly distinguish missing data from zero and measured results from estimates. Use reusable visualization components and versioned result schemas; validate usability, accessibility and consistency with API results. Specific visual design and libraries remain subject to operator approval.
