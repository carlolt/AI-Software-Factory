# Best practices and release evidence

AI Software Factory applies best practices to its documented instruction design: vendor neutrality, explicit agent responsibilities and handoffs, human approval gates, least privilege, isolated branches, evidence-based testing, privacy, localization and reproducible delivery requirements. These are documented controls, not proof of runtime enforcement or certification.

Before public release, verify actual implementation and evidence where applicable: OWASP LLM/agentic risks including prompt injection, NIST AI RMF, secure development and supply chain (SBOM, dependency scanning, CI, provenance), secrets and Git history audit, license and IP clearance, reproducible tests on at least three LLMs, demonstration project, documentation and discoverability. Evaluate ISO 27001/42001 and EU AI Act applicability without claiming certification or legal compliance. Record each control as documented, implemented, verified, not applicable (with rationale), or blocked. Never claim a control passed without evidence. Human approval required before publication.

## Public technical reference: IBM Technology

[5 Best Practices for Building AI Agent Skills](https://www.youtube.com/watch?v=qYNs80FKIVc), 10 August 2026. Based on published chapter descriptions and available summaries; full transcript not reviewed. Independent educational reference, not IBM endorsement.

| Principle | Required action | Evidence/status |
| --- | --- | --- |
| Trigger quality | Test skill description against relevant and irrelevant requests | Pending |
| Operational expertise | Capture real project lessons, failure cases and corrections | Pending pilot evidence |
| Context efficiency | Keep entrypoint lean; load relevant references progressively; retain standalone fallback | Partial, measure tokens and instruction retention |
| Deterministic operations | Implement scripts for schema validation, tests and release checks; fail closed | Pending implementation |
| Trust | Review skill provenance, scripts, permissions, prompt injection and dependencies before execution | Pending audit |

All five checks must be evaluated before public release; record actual evidence and limitations. Do not claim IBM affiliation or certification.


## Mandatory DevOps, SecOps and DevSecOps

**DevSecOps by Design:** apply mandatory [DevOps](standards/devops.md), [SecOps](standards/secops.md) and [DevSecOps](standards/devsecops.md) standards throughout the lifecycle, including CI/CD, IaC, GitOps, SRE, automated rollback, incident response, vulnerability management, SAST/DAST/SCA, signed artifacts, SBOM and continuous compliance. Read all three standards before planning; map every control to applicability, owner, acceptance criteria and actual evidence. Missing mandatory evidence blocks release; deployment requires authorization.


## Mandatory operational engineering standards

**DevOps, SecOps, DevSecOps & SRE by Design:** apply mandatory [DevOps](standards/devops.md), [SecOps](standards/secops.md), [DevSecOps](standards/devsecops.md) and [SRE](standards/sre.md) standards before planning and throughout implementation, validation and release. Require CI/CD, IaC, GitOps, secure supply chain, continuous vulnerability management, incident response, SLI/SLO/SLA where applicable, resilience, capacity planning and tested disaster recovery. Record applicability, actual evidence and approved exceptions; missing mandatory evidence blocks release. Human approval is required for deployment.
