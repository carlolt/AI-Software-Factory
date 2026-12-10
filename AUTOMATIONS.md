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
