# Operations — AI Software Factory

## Mandatory DevOps, SecOps and DevSecOps

**DevSecOps by Design:** apply mandatory [DevOps](../standards/devops.md), [SecOps](../standards/secops.md) and [DevSecOps](../standards/devsecops.md) standards throughout the lifecycle, including CI/CD, IaC, GitOps, SRE, automated rollback, incident response, vulnerability management, SAST/DAST/SCA, signed artifacts, SBOM and continuous compliance. Read all three standards before planning; map every control to applicability, owner, acceptance criteria and actual evidence. Missing mandatory evidence blocks release; deployment requires authorization.

## Mandatory operational engineering standards

**DevOps, SecOps, DevSecOps & SRE by Design:** apply mandatory [DevOps](../standards/devops.md), [SecOps](../standards/secops.md), [DevSecOps](../standards/devsecops.md) and [SRE](../standards/sre.md) standards before planning and throughout implementation, validation and release. Require CI/CD, IaC, GitOps, secure supply chain, continuous vulnerability management, incident response, SLI/SLO/SLA where applicable, resilience, capacity planning and tested disaster recovery. Record applicability, actual evidence and approved exceptions; missing mandatory evidence blocks release. Human approval is required for deployment.


**High Availability and advanced resilience — optional, enabled by default:** expose separate external configuration switches for HA and advanced resilience. Default to enabled for applicable services; validate prerequisites and report insufficient infrastructure rather than silently claiming HA. Allow explicit opt-out for single-node or budget-constrained deployments, document availability impact and require operator acknowledgement. Keep basic health checks, data integrity, security and recovery requirements mandatory. Test both supported modes and document resource requirements.

## Project configuration options

Read [OPTIONS.md](../OPTIONS.md) before planning; collect and confirm options, record defaults and explicit overrides, and report unsupported settings.


**[Automation catalog and dashboard](../AUTOMATIONS.md)** — operator-selected automation templates, configurable defaults, approval gates and mandatory GUI/API visibility of execution results for applicable products.
